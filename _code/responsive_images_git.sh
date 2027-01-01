#!/usr/bin/env bash
# Transfer only the generated files from a successful main build to a clean checkout.
set -euo pipefail

if [[ "$GITHUB_REF" != refs/heads/main || ! "$GITHUB_EVENT_NAME" =~ ^(push|workflow_dispatch)$ ]]; then
  echo "Image commits require a trusted main build." >&2
  exit 1
fi
[[ "$(git rev-parse HEAD)" == "$GITHUB_SHA" ]] || exit 1
patch="$RUNNER_TEMP/responsive-images.patch"

case "$1" in
  collect)
    # Keep generated files out of the build's normal index.
    export GIT_INDEX_FILE="$RUNNER_TEMP/responsive-images.index"
    git read-tree HEAD
    git add -- _data/responsive_images.json img/generated/responsive/
    git diff --cached --binary --no-renames > "$patch"
    if [[ -s "$patch" ]]; then
      if [[ "${IMAGE_SYNC_SHA:-}" == "$GITHUB_SHA" ]]; then
        echo "The generated commit still needs image repairs. Stopping the deployment loop." >&2
        exit 1
      fi
      echo "changed=true" >> "$GITHUB_OUTPUT"
    fi
    ;;
  publish)
    remote=$(git ls-remote --exit-code origin refs/heads/main)
    if [[ "${remote%%[[:space:]]*}" != "$GITHUB_SHA" ]]; then
      echo "A newer main revision owns the next image update."
      exit 0
    fi
    git diff --cached --quiet
    git apply --cached "$patch"
    # Restrict this write token to the manifest and regular files it actually lists.
    python3 - <<'PY'
import json
import os
import subprocess

def git(*args):
    return subprocess.check_output(["git", *args])

manifest = "_data/responsive_images.json"
images = json.loads(git("show", ":" + manifest))["images"]
allowed = {manifest}
for image in images.values():
    for variant in image["variants"][:-1]:
        path = variant["path"].lstrip("/")
        if path.startswith("img/generated/responsive/") and path.endswith(".webp"):
            allowed.add(path)
records = git("diff", "--cached", "--raw", "--no-renames", "-z").split(b"\0")[:-1]
for header, name in zip(records[::2], records[1::2]):
    _, mode, _, _, status = header.split()
    if mode != b"100644" or status not in (b"A", b"M") or os.fsdecode(name) not in allowed:
        raise SystemExit(f"Unexpected change in image patch: {name!r}")
PY
    git config user.name 'github-actions[bot]'
    git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
    git commit -m "build(images): sync deployed responsive images"
    git push origin HEAD:refs/heads/main
    # A push using GITHUB_TOKEN needs an explicit deployment of the new revision.
    gh workflow run deploy.yml --ref main -f "image_sync_sha=$(git rev-parse HEAD)" \
      -f "indieweb_cache_only=${INDIEWEB_CACHE_ONLY:-false}"
    ;;
  *) echo "Usage: $0 collect|publish" >&2; exit 2 ;;
esac
