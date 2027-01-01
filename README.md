# statutory-integrations
Drop-in integration packs for statutory screening (Dify/n8n, Metabase, Airflow, OPA, STIX, OpenSanctions)


---

# DD-FRESH-JUR-US-CT-DYNAMIC-OVERWRITE-499 — Full Corporate Entity Fingerprint Index (Public Verification Layer)

**Publisher:** Strata Data LLC (dba Determination Data) · Business entities only · Non-FCRA · Zero natural-person PII

This public layer exposes **all 2394 matched corporate entity fingerprints** from the `DD-FRESH-JUR-US-CT-DYNAMIC-OVERWRITE-499` statutory cross-source reconciliation volume, so compliance engineers can run an exact local blind collision against their own vendor ledger without uploading a single name.

| Field | Public value |
|---|---|
| `entity_fingerprint` | SHA-256 derived 16-hex normalized corporate key |
| `masked_key_prefix` | First 8 hex chars for lookup sharding |
| `jurisdiction` | Sovereign statutory jurisdiction |
| `red_flag_tier` | `CROSS_SOURCE_RED_FLAG` / `SINGLE_SOURCE_WATCH` |
| `hit_source_count` | Number of orthogonal statutory sources agreeing |
| `enforcement_case_id` | `[LOCKED_TIER_149]` |
| `penalty_usd_equiv` | `[LOCKED_TIER_149]` |
| `parent_ultimate_lei` | `[LOCKED_TIER_149]` |
| `statutory_source_uri` | `[LOCKED_TIER_149]` |
| `cross_source_hard_key` | `[LOCKED_TIER_149]` |

## Single-Source Normal vs Cross-Source Contradiction (Corporate Entities)
- Jurisdiction `US_CT`: single-source corporate registry = Active / Good Standing; cross-agency orthogonal alignment = adverse statutory signal. `enforcement_case_id` / `penalty_usd_equiv` / `parent_ultimate_lei` / `statutory_source_uri` = `[LOCKED_TIER_149]`.
- Jurisdiction `US_CT`: single-source corporate registry = Active / Good Standing; cross-agency orthogonal alignment = adverse statutory signal. `enforcement_case_id` / `penalty_usd_equiv` / `parent_ultimate_lei` / `statutory_source_uri` = `[LOCKED_TIER_149]`.

## Unlock the Full Orthogonal Workpaper ($149 One-Time Software Tool License)
https://determinationdata.com/checkout/mor?sku=DD-FRESH-JUR-US-CT-DYNAMIC-OVERWRITE-499&gate=certificate&src=bait_huggingface_flagship-dd-fresh-jur-us-ct-dynamic-overwrite-499

Pure static · Zero external links · Zero macros · 100% local air-gapped execution · SHA-256 lineage + timestamp proof + Ed25519 signed audit deliverable. Under the $200/$250 corporate-card small-software expense threshold; no vendor onboarding approval required.
