# Designing SaaS Pricing Tiers, Value Metrics, and Paywalls (Thiết kế các gói giá SaaS, thước đo giá trị và điểm đặt Paywall)

> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-pricing-packaging-tier-design` | **License:** MIT

- **EN:** Designs coherent SaaS pricing and packaging architectures by selecting aligned value metrics, structuring 3-to-4 customer-centric tiers, placing high-intent paywalls, and modeling revenue and migration impact.
- **VI:** **Thiết kế các gói giá SaaS, thước đo giá trị và điểm đặt Paywall** - Xây dựng cấu trúc giá và đóng gói sản phẩm SaaS mạch lạc bằng cách chọn thước đo giá trị phù hợp, thiết kế 3 đến 4 gói theo chân dung khách hàng, đặt paywall đúng ngữ cảnh và mô phỏng doanh thu.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Designing SaaS Pricing Tiers, Value Metrics, and Paywalls** (**Thiết kế các gói giá SaaS, thước đo giá trị và điểm đặt Paywall**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Launching monetization for a new product or restructuring confusing legacy pricing tiers.
- Selecting a value metric (seats, usage volume, active contacts, workspaces) that scales naturally with customer value.
- Deciding which new features belong in Free, Pro, or Enterprise tiers without cannibalizing upgrades.
- Planning a price increase or packaging migration for existing customers without triggering backlash.

**Sample Prompts (EN / VI):**
- *"Use `pmg-pricing-packaging-tier-design` to execute Designing SaaS Pricing Tiers, Value Metrics, and Paywalls for my current project."*
- *"Áp dụng skill `pmg-pricing-packaging-tier-design` (Thiết kế các gói giá SaaS, thước đo giá trị và điểm đặt Paywall) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Designing SaaS Pricing Tiers, Value Metrics, and Paywalls."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Anchor pricing to a value metric that grows as the customer gets more value, not arbitrary feature locks.
- Keep packaging simple enough that a buyer can self-select their tier in under 30 seconds.
- Differentiate tiers by buyer persona and maturity (Individual -> Team -> Organization), not petty friction.
- Never put core security, basic onboarding, or essential bug fixes behind a paywall if it breaks trust.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Customer Segments & Personas** | Distinct buyer types (e.g., solo creator, SMB team, enterprise IT) and their willingness to pay. |
| **Feature & Cost Inventory** | List of capabilities, unit COGS (e.g., AI tokens, storage, compute), and support intensity. |
| **Current Pricing & Conversion Data** | Existing tier distribution, upgrade triggers, ARPU, and churn/downgrade reasons (if applicable). |
| **Competitive Benchmarks** | How top 2 to 3 alternatives price and package similar value. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Customer Segments & Personas": "<Distinct buyer types (e.g., solo creator, SMB te>",
  "Feature & Cost Inventory": "<List of capabilities, unit COGS (e.g., AI tokens>",
  "Current Pricing & Conversion Data": "<Existing tier distribution, upgrade triggers, AR>",
  "Competitive Benchmarks": "<How top 2 to 3 alternatives price and package si>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Select and Validate the Primary Value Metric
  - Test candidate value metrics against 3 criteria: aligns with customer value, is easy to understand/predict, and grows over time.
  - Check unit economics to ensure heavy users on high-COGS features (like AI inference) do not yield negative gross margin.

### Step 2: Structure 3 to 4 Persona-Aligned Tiers
  - Map each tier to a clear buyer stage (e.g., Free/Starter for evaluation, Growth/Pro for core teams, Enterprise for governance/scale).
  - Apply the Good-Better-Best rule: make the middle tier the obvious default for 60%+ of target buyers.

### Step 3: Assign Feature Gates and Paywall Moments
  - Classify features as Table Stakes (all tiers), Value Drivers (scale with tier), or Enterprise Enablers (SSO, SAML, audit logs, SLA).
  - Design contextual, high-intent paywalls that explain the unlocked value at the moment of need rather than dead-end errors.

### Step 4: Model Revenue and Grandfathering Strategy
  - Simulate ARPU, conversion, and gross margin impact across best, base, and conservative adoption cases.
  - Define a fair migration/grandfathering policy for existing customers (e.g., 6-to-12-month price lock before renewal).

### Step 5: Validate with Van Westendorp / Willingness-to-Pay
  - Run structured buyer interviews or Van Westendorp price-sensitivity surveys before finalizing price points.
  - Update billing entitlements, pricing page copy, and sales discount guardrails together.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Tier Clarity Cap: Limit self-serve pricing pages to 3 or 4 tiers with at most 5 to 7 bullet differentiators per tier.
- Margin Floor: Usage-based or AI-heavy tiers must maintain target gross margin (typically >= 70% for SaaS) at p95 usage.
- Free Tier Rule: Free plans should act as an acquisition and viral loop engine without starving Pro upgrade motivation.
- Notice Window: Give existing customers at least 30 to 60 days advance notice before any price or limit change takes effect.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using per-seat pricing when it actively discourages users from inviting teammates and hurts viral adoption.
- [!] Gating basic security features like 2FA behind Enterprise, creating PR backlash.
- [!] Creating 6+ overlapping tiers with add-on matrices that require a spreadsheet to quote.
- [!] Changing pricing on existing loyal customers overnight without grandfathering or clear value justification.

### Verification Checklist
- [ ] Value metric evaluation matrix with unit-economics and gross-margin check.
- [ ] 3-to-4 tier packaging table mapping personas, limits, and gated capabilities.
- [ ] In-app paywall and upgrade trigger UX specification.
- [ ] Existing-customer migration, grandfathering, and communication plan.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pmg-pricing-packaging-tier-design.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pmg-pricing-packaging-tier-design` (Windows) or `~/.gemini/config/plugins/pmg-pricing-packaging-tier-design` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pmg-pricing-packaging-tier-design/` into `.agents/skills/pmg-pricing-packaging-tier-design` or `.claude/skills/pmg-pricing-packaging-tier-design`.

### Repository Layout / Cấu trúc tệp
```text
pmg-pricing-packaging-tier-design/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pmg-pricing-packaging-tier-design/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
