# June 2026 audit methods and count reconciliation

[Study overview](README.md) · [Published article](https://blog.ghayth-abdallah.com/blog/top-seo-experts-mena-technical-audit-illusion)

The June study selected agencies and individuals surfaced in regional searches. The original methodology describes Lighthouse and DOM analysis for the highest visibility group and baseline checks for the rest. The archive lacks the complete original search results, individual Lighthouse reports and a uniform scoring rule. A new test measures a different point in time.

| JSON array | Entries | Available measures |
|---|---:|---|
| deep_audit_tier | 7 | Detailed findings including performance scores where recorded |
| baseline_health_tier | 11 | Baseline status and reported browsing checks |
| individuals_tier | 8 | Individual status records |

The [original upload](https://github.com/Ghaith-Abdullah/mena-seo-audit-data-2026/blob/4195db18efd386764976eb1e51a791966c90d796/seo_audit_raw_data.json) declares 28 entities and a zero pass rate. Its arrays contain 26 distinct names. The discrepancy could reflect an incorrect header or missing records. Neither explanation is established. A missing measurement does not establish a failure. Do not report a common pass rate from these tiers.

The [analysis file](data/seo_audit_raw_data.json) replaces the header only. The three arrays match the original. The root export is an archival copy of the same sample. Run `python verify.py` in the repository root to check consistency.
