#!/usr/bin/env bash
set -euo pipefail

case "$APP_ENV" in
    staging|production) ;;
    *) echo "Unsupported deployment environment" >&2; exit 1 ;;
esac
npm ci --no-audit --no-fund
npm test
mkdir -p dist
tar -czf dist/review-app.tar.gz app.js package.json package-lock.json
tar -tzf dist/review-app.tar.gz
if previous=$(git describe --tags --abbrev=0 HEAD^ 2>/dev/null); then
    git log --no-merges --format='- %s (%h)' "$previous"..HEAD > dist/release-notes.md
else
    git log --no-merges --format='- %s (%h)' HEAD > dist/release-notes.md
fi
printf 'Packaged commit %s for %s\n' "$(git rev-parse --short HEAD)" "$APP_ENV"
