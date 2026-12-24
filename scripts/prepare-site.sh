#!/usr/bin/env bash
# Prepares design/site to be published as the site root.
# The pages reference the repo's public/ and src/ folders, so copy both in.
set -euo pipefail
cd "$(dirname "$0")/.."

rm -rf design/site/public design/site/src
cp -R public design/site/public
# Only the images the pages use. The rest of src/ is the retired Next.js app;
# publishing it put dead source on the live site for no reason.
mkdir -p design/site/src
cp -R src/assets design/site/src/assets
# The resume PDF is served from the site root, not from /public/.
cp -R public/resume design/site/resume
