#!/usr/bin/env bash
# Install the wheel outside the source tree using one stable Core release.
# GITHUB_TOKEN, when set, authenticates requests to the GitHub API.
set -euo pipefail
wheel="${1:?wheel path required}"
root=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
tag=$(curl -fsSL --retry 3 https://pypi.org/pypi/homeassistant/json | jq -er '.info.version | select(test("^[0-9]{4}\\.[0-9]+\\.[0-9]+$"))')
headers=(-H "Accept: application/vnd.github.raw")
if [[ -n "${GITHUB_TOKEN:-}" ]]; then
    headers+=(-H "Authorization: Bearer $GITHUB_TOKEN")
fi
core_file() {
    curl -fsSL --retry 3 "${headers[@]}" "https://api.github.com/repos/home-assistant/core/contents/$1?ref=$tag"
}
python=$(core_file .python-version)
echo "Testing Home Assistant $tag on Python $python"
core_file homeassistant/package_constraints.txt >"$work/constraints.txt"
"$root/tools/test-distribution.sh" "$wheel" "$python" "$work/constraints.txt"
