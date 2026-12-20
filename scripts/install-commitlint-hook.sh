#!/usr/bin/env bash
set -euo pipefail

hook="$(git rev-parse --git-path hooks/commit-msg)"
mkdir -p "$(dirname "$hook")"

cat > "$hook" <<'EOF'
#!/usr/bin/env bash
node scripts/commitlint_gitmoji.mjs < "$1"
EOF

chmod +x "$hook"
echo "Installed commit-msg hook: $hook"
