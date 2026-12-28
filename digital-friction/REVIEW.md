# What a match means

December 28, 2026 · DO-MENA-2026-12-003 · Supplemental checks on the same sample. These tables describe web pages. There were no device installs, completed orders, messages or analytics observations.

## Reading all nine additional cash matches

These IDs join [entry records](data/pages.csv) to [follow-ups](data/followups.csv). We read the wording around each additional match. The classification concerns the statement we saw and does not verify actual fulfilment.

| ID | Page context | What the match established |
|---|---|---|
| LB003 | Kloth shipping | Cash on delivery offered |
| LB008 | Taffeta FAQ | Cash on delivery described as the only option |
| LB010 | Nakhle FAQ | Distinct online, delivery and pickup instructions |
| LB125 | Home and Deco payment policy | Multiple currencies and daily conversion |
| LB127 | Sinno Home payment information | Delivery within Lebanon |
| LB336 | Whisktaker FAQ | Cash on delivery in Lebanon |
| LB014 | Maison 123 payment terms | An explicit exception for international orders |
| LB256 | Restbits product page | A restaurant ordering platform describes a feature |
| LB285 | ala.menu product page | A sample restaurant basket on a software site |

For this one classification we prioritised the explicit exception over the general offer. Seven policy contexts and two software pages yielded nine text matches. We did not reclassify the other 51 matches as verified offers. Do not subtract two from 60 to estimate how many shops accept cash.

## WhatsApp links

We re-read the anchor destinations from the captured HTML for all 124 positive records. After URL decoding, we looked first for at least seven consecutive digits with optional leading plus in a wa.me path or phone parameter, then a wa.me/message code. One remaining link (LB510) invoked sharing text with no recipient. The page also had phone and email links. No raw numbers, tokens or messages are distributed. These rules classify syntax, not ownership, reachability or support response. [Results by ID](data/whatsapp-review.csv).

## Manifest files

For each of 36 HTML declarations we resolved the first manifest href against the landing URL. We requested same-host HTTPS files allowed by robots rules, without following redirects. We recorded HTTP exceptions and parsed successful JSON objects. start_url indicates a nonempty value. Display is the declared display field. Icons and sizes are declarations only. We did not validate icon files, start addresses, display overrides, OS behaviour, installation or caching. The 302 and off-host cases remain unknown. [Results by ID](data/manifest-review.csv).

## Interpreting the comparisons

The reader vocabulary was designed for English and Arabic and can miss translated or graphical labels. App counts include references to other companies and demonstration pages. The grouped analysis compares food and grocery with the remaining eight search groups after seeing the data. No probability sampling or statistical significance tests were used. Different subdomains can represent the same organisation. The method checks public text, links and files rather than the customer's experience.
