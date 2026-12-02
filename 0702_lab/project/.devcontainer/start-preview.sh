#!/usr/bin/env bash
set -euo pipefail

if curl --fail --silent http://127.0.0.1:3000/health >/dev/null; then
    exit 0
fi
APP_ENV=review nohup node app.js > /tmp/skv-lab7-preview.log 2>&1 </dev/null &
pid=$!
for attempt in {1..20}; do
    if curl --fail --silent http://127.0.0.1:3000/health >/dev/null; then
        exit 0
    fi
    if ! kill -0 "$pid" 2>/dev/null; then
        cat /tmp/skv-lab7-preview.log >&2
        exit 1
    fi
    sleep 0.25
done
kill "$pid" 2>/dev/null || true
cat /tmp/skv-lab7-preview.log >&2
exit 1
