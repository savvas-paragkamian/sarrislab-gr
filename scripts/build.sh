#!/usr/bin/env bash
#
# Build the website on your own computer exactly the way GitHub Pages builds it,
# then check it for broken links and missing pictures.
#
#   ./scripts/build.sh            build into the folder _site and check it
#   ./scripts/build.sh --serve    same, then show the site at http://localhost:4000
#
# Needs Docker or Podman, and Python 3. Nothing else has to be installed.
# (You never NEED to run this: GitHub builds and checks the site by itself.)

set -euo pipefail
cd "$(dirname "$0")/.."

# The very same image GitHub Pages uses to build Jekyll sites.
IMAGE="ghcr.io/actions/jekyll-build-pages:v1.0.13"

if command -v podman >/dev/null 2>&1; then
  ENGINE=podman
elif command -v docker >/dev/null 2>&1; then
  ENGINE=docker
else
  echo "Please install Docker (https://docs.docker.com/get-docker/) or Podman first." >&2
  exit 1
fi

rm -rf _site
"$ENGINE" run --rm --volume "$PWD":/site:Z --entrypoint /bin/bash "$IMAGE" -c \
  'cd "$BUNDLE_APP_CONFIG" && JEKYLL_ENV=development PAGES_REPO_NWO=local/site bin/github-pages build --source /site --destination /site/_site'

python3 scripts/check_site.py _site

if [ "${1:-}" = "--serve" ]; then
  echo "Open http://localhost:4000 - press Ctrl+C to stop."
  python3 -m http.server 4000 --directory _site
fi
