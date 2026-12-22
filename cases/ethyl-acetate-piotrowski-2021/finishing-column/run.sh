#!/bin/sh
# run.sh ENGINE_DIR RUN_ID...  Runs results-chepta-73ed65a/<id>.request.json; refuses to overwrite an output.
ENG=$1; shift; cd "$(dirname "$0")/results-chepta-73ed65a" || exit 1
for id in "$@"; do
  [ -e "$id.output.json" ] || [ -e "$id.summary.json" ] && { echo "$id: already run"; continue; }
  s=$(date +%s); node "$ENG/bin/chepta.mjs" request --time-ms ${TIME_MS:-3600000} --summary --out "$id.output.json" "$id.request.json" > "$id.summary.json" 2> "$id.stderr.txt"
  code=$?; echo "$id exit=$code wall_s=$(( $(date +%s) - s ))" | tee -a run-log.txt
done
