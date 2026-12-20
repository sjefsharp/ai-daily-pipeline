#!/usr/bin/env bash
set -euo pipefail

hook=".git/hooks/commit-msg"
mkdir -p "$(dirname "$hook")"

cat > "$hook" <<'EOF'
#!/usr/bin/env bash
node scripts/commitlint_gitmoji.mjs < "$1"
EOF

chmod +x "$hook"
echo "Installed commit-msg hook: $hook"
