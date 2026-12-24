#!/usr/bin/env bash
# Put what is committed on main on the live site: every tracked file except the scripts.
set -euo pipefail
cd "$(dirname "$0")/.."
git diff --quiet HEAD || { echo "commit first"; exit 1; }
export GIT_INDEX_FILE; GIT_INDEX_FILE=$(mktemp -u)
trap 'rm -f "$GIT_INDEX_FILE"' EXIT
git read-tree HEAD
git rm -rq --cached README.md tools .gitignore build.py common.py
git update-index --add --cacheinfo "100644,$(git hash-object -w /dev/null),.nojekyll"
git fetch -q origin gh-pages 2>/dev/null && parent=(-p "$(git rev-parse FETCH_HEAD)") || parent=()
commit=$(git commit-tree "$(git write-tree)" "${parent[@]}" -m "Site from $(git rev-parse --short HEAD)")
git push origin "$commit:refs/heads/gh-pages"
