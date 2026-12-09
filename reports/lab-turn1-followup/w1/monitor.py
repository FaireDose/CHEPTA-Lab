"""A convergence monitor for a recycle loop, from the error of each pass (CHEPTA's `history`: the largest relative
change of the tear streams in that pass). Decides after every pass: keep going, or stop, and why."""
import math

def fit_rate(errs):
    """Least-squares slope of log10(err) against pass number -> contraction factor r per pass, and the fit's scatter."""
    n = len(errs); xs = range(n); ys = [math.log10(max(e, 1e-300)) for e in errs]
    mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    s = sxy / sxx
    resid = [y - (my + s * (x - mx)) for x, y in zip(xs, ys)]
    return 10 ** s, (sum(r * r for r in resid) / n) ** 0.5

def verdict(errs, tol, W=16, r_conv=0.99, r_div=1.05, jump=1000.0):
    """One verdict after the last pass of `errs`."""
    e = errs[-1]
    if not math.isfinite(e): return "diverging", "the error is not a number", None
    if e < tol: return "converged", f"error {e:.1e} below the tolerance", 0
    best = min(errs)
    if e > jump * best: return "diverging", f"error {e:.1e} is {e/best:.0f} x the best so far", None
    if len(errs) < W: return "too early", f"{len(errs)} passes; need {W} to judge", None
    r, scatter = fit_rate(errs[-W:])
    if r < r_conv:
        left = math.ceil(math.log(tol / e) / math.log(r))
        return "converging", f"error shrinks x{r:.2f} per pass; about {left} passes to the tolerance", left
    if r > r_div: return "diverging", f"error grows x{r:.2f} per pass over the last {W}", None
    # flat: is it a steady drift (the same change every pass: something accumulates) or noise around a level?
    kind = "steady change every pass: a component may have no way out" if scatter < 0.05 else "no trend; it wanders"
    return "stalled", f"error stays near {e:.1e} (x{r:.3f} per pass, {kind})", None

def run_policy(errs, secs, tol, budget=60.0, cap=1800.0, W=16, stall_passes=16):
    """Replay a run under the policy. Up to `budget` s the solve runs as today. From then on, after every pass:
    stop if it is diverging; stop if converging but predicted to finish beyond `cap`; after `stall_passes` stalled
    passes in a row, stop (in the workbench: pause and ask the person, with the diagnosis)."""
    t, stalled_for = 0.0, 0
    for k in range(len(errs)):
        t += secs[k]
        v, why, left = verdict(errs[: k + 1], tol, W)
        stalled_for = stalled_for + 1 if v == "stalled" else 0
        if v == "converged": return k + 1, t, "converged", why
        if v == "diverging" and ("x the best" in why or "not a number" in why): return k + 1, t, "stopped: blew up", why
        if t < budget: continue
        if v == "diverging": return k + 1, t, "stopped: diverging", why
        if v == "converging":
            per = sum(secs[max(0, k - W + 1): k + 1]) / min(W, k + 1)
            if t + left * per > cap: return k + 1, t, "stopped: converging, but too slowly for the cap", why + f"; finish predicted at {t + left * per:.0f} s"
        if stalled_for >= stall_passes: return k + 1, t, "stopped: stalled (ask the person)", why
    return len(errs), t, "ended (history ends)", verdict(errs, tol, W)[1]
