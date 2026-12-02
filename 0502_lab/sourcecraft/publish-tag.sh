#!/usr/bin/env bash
set -euo pipefail

test "$SOURCECRAFT_COMMIT_REF" = refs/heads/main
test "$(git rev-parse HEAD)" = "$SOURCECRAFT_COMMIT_SHA"
test -s "dist/app-${APP_VERSION}.tar.gz"

tag="v${APP_VERSION}"
ref="refs/tags/$tag"
git check-ref-format "$ref"
current="$(git ls-remote --refs origin "$ref" | cut -f1)"
if test -n "$current"; then
    test "$current" = "$SOURCECRAFT_COMMIT_SHA"
    printf 'Release tag already points to this commit: %s\n' "$tag"
    exit 0
fi
git tag "$tag" "$SOURCECRAFT_COMMIT_SHA"
git push origin "$ref"
