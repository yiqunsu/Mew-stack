#!/bin/sh
# Install local git hooks that run the same checks as CI.
#   pre-commit: python3 scripts/mew.py check
#   commit-msg: python3 scripts/mew.py lint-msg <message file>
set -e
cd "$(git rev-parse --show-toplevel)"
hooks="$(git rev-parse --git-path hooks)"
mkdir -p "$hooks"

cat > "$hooks/pre-commit" <<'EOF'
#!/bin/sh
exec python3 scripts/mew.py check
EOF

cat > "$hooks/commit-msg" <<'EOF'
#!/bin/sh
exec python3 scripts/mew.py lint-msg "$1"
EOF

chmod +x "$hooks/pre-commit" "$hooks/commit-msg"
echo "Installed pre-commit and commit-msg hooks in $hooks"
