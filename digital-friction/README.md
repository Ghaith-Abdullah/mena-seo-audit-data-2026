# Digital friction in Lebanon and the Gulf

Ghaith Abdullah · Dynamic ORD · DO-MENA-2026-12-003

We selected 500 hostnames from searches in five markets. We could compare text on 492. On 173 extracts with cart wording, 101 also mentioned sign-in or accounts. These are prompts for testing. They do not establish compulsory accounts or lost orders.

## Publication calendar

Scheduled on [Ghaith Blog](https://blog.ghayth-abdallah.com/) at 09:00 Beirut time (07:00 UTC). These dates describe the schedule. They do not confirm that a page is live. See [machine-readable dates](schedule.json).

| Part | Scheduled publication | Article | Cover and chart |
|---|---|---|---|
| 1 | 2026-12-30 | Where can a customer get stuck? A 500-site study of Lebanon and the Gulf | [Cover 1](covers/01.webp) · [Figure 1](figures/01.png) |
| 2 | 2027-01-01 | Does your Lebanese store need a payment gateway? Run the numbers first | [Cover 2](covers/02.webp) · [Figure 2](figures/02.png) |
| 3 | 2027-01-03 | Should you build a mobile app? Test the second visit first | [Cover 3](covers/03.webp) · [Figure 3](figures/03.png) |
| 4 | 2027-01-06 | Guest checkout or forced registration? Test the forgotten password | [Cover 4](covers/04.webp) · [Figure 4](figures/04.png) |
| 5 | 2027-01-08 | Cash on delivery or online payment? Show buyers the exceptions early | [Cover 5](covers/05.webp) · [Figure 5](figures/05.png) |
| 6 | 2027-01-10 | PWA or native app? Start with a link that survives the handoff | [Cover 6](covers/06.webp) · [Figure 6](figures/06.png) |
| 7 | 2027-01-13 | What does an unnecessary feature cost after launch? | [Cover 7](covers/07.webp) · [Figure 7](figures/07.png) |

## Evidence and tools

Read the [methodology](METHODOLOGY.md) and [dataset metadata](metadata.json). The same sample informs all seven articles. Never add their denominators together or pool them with the UAE image study or the agency audit.

* [Lebanon HTML](data/pages.csv) and [additional pages](data/followups.csv)
* [Lebanon text](data/lebanon-text.csv) and [Gulf text](data/gulf.csv)
* [Policy examples](data/examples.csv) and [search inventory](data/queries.csv)
* [Payment gateway calculator](tools/gateway.html) and [app calculator](tools/app.html). Choose Download raw file and open locally. No network connection needed. Figures 2, 3 and 7 use hypothetical costs.

Run `python digital-friction/verify.py` from the repository root with Python 3.11 or later.

[Reproducible market and sector comparisons](BREAKDOWNS.md) · [Guest checkout evidence notes](POLICY-NOTES.md)

[Follow-up checks and exceptions](REVIEW.md) explain which matches were policy statements, software examples or sharing links.
