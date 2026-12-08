#!/usr/bin/env python3
"""The knowledge base for process design (docs/proposals/0003-knowledge-base.md).

Read the index first (dataset/index/problems.md), then query; open a record file only for one row.

  python scripts/kb.py problems --behaviour azeotrope-min-boiling   only the index lines that match
  python scripts/kb.py query --behaviour azeotrope-min-boiling --components ethanol,water --status worked
  python scripts/kb.py query --operation distillation --symptom no-convergence   simulation knowledge
  python scripts/kb.py show <row id>        one row in full, with its locators and where it was used
  python scripts/kb.py terms                the controlled vocabulary
  python scripts/kb.py disputes             rows that disagree under the same conditions
  python scripts/kb.py index                regenerate dataset/index/ after changing records
  python scripts/kb.py check                keys, rights, conflicts, append-only lock, index up to date

Held-out (test split) groups never appear in the index or in any output of this script.
No model calls, no CHEPTA runs, no downloads.
"""
import argparse
import copy
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("dataset_pipeline", ROOT / "scripts/dataset_pipeline.py")
pipeline = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pipeline)

REGISTER = ROOT / "data/ISSUES_AND_ROUTES.md"
SOURCES = ROOT / "data/sources.json"
INDEX_MD = ROOT / "dataset/index/problems.md"
INDEX_JSON = ROOT / "dataset/index/problems.json"
INDEX_READABLE = ROOT / "dataset/index/rules-readable.md"
LOCK = ROOT / "dataset/index/outcomes.lock.json"
STATUSES_SHOWN = ("worked", "failed", "lead", "untested")
RULE_KINDS = ("design-rule", "simulation-rule")
RESULTS_DIR = re.compile(r"^results-chepta-([0-9]+\.[0-9]+\.[0-9]+)$")
QUOTED = re.compile(r"[\"“”«»]([^\"“”«»]+)[\"“”«»]")
PLAIN_FIELDS = ("title", "when", "do", "why", "check", "result", "note")
PLAIN_MAX = {"title": 140, "note": 300}  # other fields: PLAIN_FIELD_MAX characters
PLAIN_FIELD_MAX = 450
NOT_REREAD = "source not reread"
# "the paper", "the authors", "the review" ... alone: the reader cannot tell which. Name it, e.g.
# "the paper (Piotrowski & Kubica 2021, https://doi.org/...)", or just "Piotrowski & Kubica 2021".
BARE_REFERENCE = re.compile(r"\b(?:the|this|that|these|those)\s+(?:paper|papers|authors?|review|book|study|studies|"
                            r"article|source)(?:'s|’s|s')?(?!\s*\([A-Z])\b", re.IGNORECASE)
NUMBER = re.compile(r"(?<![A-Za-z])\d+(?:[.,]\d+)*")  # not the 2 of CO2 or the 3 of m3
# A paper named in plain text, "Piotrowski & Kubica 2021" or "Campos et al. 2022": it must be a catalogued source
# (data/sources.json, as source_label writes it), so the page can link it.
SOURCE_MENTION = re.compile(r"\b[A-Z][a-z][A-Za-z'\-]*(?:\s(?:&|and)\s[A-Z][A-Za-z'\-]+|\set al\.)?\s(?:19|20)\d\d\b")
ENGINE_NAME = re.compile(r"\b(?:\d+\.\d+\.\d+|(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40})\b")
GENERAL_LESSON = "applies-beyond-plant"  # condition tag: a plant lesson also shown on its topic page


# ---------- reading ----------

def vocabulary(path=pipeline.VOCABULARY):
    return pipeline.read_json(path)


def sources_catalogue(path=SOURCES):
    return {s["id"]: s for s in pipeline.read_json(path)["sources"]}


def register_rows(path=REGISTER):
    """{problem id: level} from the first two columns of the register's table."""
    rows, in_table = {}, False
    for line in Path(path).read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else None
        if not cells:
            in_table = False
            continue
        if cells[0] == "id":
            in_table = True
        elif in_table and not set(cells[0]) <= {"-", ":", " "}:
            rows[cells[0]] = cells[1]
    return rows


def engine_version(engine):
    m = re.fullmatch(r"chepta@([0-9]+)\.([0-9]+)\.([0-9]+)", engine or "")
    return tuple(int(x) for x in m.groups()) if m else None


def want(value):
    return [x.strip() for x in value.split(",") if x.strip()] if value else []


# ---------- groups and held-out rows ----------

def row_groups(row, kind, ix):
    """Groups a decision or evidence row belongs to: those holding its sources (evidence passages, rule source)."""
    evidence = [ix["evidence"][k] for k in row["evidence_ids"] if k in ix["evidence"]] if kind == "decisions" else [row]
    sources = {ix["blocks"][b]["source_id"] for e in evidence for b in e["block_ids"] if b in ix["blocks"]}
    if kind == "decisions" and row["keys"].get("source"):
        sources.add(row["keys"]["source"]["source_id"])
    return {g["id"] for g in ix["groups"].values() if sources & set(g["source_ids"])}, sources


def held_out(corpus):
    """Ids of decision and evidence rows that touch a test-split group: never shown to sessions."""
    ix = pipeline.indexes(corpus)
    test = {g["id"] for g in corpus["groups"] if g["split"] == "test"}
    hidden = set()
    for kind in ("evidence", "decisions"):
        for row in corpus[kind]:
            if row_groups(row, kind, ix)[0] & test:
                hidden.add(row["id"])
    return hidden


def visible_decisions(corpus):
    hidden = held_out(corpus)
    return [d for d in corpus["decisions"] if d["id"] not in hidden], hidden


def used_in(rows, origins):
    """Where each row was used: derived from the informed_by lists of the rows it informed."""
    uses = {}
    for d in rows:
        for entry in d["keys"].get("informed_by", []):
            uses.setdefault(entry["row"], []).append({"case": origins.get(d["id"], "?"), "row": d["id"],
                                                      "helped": entry["helped"], "note": entry["note"]})
    return uses


# ---------- corrections ----------

def record_file(row_id):
    """The record file a row id belongs to: namespaced ids start with '<file>.'; the legacy pilot.json has none."""
    return row_id.split(".", 1)[0] if "." in row_id else "pilot"


def corrected_by(decisions):
    """Rows withdrawn by a correction: corrected row id -> the ids of the rows that correct it. A correcting row
    names the row in keys.corrects with keys.correction_reason; the corrected row stays in the files and the lock
    unchanged, but leaves the counts, the disputes and the current rows."""
    out = {}
    for d in decisions:
        target = d["keys"].get("corrects")
        if target:
            out.setdefault(target, []).append(d["id"])
    return {k: sorted(v) for k, v in out.items()}


# ---------- conflicts ----------

def current_rows(rows, withdrawn=()):
    """Within one situation: every non-CHEPTA row, and the CHEPTA rows of the latest released engine
    (a later version adds a row and supersedes, it never overwrites). Rows withdrawn by a correction are left out."""
    rows = [r for r in rows if r["id"] not in withdrawn]
    chepta = [r for r in rows if r["keys"]["outcome"]["basis"] == "chepta_run"]
    released = [engine_version(r["keys"]["outcome"]["engine"]) for r in chepta]
    latest = max((v for v in released if v), default=None)
    keep = [r for r in chepta if (engine_version(r["keys"]["outcome"]["engine"]) == latest)] if latest else chepta
    return [r for r in rows if r["keys"]["outcome"]["basis"] != "chepta_run"] + keep


def situation(d):
    k = d["keys"]
    return (k.get("problem_id", "-"), k.get("symptom", "-"), k["operation_type"], tuple(sorted(k["conditions"])))


def condition_sets(decisions):
    sets = {}
    for d in decisions:
        sets.setdefault(situation(d), []).append(d)
    return sets


def acknowledged(a, b):
    return b["id"] in a["keys"].get("disputed_with", []) or a["id"] in b["keys"].get("disputed_with", [])


def dispute_entry(key, rows, open_pairs, ack_pairs):
    return {"problem_id": key[0], "symptom": key[1], "operation_type": key[2], "conditions": list(key[3]),
            "rows": [{"id": r["id"], "status": r["keys"]["outcome"]["status"],
                      "basis": r["keys"]["outcome"]["basis"], "engine": r["keys"]["outcome"]["engine"]}
                     for r in sorted(rows, key=lambda r: r["id"])],
            "unacknowledged_pairs": open_pairs, "acknowledged_pairs": ack_pairs}


def disputes(decisions):
    """Disputed sets. A set of rows sharing problem (or symptom), operation and conditions is disputed when one says
    worked and another failed, or when two of its rows name each other in disputed_with (whatever their status,
    leads included). Acknowledged pairs whose rows sit in different sets form their own entry, keyed by the first row."""
    found, placed = [], set()
    withdrawn = corrected_by(decisions)
    for key, rows in sorted(condition_sets(decisions).items()):
        cur = sorted(current_rows(rows, withdrawn), key=lambda r: r["id"])
        worked = [r for r in cur if r["keys"]["outcome"]["status"] == "worked"]
        failed = [r for r in cur if r["keys"]["outcome"]["status"] == "failed"]
        open_pairs = [(a["id"], b["id"]) for a in worked for b in failed if not acknowledged(a, b)]
        ack_pairs = [(a["id"], b["id"]) for i, a in enumerate(cur) for b in cur[i + 1:] if acknowledged(a, b)]
        placed.update(ack_pairs)
        if (worked and failed) or ack_pairs:
            found.append(dispute_entry(key, cur, open_pairs, ack_pairs))
    current = {r["id"]: r for rows in condition_sets(decisions).values() for r in current_rows(rows, withdrawn)}
    for a in sorted(current.values(), key=lambda r: r["id"]):
        for other in a["keys"].get("disputed_with", []):
            b = current.get(other)
            if b is None:
                continue
            pair = tuple(sorted((a["id"], b["id"])))
            if pair not in placed:
                placed.add(pair)
                found.append(dispute_entry(situation(current[pair[0]]), [current[pair[0]], current[pair[1]]], [],
                                           [pair]))
    return found


# ---------- checks ----------

def statement_errors(where, text, limits):
    """A rule's statement is Lab's short paraphrase, never copied text."""
    errors = []
    sentences = [s for s in re.split(r"[.!?](?:\s+|$)", text.strip()) if s.strip()]
    if len(text) > limits["max_characters"] or len(sentences) > limits["max_sentences"]:
        errors.append(f"{where}: statement longer than {limits['max_sentences']} sentences or "
                      f"{limits['max_characters']} characters; paraphrase it shortly and cite the locator")
    for quoted in QUOTED.findall(text):
        if len(quoted.split()) > limits["max_quoted_words"]:
            errors.append(f"{where}: statement quotes more than {limits['max_quoted_words']} words; "
                          "paraphrase instead of copying")
    return errors


def row_text(d, ix):
    """Everything a row already says, where the numbers of its plain fields must come from."""
    k = d["keys"]
    parts = [k.get("statement", ""), k.get("source", {}).get("locator", ""), d["obstacle"], d["mechanism"],
             d["operation"], d["expected_change"], " ".join(d["alternatives"]), " ".join(d["limits"]),
             " ".join(d["verification_required"]), " ".join(k["conditions"]), k.get("plain", {}).get("note", "")]
    for e_id in d["evidence_ids"]:
        e = ix["evidence"].get(e_id)
        if e:
            parts.append(e["claim"])
            parts += [f"{q['value']} {q['unit']}" for q in e["quantities"]]
    for row in k.get("summarises", []):  # a lesson's numbers come from the rows it summarises
        if row in ix["decisions"] and row != d["id"]:
            parts.append(row_text(ix["decisions"][row], ix))
    return " ".join(parts)


def source_labels(sources):
    return {source_label(key, sources): key for key in sources}


def plain_errors(d, ix, labels=None):
    """The plain fields are for a process engineer: short, named sources, no ids, no number without a source."""
    where, plain = d["id"], d["keys"].get("plain")
    if plain is None:
        return []
    errors = []
    for field in PLAIN_FIELDS:
        text = plain.get(field)
        if text is None:
            continue
        if "\n" in text or len(text) > PLAIN_MAX.get(field, PLAIN_FIELD_MAX):
            errors.append(f"{where}: plain.{field} is one short paragraph of at most "
                          f"{PLAIN_MAX.get(field, PLAIN_FIELD_MAX)} characters")
        bare = BARE_REFERENCE.search(text)
        if bare and field != "note":
            errors.append(f"{where}: plain.{field} says '{bare.group(0)}' without naming it; write the authors and "
                          "year, e.g. 'Piotrowski & Kubica 2021'")
        if any(i in text for i in ix["decisions"] if "." in i):
            errors.append(f"{where}: plain.{field} names a row id; plain text is for people")
        for quoted in QUOTED.findall(text):
            if len(quoted.split()) > 6:
                errors.append(f"{where}: plain.{field} quotes more than 6 words; paraphrase instead of copying")
        cited = [label for label in (labels or {}) if label in text]
        for named in SOURCE_MENTION.findall(text):
            if labels is not None and not any(named in label for label in cited):
                errors.append(f"{where}: plain.{field} names '{named}', which is not a catalogued source as "
                              "data/sources.json gives it; name it as the page cites it so it gets its link")
    known = set(NUMBER.findall(row_text(d, ix)))
    for field in ("title", "when", "do", "why", "check", "result"):
        text = plain.get(field, "")
        for label in sorted(labels or {}, key=len, reverse=True):  # the year of a named paper is not a result
            text = text.replace(label, "")
        text = ENGINE_NAME.sub("", text)  # chepta 0.6.2, commit 415da41: an engine, not a result
        for n in NUMBER.findall(text):
            if n not in known:
                errors.append(f"{where}: plain.{field} gives {n}, which is not in the row's statement, limits, "
                              "evidence or source locator; never invent a number (name the passage reread in "
                              "plain.note)")
    return errors


def lesson_errors(d, ix):
    """A lesson summarises several rows of its own plant: they exist, its runs are theirs, and it says in plain
    words what it was judged against."""
    k, where = d["keys"], d["id"]
    if "summarises" not in k:
        return []
    errors = []
    if k["kind"] != "case-decision":
        errors.append(f"{where}: a lesson is a case decision of its plant")
    rows = []
    for row in k["summarises"]:
        if row == where or row not in ix["decisions"]:
            errors.append(f"{where}: summarises names unknown row {row}")
        elif record_file(row) != record_file(where):
            errors.append(f"{where}: a lesson summarises rows of its own record file ({row} is in {record_file(row)}.json)")
        elif "summarises" in ix["decisions"][row]["keys"]:
            errors.append(f"{where}: a lesson summarises runs and decisions, not another lesson ({row})")
        else:
            rows.append(ix["decisions"][row])
    if len(k["summarises"]) < 2:
        errors.append(f"{where}: a lesson summarises at least two rows")
    runs = {r for row in rows for r in row["keys"]["outcome"]["run_ids"]}
    for run in k["outcome"]["run_ids"]:
        if run not in runs:
            errors.append(f"{where}: run {run} is not a run of the rows it summarises")
    if "plain" not in k:
        errors.append(f"{where}: a lesson has plain fields (title, when, do, why, check, result)")
    judged = k.get("objective", {}).get("judged_on")
    if not judged:
        errors.append(f"{where}: a lesson's objective says what it was judged against (objective.judged_on); "
                      "other missed limits are stated, never generalised")
    else:
        bare = BARE_REFERENCE.search(judged)
        if bare:
            errors.append(f"{where}: objective.judged_on says '{bare.group(0)}' without naming it; write the "
                          "authors and year, e.g. 'Campos et al. 2022'")
    if GENERAL_LESSON in k.get("conditions", []) and k["outcome"]["status"] != "worked":
        errors.append(f"{where}: only a lesson that worked is offered beyond its plant ({GENERAL_LESSON}); a "
                      f"{k['outcome']['status']} lesson stays on its plant page")
    return errors


def check_keys(corpus, vocab=None, register=None, sources=None, root=ROOT):
    vocab = vocab or vocabulary()
    register = register if register is not None else register_rows()
    sources = sources if sources is not None else sources_catalogue()
    ix = pipeline.indexes(corpus)
    labels = source_labels(sources)
    names = set(vocab["components"]["names"])
    errors = []
    for problem, level in register.items():
        if level not in vocab["levels"]:
            errors.append(f"register row {problem}: level '{level}' is not in data/vocabulary.json")

    def terms(where, values, allowed, what):
        for v in values:
            if v not in allowed:
                errors.append(f"{where}: unknown {what} '{v}' (data/vocabulary.json; adding a term is a deliberate edit)")

    for d in corpus["decisions"]:
        k, where = d["keys"], d["id"]
        o, kind = k["outcome"], k["kind"]
        terms(where, [kind], vocab["row_kinds"], "row kind")
        terms(where, [k["operation_type"]], vocab["operation_types"], "operation type")
        terms(where, k["behaviours"], vocab["behaviours"], "behaviour")
        terms(where, k["components"], names, "component")
        terms(where, [o["status"]], vocab["outcome_statuses"], "outcome status")
        terms(where, [o["basis"]], vocab["outcome_bases"], "outcome basis")
        if "symptom" in k:
            terms(where, [k["symptom"]], vocab["symptoms"]["terms"], "symptom")
        # What each kind is keyed by.
        if kind == "case-decision":
            for field in ("problem_id", "level"):
                if field not in k:
                    errors.append(f"{where}: a case decision names its register {field}")
            if not d["evidence_ids"] or not k["components"]:
                errors.append(f"{where}: a case decision cites evidence and names its components")
            if o["basis"] == "textbook":
                errors.append(f"{where}: a case decision is not a textbook rule; use kind design-rule or simulation-rule")
        elif kind in RULE_KINDS:
            if o["basis"] != "textbook":
                errors.append(f"{where}: a rule row has basis textbook")
            if "source" not in k or "statement" not in k:
                errors.append(f"{where}: a rule row has a source (catalogue id and locator) and a short statement")
            if kind == "simulation-rule":
                if "symptom" not in k:
                    errors.append(f"{where}: a simulation rule is keyed by operation and symptom")
                if "problem_id" in k or "level" in k:
                    errors.append(f"{where}: a simulation rule does not belong to a register problem")
            elif not k["behaviours"] and "problem_id" not in k:
                errors.append(f"{where}: a design rule names the behaviours (or the register problem) it applies to")
        if "problem_id" in k:
            if k["problem_id"] not in register:
                errors.append(f"{where}: problem_id {k['problem_id']} is not a row of data/ISSUES_AND_ROUTES.md")
            elif register[k["problem_id"]] != k.get("level"):
                errors.append(f"{where}: level {k.get('level')} differs from the register's {register[k['problem_id']]}")
        if "level" in k:
            terms(where, [k["level"]], vocab["levels"], "level")
        # Sources and rights: every rule cites a catalogued source; a statement is a short paraphrase.
        if "source" in k:
            src = sources.get(k["source"]["source_id"])
            if src is None or not src.get("rights_status"):
                errors.append(f"{where}: source {k['source']['source_id']} must be in data/sources.json with its "
                              "rights status")
        errors.extend(plain_errors(d, ix, labels))
        errors.extend(lesson_errors(d, ix))
        if "statement" in k:
            if "source" not in k:
                errors.append(f"{where}: a statement needs its source and locator")
            errors.extend(statement_errors(where, k["statement"], vocab["statement_limits"]))
        # Outcome rules.
        if o["basis"] == "chepta_run":
            if not o["engine"] or not o["run_ids"]:
                errors.append(f"{where}: an outcome from a CHEPTA run names its engine and its run_ids")
        elif o["engine"] is not None:
            errors.append(f"{where}: engine is only for outcomes from a CHEPTA run")
        if o["status"] in ("worked", "failed") and o["basis"] == "lab_inference":
            errors.append(f"{where}: a Lab inference can only be untested or a lead")
        if o["status"] in ("worked", "failed") and o["basis"] == "textbook" and not d["evidence_ids"]:
            errors.append(f"{where}: a textbook rule without results of its own is a lead; a worked example "
                          "that worked or failed cites the evidence row holding its numbers")
        if o["status"] in ("untested", "lead") and (o["run_ids"] or o["basis"] == "chepta_run"):
            errors.append(f"{where}: an untested row or a lead has no runs")
        for run in o["run_ids"]:
            if "/" not in run:
                if run not in ix["runs"]:
                    errors.append(f"{where}: unknown corpus run {run}")
                continue
            parts = Path(run).parts
            if parts[0] != "cases" or ".." in parts or not (root / (run + ".output.json")).is_file():
                errors.append(f"{where}: run {run} needs cases/<case>/<results folder>/<run>.output.json")
            for part in parts:
                m = RESULTS_DIR.match(part)
                if m and o["engine"] != f"chepta@{m.group(1)}":
                    errors.append(f"{where}: run {run} is in a chepta {m.group(1)} folder but engine is {o['engine']}")
        objective = k.get("objective")
        if objective:
            terms(where, [objective["product"]], names, "component")
            for t in objective.get("targets", []):
                ev = ix["evidence"].get(t["evidence_id"])
                if ev is None:
                    errors.append(f"{where}: objective cites unknown evidence {t['evidence_id']}")
                elif t["evidence_id"] not in d["evidence_ids"]:
                    errors.append(f"{where}: objective evidence {t['evidence_id']} is not in the row's evidence_ids")
                elif not any(q["value"] == t["value"] and q["unit"] == t["unit"] for q in ev["quantities"]):
                    errors.append(f"{where}: objective {t['name']} {t['value']} {t['unit']} is not a quantity of "
                                  f"{t['evidence_id']} (no number without a source)")
        for other in k.get("disputed_with", []):
            if other not in ix["decisions"] or other == d["id"]:
                errors.append(f"{where}: disputed_with names unknown row {other}")
        for entry in k.get("informed_by", []):
            if entry["row"] not in ix["decisions"] or entry["row"] == d["id"]:
                errors.append(f"{where}: informed_by names unknown row {entry['row']}")
        if "corrects" in k or "correction_reason" in k:
            target = k.get("corrects")
            if not target or not k.get("correction_reason"):
                errors.append(f"{where}: a correction names the row it corrects (keys.corrects) and why "
                              "(keys.correction_reason)")
            elif target == d["id"] or target not in ix["decisions"]:
                errors.append(f"{where}: corrects names unknown row {target}")
            elif record_file(target) != record_file(d["id"]):
                errors.append(f"{where}: a correction belongs to the same record file as the row it corrects "
                              f"({target} is in {record_file(target)}.json)")
            else:
                seen, step = {d["id"]}, target
                while step in ix["decisions"]:
                    if step in seen:
                        errors.append(f"{where}: corrections form a cycle through {step}")
                        break
                    seen.add(step)
                    step = ix["decisions"][step]["keys"].get("corrects")
    for e in corpus["evidence"]:
        k = e.get("keys")
        if not k:
            continue
        for p in k["problem_ids"]:
            if p not in register:
                errors.append(f"{e['id']}: problem_id {p} is not a row of data/ISSUES_AND_ROUTES.md")
        terms(e["id"], k.get("components", []), names, "component")
        terms(e["id"], k.get("behaviours", []), vocab["behaviours"], "behaviour")
    for found in disputes(corpus["decisions"]):
        for a, b in found["unacknowledged_pairs"]:
            where = found["problem_id"] if found["problem_id"] != "-" else f"symptom {found['symptom']}"
            errors.append(f"disputed: {a} (worked) and {b} (failed) share {where}, operation "
                          f"{found['operation_type']} and conditions {found['conditions']}. Name the condition that "
                          "differs, or record the disagreement in keys.disputed_with of your own row. "
                          "Never merge or delete either row.")
    return errors


def lock_entries(corpus):
    """Append-only parts (held-out rows left out): outcomes from CHEPTA runs, every informed_by list, every
    correction (keys.corrects with keys.correction_reason), and the ids of all indexed rows, so that a correction
    cannot be added to a row afterwards."""
    rows, _ = visible_decisions(corpus)
    rows = sorted(rows, key=lambda d: d["id"])
    return {"outcomes": {d["id"]: copy.deepcopy(d["keys"]["outcome"]) for d in rows
                         if d["keys"]["outcome"]["basis"] == "chepta_run"},
            "informed_by": {d["id"]: copy.deepcopy(d["keys"]["informed_by"]) for d in rows
                            if d["keys"].get("informed_by")},
            "corrections": {d["id"]: {"corrects": d["keys"]["corrects"],
                                      "correction_reason": d["keys"].get("correction_reason")}
                            for d in rows if d["keys"].get("corrects")},
            "indexed": [d["id"] for d in rows]}


def lock_errors(corpus, lock):
    errors, now = [], lock_entries(corpus)
    hidden = held_out(corpus)
    for key, outcome in lock.get("outcomes", {}).items():
        if key in hidden:
            continue
        if key not in now["outcomes"]:
            errors.append(f"{key}: an outcome from a CHEPTA run was deleted; rows are never deleted "
                          "(dataset/index/outcomes.lock.json)")
        elif now["outcomes"][key] != outcome:
            errors.append(f"{key}: an outcome from a CHEPTA run was edited; add a new row (for a new engine version, "
                          "new runs or a correction) instead of overwriting it")
    for key, entries in lock.get("informed_by", {}).items():
        if key in hidden:
            continue
        if now["informed_by"].get(key, [])[:len(entries)] != entries:
            errors.append(f"{key}: an informed_by entry was edited or deleted; the list is append-only")
    for key, entry in lock.get("corrections", {}).items():
        if key in hidden:
            continue
        if now["corrections"].get(key) != entry:
            errors.append(f"{key}: a correction (keys.corrects, keys.correction_reason) was edited or removed; "
                          "corrections are append-only: add a new correcting row instead")
    indexed = set(lock.get("indexed", []))
    for key in now["corrections"]:
        if key in indexed and key not in lock.get("corrections", {}):
            errors.append(f"{key}: keys.corrects was added to a row that was already indexed; a correction is a "
                          "new row")
    return errors


# ---------- index ----------

def summary(rows, current, uses, ix, origins, withdrawn=()):
    papers, files = set(), set()
    for d in rows:
        papers |= row_groups(d, "decisions", ix)[1]
        files.add(origins.get(d["id"], "?"))
    used = [u for d in rows for u in uses.get(d["id"], [])]
    counted = [d for d in rows if "summarises" not in d["keys"]]  # a lesson's runs are counted in its rows
    return {"rows": len(rows),
            "counts": {s: sum(1 for d in counted if d["id"] in current and d["keys"]["outcome"]["status"] == s)
                       for s in STATUSES_SHOWN},
            "lessons": sum(1 for d in rows if "summarises" in d["keys"]),
            "superseded": sum(1 for d in rows if d["id"] not in current and d["id"] not in withdrawn),
            "withdrawn": sum(1 for d in rows if d["id"] in withdrawn),
            "papers": len(papers), "files": sorted(files),
            "used": {h: sum(1 for u in used if u["helped"] == h) for h in ("yes", "partly", "no")}}


def build_index(corpus, origins, register=None):
    register = register if register is not None else register_rows()
    ix = pipeline.indexes(corpus)
    rows, hidden = visible_decisions(corpus)
    withdrawn = corrected_by(rows)
    current = {r["id"] for group in condition_sets(rows).values() for r in current_rows(group, withdrawn)}
    uses = used_in(rows, origins)
    found = disputes(rows)
    problems = []
    for problem, level in register.items():
        mine = [d for d in rows if d["keys"].get("problem_id") == problem]
        keyed_evidence = [e for e in corpus["evidence"] if e["id"] not in hidden
                          and problem in e.get("keys", {}).get("problem_ids", [])]
        s = summary(mine, current, uses, ix, origins, withdrawn)
        for e in keyed_evidence:
            s["files"] = sorted(set(s["files"]) | {origins.get(e["id"], "?")})
        s["papers"] = len({src for d in mine for src in row_groups(d, "decisions", ix)[1]}
                          | {src for e in keyed_evidence for src in row_groups(e, "evidence", ix)[1]})
        problems.append({"id": problem, "level": level,
                         "operations": sorted({d["keys"]["operation_type"] for d in mine}),
                         "behaviours": sorted({b for d in mine for b in d["keys"]["behaviours"]}
                                              | {b for e in keyed_evidence for b in e["keys"].get("behaviours", [])}),
                         "components": sorted({c for d in mine for c in d["keys"]["components"]}
                                              | {c for e in keyed_evidence for c in e["keys"].get("components", [])}),
                         "disputed": sum(1 for f in found if f["problem_id"] == problem), **s})
    pairs = {}
    for d in rows:
        if "symptom" in d["keys"]:
            pairs.setdefault((d["keys"]["operation_type"], d["keys"]["symptom"]), []).append(d)
    simulation = [{"operation": op, "symptom": sym,
                   "disputed": sum(1 for f in found if f["operation_type"] == op and f["symptom"] == sym),
                   **summary(group, current, uses, ix, origins, withdrawn)} for (op, sym), group in sorted(pairs.items())]
    general = {}
    for d in rows:
        if d["keys"]["kind"] == "design-rule" and "problem_id" not in d["keys"]:
            general.setdefault(d["keys"]["operation_type"], []).append(d)
    design = [{"operation": op, "behaviours": sorted({b for d in group for b in d["keys"]["behaviours"]}),
               "disputed": sum(1 for f in found if f["operation_type"] == op and f["problem_id"] == "-"
                               and f["symptom"] == "-"),
               **summary(group, current, uses, ix, origins, withdrawn)} for op, group in sorted(general.items())]
    data = {"about": "Generated by python scripts/kb.py index from dataset/records/ and data/ISSUES_AND_ROUTES.md. "
                     "Do not edit. Held-out groups are left out.",
            "problems": problems, "simulation": simulation, "general_design_rules": design}

    def counts(p):
        c, u = p["counts"], p["used"]
        return f"{c['worked']}/{c['failed']}/{c['lead']}/{c['untested']}", f"{u['yes']}/{u['partly']}/{u['no']}"

    lines = ["# Knowledge-base index (generated; do not edit)", "",
             "People: the same rows as plain sentences are in [rules-readable.md](rules-readable.md).", "",
             "Made by `python scripts/kb.py index` from dataset/records/ and data/ISSUES_AND_ROUTES.md; held-out "
             "groups left out. Next: `python scripts/kb.py query` with `--problem`, `--behaviour`, `--components`, "
             "`--operation`, `--symptom`, `--kind` or `--status`, then `python scripts/kb.py show <row id>`. "
             "Terms: `python scripts/kb.py terms`.", "",
             "W/F/L/U: rows worked / failed / lead / untested (for CHEPTA runs, the latest engine per condition). "
             "D: disputed sets (worked against failed, or rows naming each other in disputed_with). P: sources (papers, books). Used y/p/n: later cases it helped / partly / not. "
             "Files: dataset/records/<file>.json.", "",
             "## Design: one line per register problem", "",
             "| problem | level | operations | behaviours | W/F/L/U | D | P | used y/p/n | files |",
             "|---|---|---|---|---|---|---|---|---|"]
    for p in problems:
        wflu, used = counts(p)
        lines.append(f"| {p['id']} | {p['level']} | {','.join(p['operations']) or '-'} | "
                     f"{','.join(p['behaviours']) or '-'} | {wflu} | {p['disputed']} | {p['papers']} | {used} | "
                     f"{','.join(p['files']) or '-'} |")
    lines += ["", "## Simulation: one line per operation and symptom", "",
              "| operation | symptom | W/F/L/U | D | P | used y/p/n | files |", "|---|---|---|---|---|---|---|"]
    for p in simulation:
        wflu, used = counts(p)
        lines.append(f"| {p['operation']} | {p['symptom']} | {wflu} | {p['disputed']} | {p['papers']} | {used} | "
                     f"{','.join(p['files'])} |")
    lines += ["", "## General design rules: one line per operation", "",
              "| operation | behaviours | W/F/L/U | D | P | used y/p/n | files |", "|---|---|---|---|---|---|---|"]
    if not design:
        lines.append("| (none yet) | - | - | - | - | - | - |")
    for p in design:
        wflu, used = counts(p)
        lines.append(f"| {p['operation']} | {','.join(p['behaviours']) or '-'} | {wflu} | {p['disputed']} | {p['papers']} | {used} | "
                     f"{','.join(p['files'])} |")
    return "\n".join(lines) + "\n", json.dumps(data, indent=2, ensure_ascii=False) + "\n"


# ---------- the page for people ----------

BASIS_WORDS = {"measured": "measured", "paper_simulation": "paper's simulation", "chepta_run": "CHEPTA run",
               "lab_inference": "Lab's reasoning", "textbook": "book or review"}


def plain(term):
    return term.replace("-", " ")


def source_label(source_id, sources):
    s = sources.get(source_id)
    if not s:
        return source_id
    if s.get("cite_as"):  # for surnames the first-and-last-word rule gets wrong
        return f"{s['cite_as']} {s['year']}" if s.get("year") else s["cite_as"]
    names = [a.strip() for a in s.get("authors", "").split(";") if a.strip()]
    surname = lambda n: n.split()[-1] if n.split() else n
    who = (surname(names[0]) if len(names) == 1 else f"{surname(names[0])} & {surname(names[1])}" if len(names) == 2
           else f"{surname(names[0])} et al.") if names else source_id
    return f"{who} {s['year']}" if s.get("year") else who


def source_reference(source_id, sources):
    """'Author Year, *short title* (link)' for the readable page."""
    s = sources.get(source_id)
    if not s:
        return source_id
    words = re.split(r"[:(]", s.get("title", ""))[0].split()
    title = " ".join(words[:7]) + ("…" if len(words) > 7 else "")
    link = f"https://doi.org/{s['doi']}" if s.get("doi") else s.get("url")
    return source_label(source_id, sources) + (f", *{title}*" if title else "") + (f" ({link})" if link else "")


def status_words(o, kind=None):
    """The outcome in plain words: what the status means and who showed it."""
    basis = o["basis"]
    if kind == "case-decision" and basis == "paper_simulation":
        return (f"{o['status']} — shown by the paper's own simulation; Lab's runs of it are in the run log "
                "of this plant")
    if o["status"] == "lead":
        return ("lead — from the literature, not yet tested by Lab" if basis == "textbook"
                else "lead — a suggestion, not yet tested")
    if o["status"] == "untested":
        return "untested — Lab's idea, not yet tested"
    if basis == "chepta_run":
        return (f"worked — Lab ran it in CHEPTA ({o['engine']}) and it converged" if o["status"] == "worked"
                else f"failed — Lab's CHEPTA run ({o['engine']}) did not converge or missed its target")
    who = {"textbook": "the source's own worked example", "paper_simulation": "the source's own simulation",
           "measured": "measurements in the source"}.get(basis, BASIS_WORDS.get(basis, basis))
    return (f"worked — shown by {who}; not yet run by Lab" if o["status"] == "worked"
            else f"failed — {who} shows it does not work; not yet run by Lab")


def row_id_comment(d, withdrawn=None):
    """The row id for lookup, hidden from the rendered page (kb.py show <id>), with the ids of its corrections."""
    text = d["id"]
    if d["id"] in (withdrawn or {}):
        text += "; corrected by " + ", ".join(withdrawn[d["id"]])
    if d["keys"].get("corrects"):
        text += "; corrects " + d["keys"]["corrects"]
    return f"<!-- {text} -->"


CORRECTED = "Corrected by a later row, listed with the corrected version; this one no longer counts."


def linked(text, sources):
    """Each catalogued paper named in the text, linked to its DOI or URL (longest names first)."""
    for key in sorted(sources, key=lambda key: -len(source_label(key, sources))):
        label, s = source_label(key, sources), sources[key]
        link = f"https://doi.org/{s['doi']}" if s.get("doi") else s.get("url")
        if link and label in text and f"[{label}]" not in text:
            text = re.sub(rf"(?<!\[){re.escape(label)}(?!\])", f"[{label}]({link})", text)
    return text


def readable_plain(d, ix, sources, withdrawn=None, plant=None):
    """A row with plain fields: title, then When / Do / Why / Check / Result, status and source, one per line.
    A row withdrawn by a correction is struck through; a correcting row shows its reason. On a topic page a plant
    lesson names its plant (plant = the case)."""
    k, plain = d["keys"], d["keys"]["plain"]
    withdrawn = withdrawn or {}
    title = f"**{plain['title'].rstrip('.')}**"
    lines = [f"- ~~{title}~~ {CORRECTED}" if d["id"] in withdrawn else f"- {title}"]
    if plant:
        lines.append(f"  - From Lab's own plant: [{plant}](../plants/{plant}.md).")
    if k.get("corrects"):
        lines.append(f"  - Correction: {k['correction_reason']}")
    for field, label in (("when", "When"), ("do", "Do"), ("why", "Why"), ("check", "Check"), ("result", "Result")):
        if plain.get(field):
            lines.append(f"  - {label}: {linked(plain[field], sources)}")
    if k.get("objective", {}).get("judged_on"):
        lines.append(f"  - Judged on: {linked(k['objective']['judged_on'], sources)}")
    if k.get("summarises"):
        lines.append(f"  - Summarises {len(k['summarises'])} rows of "
                     + ("the plant's run log." if plant else "the run log below."))
    lines.append(f"  - Status: {status_words(k['outcome'], k['kind'])}.")
    if k.get("disputed_with"):
        lines.append("  - Another rule disagrees with this one; both are kept.")
    refs = []
    if k.get("source"):
        refs.append(f"{source_reference(k['source']['source_id'], sources)}, {k['source']['locator']}")
    for e_id in d["evidence_ids"]:
        e = ix["evidence"].get(e_id)
        for b in (e["block_ids"] if e else []):
            block = ix["blocks"].get(b)
            if block:
                refs.append(f"{source_reference(block['source_id'], sources)}, {block['locator']}")
    note = plain.get("note")
    tail = (" Lab has not reread the source for this summary." if note == NOT_REREAD
            else f" {note}" if note else "")
    lines.append(f"  - Source: {'; '.join(dict.fromkeys(refs)) or 'no source'}.{tail} {row_id_comment(d, withdrawn)}")
    return "\n".join(lines)


def readable_line(d, ix, sources, withdrawn=None, plant=None):
    withdrawn = withdrawn or {}
    k, o = d["keys"], d["keys"]["outcome"]
    if k.get("plain"):
        return readable_plain(d, ix, sources, withdrawn, plant)
    text = (k.get("statement") or f"{d['operation'].rstrip('.')}. Expected: {d['expected_change']}").strip()
    status = f"{o['status']}, {BASIS_WORDS.get(o['basis'], o['basis'])}" + (f" ({o['engine']})" if o["engine"] else "")
    refs = []
    if k.get("source"):
        refs.append(f"{source_label(k['source']['source_id'], sources)}, {k['source']['locator']}")
    for e_id in d["evidence_ids"]:
        e = ix["evidence"].get(e_id)
        for b in (e["block_ids"] if e else []):
            block = ix["blocks"].get(b)
            if block:
                refs.append(f"{source_label(block['source_id'], sources)}, {block['locator']}")
    refs = list(dict.fromkeys(refs))
    when = ", ".join(plain(c) for c in k["conditions"])
    if d["id"] in withdrawn:
        parts = [f"- ~~**{text}** {status}; {'; '.join(refs) or 'no source'}.~~"]
    else:
        parts = [f"- **{text}** {status}; {'; '.join(refs) or 'no source'}."]
    if when:
        parts.append(f"When: {when}.")
    if k.get("disputed_with"):
        parts.append("Disagrees with another row.")
    if k.get("corrects"):
        parts.append(f"Correction: {k['correction_reason']}")
    if d["id"] in withdrawn:
        parts.append(CORRECTED)
    parts.append(row_id_comment(d, withdrawn))
    return " ".join(parts)


# The topic pages: every rule in plain words lands on exactly one, the first whose test it passes.
# A topic over TOPIC_MAX rules is split (a test enforces it); the last topic catches what no other takes.
TOPIC_MAX = 30
TOPICS = [
    ("property-methods", "Property methods",
     "Wrong phases or volatilities: which thermodynamic model and parameters to use and check",
     lambda k: k["kind"] == "simulation-rule" and k.get("symptom") == "wrong-phase"),
    ("recycle-convergence", "Recycle convergence",
     "Recycle loops, tears, make-ups and flashes inside loops that do not close",
     lambda k: k["kind"] == "simulation-rule" and k["operation_type"] in ("recycle", "flash", "purge")),
    ("column-convergence", "Column convergence",
     "Columns that fail, are slow or miss a target: starting profiles, solvers, steady states",
     lambda k: k["kind"] == "simulation-rule"),
    ("safety", "Inherent safety",
     "Safer routes from the first flowsheet: principles, indices and missing hazard data",
     lambda k: "inherent-safety" in k["conditions"]),
    ("heat-integration", "Heat integration",
     "Pinch analysis, heat pumps, vapour recompression, using process heat",
     lambda k: k["operation_type"] == "heat-integration"),
    ("reactive-distillation", "Reactive distillation and esterification",
     "Reaction and separation in one unit: feasibility, column design, catalysts, water-removing membranes",
     lambda k: k["operation_type"] in ("reactive-distillation", "pervaporation", "membrane")),
    ("azeotropes", "Azeotropes and two liquid phases",
     "Breaking azeotropes: entrainers, solvents, decanters, pressure swing",
     lambda k: k["operation_type"] in ("azeotropic-distillation", "extractive-distillation", "decanter",
                                       "pressure-swing-distillation")),
    ("reactors-recycles", "Reactors, routes and recycles",
     "Reactor type, route choice, reactant recycles and purges",
     lambda k: k["operation_type"] in ("cstr", "pfr", "equilibrium-reactor", "reactor-evaporator", "recycle",
                                       "purge", "process-route")),
    ("separation-choice", "Separation choice and distillation design",
     "Which separation to use, column pressure, sequences, extraction, absorbers",
     lambda k: k["operation_type"] in ("distillation", "extraction", "absorber-column", "flash", "heat-exchange")),
    ("other", "Other rules", "Rules no other topic takes yet", lambda k: True),
]
RULES_DIR = INDEX_READABLE.parent / "rules"
LESSONS_BY_TOPIC = INDEX_READABLE.parent / "lessons-by-topic.md"
PLANTS_DIR = INDEX_READABLE.parent / "plants"
NOT_PLAIN = ("not-yet-plain", "Rules not yet in plain words",
             "Literature rules still in their one-line form, until they are rewritten")


def topic_of(d):
    """The topic of a rule; a general plant lesson goes where a simulation rule (if it has a symptom) or a design
    rule of its keys would."""
    k = d["keys"]
    if k["kind"] == "case-decision":
        k = dict(k, kind="simulation-rule" if k.get("symptom") else "design-rule")
    return next(slug for slug, _, _, test in TOPICS if test(k))


def is_lesson(d):
    return "summarises" in d["keys"]


LESSON_TOPICS = ["Product grades", "Property selection and phase checks", "Column convergence and specifications",
                 "Recycles and plant closure", "Exchangers and heat", "Reactors", "Other units"]


def lesson_topic(d):
    """The topic of a plant lesson on the front page (a coarse grouping for readers, not a key)."""
    k = d["keys"]
    op = k["operation_type"]
    if "product-grade" in k["conditions"]:
        return "Product grades"
    if k.get("symptom") == "wrong-phase" or op == "flash" or "property-method" in k["conditions"]:
        return "Property selection and phase checks"
    if op in ("distillation", "absorber-column", "extractive-distillation", "azeotropic-distillation",
              "pressure-swing-distillation"):
        return "Column convergence and specifications"
    if op in ("recycle", "purge"):
        return "Recycles and plant closure"
    if op in ("heat-exchange", "heat-integration"):
        return "Exchangers and heat"
    if op in ("pfr", "cstr", "equilibrium-reactor", "reactor-evaporator"):
        return "Reactors"
    return "Other units"


def is_general_lesson(d):
    return is_lesson(d) and GENERAL_LESSON in d["keys"]["conditions"]


COMMIT_ENGINE = re.compile(r"^chepta@([0-9a-f]{7,40})$")


def engine_note(group):
    """One line for readers who do not program: an engine named by a commit is not a release."""
    commits = sorted({m.group(1) for d in group
                      for m in [COMMIT_ENGINE.match(d["keys"]["outcome"].get("engine") or "")] if m})
    if not commits:
        return []
    return [f"Engine names: a number such as 0.6.2 is a CHEPTA release; {', '.join(commits)} "
            f"{'is an unreleased development version' if len(commits) == 1 else 'are unreleased development versions'}"
            " of CHEPTA (a commit), later than release 0.6.2 and not yet released. Results on it are labelled "
            "separately from the release's.", ""]


def ranked_rows(group, withdrawn=()):
    """Best-supported first: worked, failed, lead, untested; then by operation and id. Rows withdrawn by a
    correction come last."""
    order = {s: i for i, s in enumerate(STATUSES_SHOWN)}
    return sorted(group, key=lambda d: (d["id"] in withdrawn, order.get(d["keys"]["outcome"]["status"], 9),
                                        d["keys"]["operation_type"], d["id"]))


HOW_TO_READ = ("Each rule starts with what to do in one line, then When (the situation you recognise), Do, Why, "
               "Check (how to verify it, in CHEPTA where it applies) and Result (what the source got), then its "
               "status and source with page. A lead is a rule from the literature that Lab has not yet tested.")


def build_pages(corpus, origins, sources=None):
    """Every page for people: {path: text}. The front page, one page per topic, one page per plant's run log."""
    sources = sources if sources is not None else sources_catalogue()
    ix = pipeline.indexes(corpus)
    rows, _ = visible_decisions(corpus)
    rules = [d for d in rows if d["keys"]["kind"] in RULE_KINDS]
    topics = {slug: [] for slug, *_ in TOPICS}
    for d in rules:
        if d["keys"].get("plain"):
            topics[topic_of(d)].append(d)
    for d in rows:
        if is_general_lesson(d) and d["id"] not in corrected_by(rows):
            topics[topic_of(d)].append(d)
    not_plain = [d for d in rules if not d["keys"].get("plain")]
    withdrawn = corrected_by(rows)
    count = lambda group: sum(1 for d in group if d["id"] not in withdrawn)  # corrected rows no longer count
    line = lambda d: readable_line(d, ix, sources, withdrawn,
                                   origins.get(d["id"]) if d["keys"]["kind"] == "case-decision" else None)
    plant_line = lambda d: readable_line(d, ix, sources, withdrawn)
    plants = {}
    for d in rows:
        if d["keys"]["kind"] not in RULE_KINDS:
            plants.setdefault(origins.get(d["id"], "unknown"), []).append(d)
    pages = {}
    back = "[All topics](../rules-readable.md)"

    def rule_page(title, covers, group):
        lines = [f"# {title} (generated; do not edit)", "", f"{covers}. {count(group)} rules. {back}", "",
                 HOW_TO_READ, ""] + engine_note(group)
        for d in ranked_rows(group, withdrawn):
            lines += [line(d), ""]
        return "\n".join(lines).rstrip("\n") + "\n"

    toc = []
    for slug, title, covers, _ in TOPICS:
        if topics[slug]:
            pages[RULES_DIR / f"{slug}.md"] = rule_page(title, covers, topics[slug])
            toc.append(f"| [{title}](rules/{slug}.md) | {covers} | {count(topics[slug])} |")
    if not_plain:
        slug, title, covers = NOT_PLAIN
        pages[RULES_DIR / f"{slug}.md"] = rule_page(title, covers, not_plain)
        toc.append(f"| [{title}](rules/{slug}.md) | {covers} | {count(not_plain)} |")
    plant_toc = []
    for case, group in sorted(plants.items()):
        lessons = [d for d in group if is_lesson(d)]
        log = [d for d in group if not is_lesson(d)]
        if lessons:
            lines = [f"# Lessons: {case} (generated; do not edit)", "",
                     "What the plant taught, for a process engineer: each lesson summarises several runs or decisions "
                     "below, with When / Do / Why / Check / Result, what it was judged against, its status and "
                     "source. A lesson that holds beyond this plant is also on its topic page. The run log follows "
                     f"under \"Runs behind these lessons\"; its rows still count as the evidence. {back}", ""]
            lines += engine_note(group)
            units = {}
            for d in lessons:
                units.setdefault(d["keys"]["operation_type"], []).append(d)
            for unit, mine in sorted(units.items()):
                lines += [f"## {plain(unit)} ({count(mine)})", ""]
                for d in ranked_rows(mine, withdrawn):
                    lines += [plant_line(d), ""]
            lines += ["## Runs behind these lessons", "",
                      "One line per decision or CHEPTA run, grouped by unit, best-supported first; the row id is in an "
                      "HTML comment for `kb.py show`. A struck-through line was corrected by a later row and no longer "
                      "counts; the correcting row gives its reason.", ""]
            head = "###"
        else:
            lines = [f"# Run log: {case} (generated; do not edit)", "",
                     "Run log of the plant, not yet written as lessons. One line per decision or CHEPTA run, grouped "
                     f"by unit, best-supported first; the row id is in an HTML comment for `kb.py show`. A "
                     f"struck-through line was corrected by a later row and no longer counts; the correcting row gives "
                     f"its reason. {back}", ""] + engine_note(group)
            head = "##"
        units = {}
        for d in log:
            units.setdefault(d["keys"]["operation_type"], []).append(d)
        for unit, mine in sorted(units.items()):
            lines += [f"{head} {plain(unit)} ({count(mine)})", ""] + [plant_line(d) for d in ranked_rows(mine, withdrawn)] + [""]
        pages[PLANTS_DIR / f"{case}.md"] = "\n".join(lines).rstrip("\n") + "\n"
        plant_toc.append(f"| [{case}](plants/{case}.md) | {count(lessons) or '-'} | {count(log)} |")
    front = ["# Rules in plain words (generated; do not edit)", "",
             "Pick a topic below; each page lists its rules, best-supported first.",
             HOW_TO_READ,
             "Agents use [problems.md](problems.md) and `python scripts/kb.py query` instead; the plants' run logs "
             "are listed at the end.", "",
             "| Topic | What it covers | Rules |", "|---|---|---|"] + toc
    lessons_all = [d for d in rows if is_lesson(d) and d["id"] not in withdrawn]
    reviewed = lambda group: sum(1 for d in group if d["keys"].get("record_status") not in (None, "draft"))
    literature = [d for d in rules if d["id"] not in withdrawn]
    by_topic = {}
    for d in lessons_all:
        by_topic.setdefault(lesson_topic(d), []).append(d)
    if by_topic:
        page = ["# Lessons across the plants, by topic (generated; do not edit)", "",
                "What Lab's plants taught, gathered across cases by topic. Each lesson links to its plant page, which "
                "keeps When / Do / Why / Check / Result, its source and the runs behind it. Reviewed guidance is a row "
                "whose review is recorded; every other line is an observation from Lab's runs, labelled with its "
                "status. [All topics](rules-readable.md)", "",
                "| Kind | Rows | Reviewed guidance | Observations or leads |", "|---|---|---|---|",
                f"| Plant lessons (Lab's runs) | {len(lessons_all)} | {reviewed(lessons_all)} | "
                f"{len(lessons_all) - reviewed(lessons_all)} |",
                f"| Literature rules (topic pages) | {len(literature)} | {reviewed(literature)} | "
                f"{len(literature) - reviewed(literature)} |", ""]
        for title in LESSON_TOPICS:
            group = by_topic.get(title, [])
            if not group:
                continue
            page += [f"## {title} ({len(group)})", ""]
            for d in sorted(group, key=lambda d: (origins.get(d["id"], ""), d["id"])):
                case = origins.get(d["id"], "unknown")
                page.append(f"- [{d['keys']['plain']['title']}](plants/{case}.md) ({case}; "
                            f"{d['keys']['outcome']['status']}, {d['keys'].get('record_status', 'draft')})")
            page.append("")
        pages[LESSONS_BY_TOPIC] = "\n".join(page).rstrip("\n") + "\n"
        topics_named = ", ".join(t.lower() for t in LESSON_TOPICS if t in by_topic)
        front += ["", "## Lessons across the plants", "",
                  f"[Lessons by topic](lessons-by-topic.md): {len(lessons_all)} plant lessons from Lab's runs "
                  f"({topics_named}). Reviewed guidance so far: {reviewed(lessons_all)} of {len(lessons_all)} plant "
                  f"lessons and {reviewed(literature)} of {len(literature)} literature rules; every other line is an "
                  f"observation or a lead, labelled with its status."]
    if plant_toc:
        front += ["", "## The plants: lessons, then their run logs", "",
                  "| Case | Lessons | Rows in the run log |", "|---|---|---|"] + plant_toc
    pages[INDEX_READABLE] = "\n".join(front) + "\n"
    return pages


def build_readable(corpus, origins, sources=None):
    """The front page alone."""
    return build_pages(corpus, origins, sources)[INDEX_READABLE]


def page_errors(corpus, origins):
    """Generated pages that are missing, stale, or left over from an earlier index."""
    pages = build_pages(corpus, origins)
    stale = [path for path, text in pages.items() if not path.is_file() or path.read_text() != text]
    extra = [path for folder in (RULES_DIR, PLANTS_DIR) if folder.is_dir()
             for path in sorted(folder.glob("*.md")) if path not in pages]
    return stale + extra


def write_pages(corpus, origins):
    pages = build_pages(corpus, origins)
    for folder in (RULES_DIR, PLANTS_DIR):
        folder.mkdir(parents=True, exist_ok=True)
        for path in folder.glob("*.md"):
            if path not in pages:
                path.unlink()
    for path, text in pages.items():
        path.write_text(text)


def read_lock():
    return pipeline.read_json(LOCK) if LOCK.is_file() else {"outcomes": {}, "informed_by": {}}


def index_errors(corpus, origins):
    md, js = build_index(corpus, origins)
    stale = [path for path, text in ((INDEX_MD, md), (INDEX_JSON, js)) if not path.is_file() or path.read_text() != text]
    stale += page_errors(corpus, origins)
    errors = [f"{p.relative_to(ROOT)} is stale: run python scripts/kb.py index" for p in stale]
    lock, now = read_lock(), lock_entries(corpus)
    missing = [k for k in now["outcomes"] if k not in lock.get("outcomes", {})]
    missing += [k for k, v in now["informed_by"].items() if lock.get("informed_by", {}).get(k) != v]
    missing += [k for k in now["corrections"] if k not in lock.get("corrections", {})]
    missing += [k for k in now["indexed"] if k not in set(lock.get("indexed", []))]
    if missing:
        errors.append(f"outcome lock misses {', '.join(sorted(set(missing)))}: run python scripts/kb.py index")
    return errors + lock_errors(corpus, lock)


def check_all(corpus, origins):
    errors = check_keys(corpus)
    if not errors:
        errors = index_errors(corpus, origins)
    rows, _ = visible_decisions(corpus)
    kinds = {}
    for d in rows:
        kinds[d["keys"]["kind"]] = kinds.get(d["keys"]["kind"], 0) + 1
    return errors, {"rows_by_kind": kinds, "disputed_sets": len(disputes(rows)),
                    "index": "current" if not errors else "see errors"}


def write_index(corpus, origins):
    lock = read_lock()
    errors = lock_errors(corpus, lock)
    if errors:
        raise ValueError("\n".join(errors))
    now = lock_entries(corpus)
    outcomes = dict(lock.get("outcomes", {}))
    outcomes.update({k: v for k, v in now["outcomes"].items() if k not in outcomes})
    informed = dict(lock.get("informed_by", {}))
    informed.update(now["informed_by"])  # lock_errors has checked that the old entries are a prefix
    corrections = dict(lock.get("corrections", {}))
    corrections.update({k: v for k, v in now["corrections"].items() if k not in corrections})
    indexed = sorted(set(lock.get("indexed", [])) | set(now["indexed"]))
    lock = {"about": "Append-only parts of the records, written by python scripts/kb.py index: outcomes from CHEPTA "
                     "runs, informed_by lists, corrections (keys.corrects with keys.correction_reason) and the ids "
                     "of the indexed rows. Editing or deleting one in dataset/records/, or adding keys.corrects to an "
                     "indexed row, fails the checks: add a new row or entry instead. Changing this file by hand is a "
                     "deliberate correction; say why in the commit.",
            "outcomes": dict(sorted(outcomes.items())), "informed_by": dict(sorted(informed.items())),
            "corrections": dict(sorted(corrections.items())), "indexed": indexed}
    md, js = build_index(corpus, origins)
    INDEX_MD.parent.mkdir(parents=True, exist_ok=True)
    INDEX_MD.write_text(md)
    INDEX_JSON.write_text(js)
    write_pages(corpus, origins)
    LOCK.write_text(json.dumps(lock, indent=2, ensure_ascii=False) + "\n")


# ---------- query ----------

def matches(d, args):
    k = d["keys"]
    return ((not args.problem or k.get("problem_id") == args.problem)
            and (not args.level or k.get("level") == args.level)
            and (not args.kind or k["kind"] in want(args.kind))
            and (not args.operation or k["operation_type"] in want(args.operation))
            and (not args.symptom or k.get("symptom") in want(args.symptom))
            and (not args.status or k["outcome"]["status"] in want(args.status))
            and (not args.basis or k["outcome"]["basis"] in want(args.basis))
            and all(b in k["behaviours"] for b in want(args.behaviour))
            and all(c in k["components"] for c in want(args.components)))


def locators(d, ix):
    out = []
    if d["keys"].get("source"):
        out.append(f"{d['keys']['source']['source_id']}: {d['keys']['source']['locator']}")
    for key in d["evidence_ids"]:
        e = ix["evidence"].get(key)
        for b in (e["block_ids"] if e else []):
            block = ix["blocks"].get(b)
            if block:
                out.append(f"{block['source_id']}: {block['locator']}")
    return sorted(set(out))


def compact(d, ix, origins, uses, withdrawn=None):
    k, o = d["keys"], d["keys"]["outcome"]
    status = f"{o['status']} ({o['basis']}{', ' + o['engine'] if o['engine'] else ''})"
    if withdrawn and d["id"] in withdrawn:
        status = f"WITHDRAWN, corrected by {','.join(withdrawn[d['id']])}; was {status}"
    elif k.get("corrects"):
        status += f", corrects {k['corrects']}"
    where = k.get("problem_id") or (f"symptom {k['symptom']}" if "symptom" in k else "general")
    extra = f" | runs: {len(o['run_ids'])}" if o["run_ids"] else ""
    used = uses.get(d["id"], [])
    if used:
        extra += f" | used: {len(used)} (yes {sum(1 for u in used if u['helped'] == 'yes')})"
    return (f"{d['id']} | {k['kind']} | {where} | {k['operation_type']} | {status} | "
            f"{','.join(k['components']) or '-'} | cond: {','.join(k['conditions']) or '-'}{extra} | "
            f"file: {origins.get(d['id'], '?')}\n"
            f"    {k.get('statement') or d['operation']}\n    src: {'; '.join(locators(d, ix)) or '-'}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    pr = sub.add_parser("problems", help="index lines that match")
    for name in ("level", "behaviour", "components", "operation"):
        pr.add_argument(f"--{name}", help="comma-separated list")
    q = sub.add_parser("query", help="compact matching rows")
    for name in ("problem", "level", "kind", "operation", "symptom", "status", "basis", "behaviour", "components"):
        q.add_argument(f"--{name}", help="comma-separated list" if name != "problem" else None)
    q.add_argument("--limit", type=int, default=20)
    q.add_argument("--json", action="store_true")
    s = sub.add_parser("show", help="one row in full")
    s.add_argument("id")
    for name in ("terms", "disputes", "index", "check"):
        sub.add_parser(name)
    args = parser.parse_args(argv)
    try:
        if args.command == "terms":
            v = vocabulary()
            for key in ("levels", "behaviours", "operation_types"):
                print(f"{key}: {', '.join(v[key])}")
            print(f"row kinds: {', '.join(v['row_kinds'])}")
            print(f"symptoms: {', '.join(v['symptoms']['terms'])}")
            print(f"outcome statuses: {', '.join(v['outcome_statuses'])}")
            print(f"outcome bases: {', '.join(v['outcome_bases'])}")
            print(f"components: {', '.join(v['components']['names'])}")
            return 0
        if args.command == "problems":
            md = INDEX_MD.read_text().splitlines()
            data = pipeline.read_json(INDEX_JSON)["problems"]
            keep = {p["id"] for p in data
                    if (not args.level or p["level"] in want(args.level))
                    and all(b in p["behaviours"] for b in want(args.behaviour))
                    and all(c in p["components"] for c in want(args.components))
                    and all(o in p["operations"] for o in want(args.operation))}
            header = md[md.index("## Design: one line per register problem") + 2:][:2]
            body = [l for l in md if l.startswith("| ") and l.split(" | ")[0][2:] in keep]
            print("\n".join(header + body) if body else "No matching problems.")
            return 0
        corpus, origins = pipeline.load_records()
        ix = pipeline.indexes(corpus)
        rows, hidden = visible_decisions(corpus)
        if args.command == "check":
            errors, report = check_all(corpus, origins)
            print("\n".join(errors) if errors else json.dumps(report))
            return 1 if errors else 0
        if args.command == "index":
            errors = check_keys(corpus)
            if errors:
                raise ValueError("\n".join(errors))
            write_index(corpus, origins)
            print(f"Wrote {INDEX_MD.relative_to(ROOT)}, {INDEX_JSON.relative_to(ROOT)}, {INDEX_READABLE.relative_to(ROOT)} "
                  f"with {RULES_DIR.relative_to(ROOT)}/ and {PLANTS_DIR.relative_to(ROOT)}/, "
                  f"{LOCK.relative_to(ROOT)}")
            return 0
        if args.command == "disputes":
            found = disputes(rows)
            print(json.dumps(found, indent=1) if found else "No disputed rows.")
            return 0
        uses = used_in(rows, origins)
        withdrawn = corrected_by(rows)
        if args.command == "show":
            row = next((d for d in rows if d["id"] == args.id), None)
            if row is None:
                print(f"No visible row {args.id}.")
                return 1
            evidence = [{"id": e, "claim": ix["evidence"][e]["claim"], "classification": ix["evidence"][e]["classification"],
                         "quantities": ix["evidence"][e]["quantities"], "conditions": ix["evidence"][e]["conditions"],
                         "locators": [f"{ix['blocks'][b]['source_id']}: {ix['blocks'][b]['locator']}"
                                      for b in ix["evidence"][e]["block_ids"]]}
                        for e in row["evidence_ids"] if e in ix["evidence"] and e not in hidden]
            print(json.dumps({"file": f"dataset/records/{origins.get(row['id'], '?')}.json", "row": row,
                              "evidence": evidence, "used_in": uses.get(row["id"], []),
                              "corrected_by": withdrawn.get(row["id"], [])}, indent=1, ensure_ascii=False))
            return 0
        found = sorted((d for d in rows if matches(d, args)), key=lambda d: d["id"])
        if args.json:
            print(json.dumps([{"id": d["id"], "file": origins.get(d["id"]), "keys": d["keys"],
                               "operation": d["operation"], "locators": locators(d, ix),
                               "used_in": uses.get(d["id"], []),
                               "corrected_by": withdrawn.get(d["id"], [])} for d in found[:args.limit]],
                             indent=1, ensure_ascii=False))
        else:
            print("\n".join(compact(d, ix, origins, uses, withdrawn) for d in found[:args.limit]) or "No matching rows.")
            if len(found) > args.limit:
                print(f"... {len(found) - args.limit} more; narrow the query or raise --limit.")
        return 0
    except (ValueError, OSError, KeyError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
