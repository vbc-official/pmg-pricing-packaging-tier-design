#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="261"
SKILL_SLUG="pmg-pricing-packaging-tier-design"
REPO_URL="https://github.com/vbc-official/pmg-pricing-packaging-tier-design.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Customer Segments & Personas" "Distinct buyer types (e.g., solo creator, SMB team, enterprise IT) and their willingness to pay."
  printf '  - %s: %s\n' "Feature & Cost Inventory" "List of capabilities, unit COGS (e.g., AI tokens, storage, compute), and support intensity."
  printf '  - %s: %s\n' "Current Pricing & Conversion Data" "Existing tier distribution, upgrade triggers, ARPU, and churn/downgrade reasons (if applicable)."
  printf '  - %s: %s\n' "Competitive Benchmarks" "How top 2 to 3 alternatives price and package similar value."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Value metric evaluation matrix with unit-economics and gross-margin check."
  printf '%s\n' "2. [ ] 3-to-4 tier packaging table mapping personas, limits, and gated capabilities."
  printf '%s\n' "3. [ ] In-app paywall and upgrade trigger UX specification."
  printf '%s\n' "4. [ ] Existing-customer migration, grandfathering, and communication plan."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
