#!/usr/bin/env python3
"""Python runner and input validator for pmg-pricing-packaging-tier-design."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "261",
  "slug": "pmg-pricing-packaging-tier-design",
  "title": "Designing SaaS Pricing Tiers, Value Metrics, and Paywalls",
  "description": "Designs coherent SaaS pricing and packaging architectures by selecting aligned value metrics, structuring 3-to-4 customer-centric tiers, placing high-intent paywalls, and modeling revenue and migration impact.",
  "category": "Product Management & Agile",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Customer Segments & Personas",
      "detail": "Distinct buyer types (e.g., solo creator, SMB team, enterprise IT) and their willingness to pay."
    },
    {
      "field": "Feature & Cost Inventory",
      "detail": "List of capabilities, unit COGS (e.g., AI tokens, storage, compute), and support intensity."
    },
    {
      "field": "Current Pricing & Conversion Data",
      "detail": "Existing tier distribution, upgrade triggers, ARPU, and churn/downgrade reasons (if applicable)."
    },
    {
      "field": "Competitive Benchmarks",
      "detail": "How top 2 to 3 alternatives price and package similar value."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Select and Validate the Primary Value Metric",
      "actions": [
        "Test candidate value metrics against 3 criteria: aligns with customer value, is easy to understand/predict, and grows over time.",
        "Check unit economics to ensure heavy users on high-COGS features (like AI inference) do not yield negative gross margin."
      ]
    },
    {
      "stepTitle": "Structure 3 to 4 Persona-Aligned Tiers",
      "actions": [
        "Map each tier to a clear buyer stage (e.g., Free/Starter for evaluation, Growth/Pro for core teams, Enterprise for governance/scale).",
        "Apply the Good-Better-Best rule: make the middle tier the obvious default for 60%+ of target buyers."
      ]
    },
    {
      "stepTitle": "Assign Feature Gates and Paywall Moments",
      "actions": [
        "Classify features as Table Stakes (all tiers), Value Drivers (scale with tier), or Enterprise Enablers (SSO, SAML, audit logs, SLA).",
        "Design contextual, high-intent paywalls that explain the unlocked value at the moment of need rather than dead-end errors."
      ]
    },
    {
      "stepTitle": "Model Revenue and Grandfathering Strategy",
      "actions": [
        "Simulate ARPU, conversion, and gross margin impact across best, base, and conservative adoption cases.",
        "Define a fair migration/grandfathering policy for existing customers (e.g., 6-to-12-month price lock before renewal)."
      ]
    },
    {
      "stepTitle": "Validate with Van Westendorp / Willingness-to-Pay",
      "actions": [
        "Run structured buyer interviews or Van Westendorp price-sensitivity surveys before finalizing price points.",
        "Update billing entitlements, pricing page copy, and sales discount guardrails together."
      ]
    }
  ],
  "rules": [
    "Tier Clarity Cap: Limit self-serve pricing pages to 3 or 4 tiers with at most 5 to 7 bullet differentiators per tier.",
    "Margin Floor: Usage-based or AI-heavy tiers must maintain target gross margin (typically >= 70% for SaaS) at p95 usage.",
    "Free Tier Rule: Free plans should act as an acquisition and viral loop engine without starving Pro upgrade motivation.",
    "Notice Window: Give existing customers at least 30 to 60 days advance notice before any price or limit change takes effect."
  ],
  "pitfalls": [
    "Using per-seat pricing when it actively discourages users from inviting teammates and hurts viral adoption.",
    "Gating basic security features like 2FA behind Enterprise, creating PR backlash.",
    "Creating 6+ overlapping tiers with add-on matrices that require a spreadsheet to quote.",
    "Changing pricing on existing loyal customers overnight without grandfathering or clear value justification."
  ],
  "checklist": [
    "Value metric evaluation matrix with unit-economics and gross-margin check.",
    "3-to-4 tier packaging table mapping personas, limits, and gated capabilities.",
    "In-app paywall and upgrade trigger UX specification.",
    "Existing-customer migration, grandfathering, and communication plan."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
