import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
