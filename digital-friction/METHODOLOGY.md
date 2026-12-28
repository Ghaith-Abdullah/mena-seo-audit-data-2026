# Reading the digital friction study

Ghaith Abdullah · Dynamic ORD · December 28, 2026 · DO-MENA-2026-12-003

## Selection

We issued one Arabic and one English web search per market and sector, 100 in total. The inventory records 2,136 returned entries before exclusions, including repeats. Market means the search target, not verified business location. Sector means query group. Position is the one-based order returned for that query, not a Google rank. Searches did not simulate a local IP or a signed-in customer.

We retained HTTPS results, removing query strings, fragments, PDFs and common social, directory and noncommercial hosts. The first eligible hostname after stripping www was retained in market order LB, AE, SA, QA, KW. Subdomains can represent the same business. Candidate caps per sector were 29, 17, 17, 10 and 10 respectively. We screened out obvious error pages and selected in rounds across sectors in retrieved order until reaching market quotas. Additional hostname exclusions included directories, off-topic results and two known client domains in Lebanon. This convenience sample includes intermediaries. Language order, accessibility and result availability affect selection. The counts do not estimate national prevalence.

## Two observation methods

1. **Page text.** We used public web reader extracts for the four Gulf groups after direct retrieval errors. We applied the same reader to the selected Lebanon pages. The reader can return cached or partial text. We checked returned HTML text lines after removing line markers and normalising whitespace, requiring at least 140 characters. The Gulf selection required usable extracts. In Lebanon eight of the 200 HTML records lacked usable reader text. Join lebanon-text.csv to pages.csv on id. Together with gulf.csv this gives 492 comparable records. The chars column measures extract length. No missing text was scored zero.
2. **Lebanon HTML.** We separately requested landing HTML with a mobile user agent, checking robots rules and requiring same-host HTTPS, HTTP 200, 140 body characters and two anchors. We removed script, style, SVG, template and noscript before analysis. For fashion, electronics, home, beauty, food and grocery we considered up to two distinct same-host links per site, prioritising payment, FAQ and then shipping or delivery terms in anchor or URL. We skipped query strings, PDFs and common transaction paths. The 78 usable additional pages came from 58 of 122 sites in these sectors. Links can lead to general pages. This pass had no JavaScript execution. Hidden markup can match and client-rendered content may be missed.

## Field dictionary

All binary values record a match (1) or no match in the material examined (0). English checks ignore case. We used a deliberately narrow vocabulary.

* cart covers cart, basket, سلة التسوق and أضف للسلة. login covers log in, login, sign in, signin, my account, تسجيل الدخول and حسابي.
* cash covers cash on delivery, cash upon delivery, COD as a word and الدفع عند الاستلام or الدفع عند التوصيل. In pages.csv cash includes follow-ups, cash_landing covers only the entry page. card includes credit or debit card, Mastercard and Arabic credit-card terms. Generic “pay by card” can be missed. guest covers guest checkout, as a guest, without registering or an account, كضيف, كزائر and بدون تسجيل. Card and guest also include follow-ups.
* Reader app matches App Store, Google Play, download our/the app, حمّل التطبيق or حمل التطبيق. Reader whatsapp covers WhatsApp, Whats App or واتس.
* HTML phone and email require tel and mailto links. whatsapp checks whatsapp scheme or links to wa.me or whatsapp.com including www, api and web. store checks apps.apple.com, itunes.apple.com and play.google.com. manifest checks link rel equal to manifest. These fields, cart and login use entry HTML alone. policy_pages counts follow-ups.

Language about a restriction, a third party, a different task or an unavailable method can match. Read examples.csv for manually reviewed context. A missing marker never proves a missing feature. We did not submit orders, install apps, collect customer information or measure abandonment. We cannot infer causation, conversion rates or market shares. The calculator inputs and cost scenarios are illustrative. The aggregate verifier works offline. Dynamic sources may change and the repository does not redistribute full pages.
