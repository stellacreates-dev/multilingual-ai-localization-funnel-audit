import pandas as pd

df = pd.read_csv("data/localization_sample.csv")

df["fr_len_ratio"] = (df["fr_ai_draft"].str.len() / df["en_source"].str.len()).round(2)
df["zh_len_ratio"] = (df["zh_ai_draft"].str.len() / df["en_source"].str.len()).round(2)
df["fr_ctr_gap"] = (df["fr_ctr"] - df["en_ctr"]).round(3)
df["zh_ctr_gap"] = (df["zh_ctr"] - df["en_ctr"]).round(3)
df["fr_has_replacement_char"] = df["fr_ai_draft"].str.contains("\ufffd", na=False)

summary = df[[
    "snippet_id",
    "market_tier",
    "zh_pinyin",
    "fr_len_ratio",
    "zh_len_ratio",
    "fr_ctr_gap",
    "zh_ctr_gap",
    "pii_risk",
    "fr_has_replacement_char",
]]

print(summary.to_string(index=False))
summary.to_csv("data/localization_audit_summary.csv", index=False)
