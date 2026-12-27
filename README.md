# Multilingual AI Localization & Funnel Audit (EN / FR / ZH)

Cross-market audit of AI-translated D2C funnel copy (EN, FR, ZH) using Python/pandas length-drift checks, simulated CTR gaps, and ISO 27001 PII-redaction guardrails.

## Language & QA Scope
- *English (C1 working):* Primary analysis, CRO critique, and reporting.
- *French (B1 reading/listening QA):* Nuance, tone, and register checks on headlines, modals, and support snippets (no native-copy claims).
- *Mandarin Chinese (Foundational):* Character/structure inspection and UI-overflow checks with zh_pinyin scaffolding noted where used.

## Data Caveat
Click-through rates (en_ctr, fr_ctr, zh_ctr) in data/localization_sample.csv are synthetic/illustrative values for auditing logic—not live store telemetry.
