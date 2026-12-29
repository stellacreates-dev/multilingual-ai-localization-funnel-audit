# Multilingual AI Localization & Funnel QA Audit (EN / FR / ZH)

Editorial, conversion-funnel, and privacy-hygiene audit of AI-translated D2C copy across English, French, and Mandarin Chinese—built using structured spreadsheet evaluation and ISO/IEC 27001 PII-redaction guardrails.

## Language & QA Scope
- *English (C1 working):* Primary analysis, CRO critique, and reporting.
- *French (B1 reading/listening QA):* Nuance, tone, and register checks on headlines, modals, and support snippets (no native-copy claims).
- *Mandarin Chinese (Foundational):* Character/structure inspection and UI-overflow checks with zh_pinyin scaffolding noted where used.

## Data Caveat
Click-through rates (en_ctr, fr_ctr, zh_ctr) in data/localization_sample.csv are synthetic/illustrative values for auditing logic—not live store telemetry.

## Audit Findings & QA Workflow
1. *UI Length & Truncation Check:* Flagged French expansions (>1.25x English character length) likely to clip on mobile checkout buttons and banners.
2. *Tone & Conversion Friction:* Identified overly literal AI phrasing in French and Mandarin promotional hooks that weakens urgency or trust.
3. *Pre-LLM Privacy Hygiene:* Tagged support and checkout snippets (low, medium, high PII risk) and applied redaction rules before external AI processing.

## Repository Contents
- data/localization_sample.csv — 8 D2C funnel and support snippets with EN source, FR/ZH AI drafts, zh_pinyin, illustrative CTR benchmarks, and PII risk tags.
- notes/privacy_and_redaction_checklist.md — Pre-LLM PII scrubbing and risk-classification checklist aligned with ISO/IEC 27001 data-handling hygiene.
