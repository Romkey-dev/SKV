#!/usr/bin/env bash
set -euo pipefail

test "$SOURCECRAFT_COMMIT_REF" = refs/heads/main
mkdir -p deployment
tar -czf deployment/application.tar.gz app.py requirements.txt
tar -xzf deployment/application.tar.gz -C deployment
cd deployment
python -m pip install -r requirements.txt
python app.py &
pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
python - <<'PY'
import json
import time
from urllib.error import URLError
from urllib.request import urlopen

for attempt in range(20):
    try:
        with urlopen("http://127.0.0.1:5000/health", timeout=1) as response:
            assert response.status == 200 and json.load(response)["status"] == "healthy"
        print("HTTP health check passed")
        break
    except URLError:
        if attempt == 19:
            raise
        time.sleep(0.25)
PY
