#!/usr/bin/env bash
# Prepares design/site to be published as the site root.
# The pages reference the repo's public/ and src/ folders, so copy both in.
set -euo pipefail
cd "$(dirname "$0")/.."

rm -rf design/site/public design/site/src
cp -R public design/site/public
cp -R src design/site/src
