#!/usr/bin/env bash
# Regenerate every SDK from openapi.json. Refreshes the spec first when an API checkout is found.
set -euo pipefail
cd "$(dirname "$0")/.."

API_DIR="${OPENPING_API_DIR:-../OpenPing/api}"
GENERATOR="openapitools/openapi-generator-cli:v7.28.0"
VERSION="$(cat VERSION)"

if [ -d "$API_DIR" ]; then
  (cd "$API_DIR" && uv run --quiet python -c 'import json; from app.main import app; print(json.dumps(app.openapi(), indent=2))') > openapi.json
fi

generate() {
  local lang="$1" out="$2" props="$3"
  rm -rf "$out"
  docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/local" "$GENERATOR" generate \
    -i /local/openapi.json -g "$lang" -o "/local/$out" --additional-properties="$props" >/dev/null
  echo "generated $out ($lang)"
}

generate python     python     "packageName=openping,projectName=openping,packageVersion=$VERSION"
generate typescript-fetch typescript "npmName=@openping/sdk,npmVersion=$VERSION,supportsES6=true"
generate go         go         "packageName=openping,packageVersion=$VERSION,moduleName=github.com/Ruki111/OpenPing-SDK/go"
generate php        php        "invokerPackage=OpenPing,composerPackageName=openping/openping,artifactVersion=$VERSION"
generate rust       rust       "packageName=openping,packageVersion=$VERSION"
