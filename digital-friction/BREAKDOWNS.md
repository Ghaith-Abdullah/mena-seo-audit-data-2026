# Digital friction breakdowns

DO-MENA-2026-12-003 · December 28, 2026

Run `python breakdowns.py` in this folder. The tables overlap. All counts describe markers, never checkout requirements or successful sales. See [definitions](METHODOLOGY.md).

| Market | Extracts | Cart | Cart and login | App wording |
|---|---|---|---|---|
| AE | 100 | 36 | 20 | 13 |
| KW | 50 | 17 | 9 | 4 |
| LB | 192 | 65 | 41 | 14 |
| QA | 50 | 21 | 12 | 4 |
| SA | 100 | 34 | 19 | 15 |

| Sector | Extracts | Cart | Cart and login | App wording |
|---|---|---|---|---|
| auto | 54 | 2 | 0 | 4 |
| beauty | 56 | 38 | 23 | 8 |
| electronics | 51 | 35 | 25 | 3 |
| fashion | 55 | 34 | 17 | 6 |
| food | 43 | 10 | 3 | 11 |
| grocery | 43 | 21 | 13 | 13 |
| health | 55 | 2 | 1 | 2 |
| home | 49 | 31 | 19 | 2 |
| property | 51 | 0 | 0 | 1 |
| services | 35 | 0 | 0 | 0 |

## Same 192 Lebanon hosts, different observation methods

| Text | HTML | Both | Text only | HTML only | Neither |
|---|---|---|---|---|---|
| cart | cart | 64 | 1 | 6 | 121 |
| login | login | 63 | 1 | 9 | 119 |
| app | store | 11 | 3 | 6 | 172 |
| whatsapp | whatsapp | 97 | 11 | 24 | 60 |
| cash | cash_landing | 49 | 0 | 1 | 142 |

## Lebanon entry HTML and follow-up pages

| Sector | Hosts | Store | Manifest | Both | WhatsApp alone | Cash entry | Cash any | Followed hosts | Entry among followed | Any among followed |
|---|---|---|---|---|---|---|---|---|---|---|
| auto | 25 | 1 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| beauty | 25 | 2 | 2 | 0 | 5 | 16 | 16 | 14 | 10 | 10 |
| electronics | 25 | 0 | 5 | 0 | 6 | 12 | 12 | 12 | 5 | 5 |
| fashion | 24 | 1 | 1 | 0 | 4 | 12 | 16 | 15 | 7 | 11 |
| food | 17 | 4 | 6 | 2 | 2 | 3 | 5 | 5 | 1 | 3 |
| grocery | 14 | 8 | 3 | 2 | 0 | 6 | 7 | 4 | 2 | 3 |
| health | 25 | 0 | 5 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| home | 17 | 0 | 1 | 0 | 3 | 2 | 4 | 8 | 1 | 3 |
| property | 22 | 1 | 8 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| services | 6 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total | 200 | 17 | 36 | 5 | 25 | 51 | 60 | 58 | 26 | 35 |

## Direct links per Lebanon landing page

| Number of link types | Hosts |
|---|---|
| 0 | 32 |
| 1 | 46 |
| 2 | 77 |
| 3 | 45 |

Link types counted here are telephone, email and WhatsApp.
