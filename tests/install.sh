#!/bin/sh
# Exercise the installer without reading or changing anyone's personal settings.
set -eu
cd "$(dirname "$0")/.."
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
export HOME="$root/test home"
config="$HOME/.claude"
skill="$config/skills/ship"
mkdir -p "$config"
echo original > "$config/CLAUDE.md"
ln "$config/CLAUDE.md" "$root/other rules"

./install.sh
cmp CLAUDE.md "$config/CLAUDE.md"
test "$(cat "$root/other rules")" = original
test "$(cat "$config"/backups/*)" = original
test ! -e "$skill"

echo custom > "$config/CLAUDE.md"
./install.sh --ship-only
test "$(cat "$config/CLAUDE.md")" = custom
cmp ship/SKILL.md "$skill/SKILL.md"
./install.sh --with-ship
./install.sh --with-ship
cmp CLAUDE.md "$config/CLAUDE.md"
test "$(find "$config/backups" -type f | wc -l)" -eq 2
grep -qx custom "$config"/backups/* >/dev/null

# Neither an existing folder nor a dangling link may be replaced.
mv "$skill" "$root/old-link"
mkdir "$skill"
echo mine > "$skill/SKILL.md"
echo keep > "$config/CLAUDE.md"
if ./install.sh --with-ship; then exit 1; fi
test "$(cat "$skill/SKILL.md")" = mine
test "$(cat "$config/CLAUDE.md")" = keep
mv "$skill" "$root/old-skill"
ln -s "$root/missing" "$skill"
if ./install.sh --ship-only; then exit 1; fi
test "$(readlink "$skill")" = "$root/missing"
if ./install.sh --unknown; then exit 1; fi
test "$(cat "$config/CLAUDE.md")" = keep

# A failed backup or final rename must leave both settings as they were.
export HOME="$root/interrupted"
config="$HOME/.claude"
skill="$config/skills/ship"
mkdir -p "$config" "$root/bin"
echo original > "$config/CLAUDE.md"
echo occupied > "$config/backups"
if ./install.sh --with-ship; then exit 1; fi
test ! -L "$skill"
mv "$config/backups" "$root/occupied"
printf '#!/bin/sh\nexit 1\n' > "$root/bin/mv"
chmod +x "$root/bin/mv"
if PATH="$root/bin:$PATH" ./install.sh --with-ship; then exit 1; fi
test ! -L "$skill"
./install.sh --ship-only
if PATH="$root/bin:$PATH" ./install.sh --with-ship; then exit 1; fi
cmp ship/SKILL.md "$skill/SKILL.md"
test "$(cat "$config/CLAUDE.md")" = original
test -z "$(find "$config" -name '.CLAUDE.md.*')"
echo 'Installer checks passed.'
