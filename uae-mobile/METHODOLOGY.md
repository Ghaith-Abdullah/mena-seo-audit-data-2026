# UAE mobile study methodology

[Study overview](README.md) · [Published article](https://blog.ghayth-abdallah.com/blog/uae-mobile-seo-image-audit)

## From 430 web results to 171 pages

[Search records](data/search.csv) list the queries, order and host of each result. The two screening batches contain 16 English searches with ten results each for company setup and property, and 18 searches with 15 results each for digital assets and luxury goods. The latter include Arabic and Russian searches. These are general web source positions, with no verified Google ranks or simulated UAE location. The city or country is part of the search. Unequal query depth and different kinds of destinations limit sector comparisons.

We selected commercial pages serving UAE intent, including service pages, stores, listings, dealers, selected sales marketplaces, brand locators and provider support pages. We screened out 98 results including general directories, public authorities, editorial pages and unrelated offers. We retained the first eligible result per hostname in batch order after removing a leading www. That dropped 133 repeat results. Related companies can have separate hosts. We did not verify financial licensing or ownership. Search and collection URLs are research records and carry no endorsement.

[Collection log](data/collection.csv) lists all 199 attempts and their outcomes. We removed common tracking parameters, checked robots.txt and fetched HTML using a mobile user agent. We followed up to six document requests and skipped disallowed routes and unresolved robots errors. Twenty-six attempts supplied no usable HTML. Two reviewers split the 173 HTML responses by sector and checked for challenges and irrelevant content. We excluded a byte-identical copy (1-019) and a bot challenge (2-130). We kept genuine script-dependent shells. The remaining 171 pages describe this sample only.

## Browser protocol

We replayed the saved HTML as UTF-8 at the final URL in a fresh Chromium 156 context per page, with 390 × 844 CSS pixels, device scale factor 2 and mobile layout. We disabled JavaScript and service workers. We used the browser default user agent for subresources and allowed only HTTPS image and stylesheet GET requests. We bypassed certificate validation for the isolated replay behind the research proxy. No accounts, form submissions or interactions. The initial connectivity check without this setting failed to load external assets and contributed no measurements.

We took a snapshot after a seven-second wait from navigation commit with no scrolling. Each [image row](data/images.csv) is a successful HTTPS 2xx response of type Image with an image MIME type and a positive Chromium Network.loadingFinished encodedDataLength. This is an encoded transfer count including protocol overhead. We excluded inline data, failed and unfinished transfers, documents, stylesheets, scripts, video and fonts. URLs are hashed to avoid disclosing tracking strings. Page and asset hashes use SHA-256. We did not republish source HTML or contact details.

Time, network conditions, proxy behavior, cache, markup, bot defenses and server load can change counts. Disabling JavaScript suppresses some galleries and can cause native lazy-loaded images below the fold to load eagerly. This test is specific to that fallback state. It cannot estimate a typical first screen, the full user experience, Core Web Vitals or ranking impact. A zero means no qualifying completion. Pages received one measurement each.

## Reading the counts

- **total** sums eligible transfers in bytes. **largest** is the maximum or zero. **over1** counts individual transfers at least 1,000,000 bytes.
- 2 MB is a diagnostic threshold chosen for this analysis. It has no official ranking significance. For each page we subtract one largest transfer from its total, holding all other transfers constant. This upper bound on the saving from removing one response does not simulate a real redesign. We also show 1 MB and 5 MB thresholds.
- **source** flags anchor hrefs found in the parsed HTML. **layout** flags resolved hrefs whose anchor had a client rectangle and computed visibility of visible in the fallback layout. We checked tel links with at least seven digits, mailto links containing an address marker, and common WhatsApp links. **any** is the union. Layout links can be covered or offscreen. Contact forms, app-specific controls and text alone do not count. No clicks or lead outcomes were tested.

## Verify offline

Run `python scripts/verify.py` with Python 3.11 or later. It checks the data joins, page totals and article comparisons. The frozen CSV files are sufficient. To redraw the figures run `python scripts/charts.py` with Pillow and Open Sans in the specified font directory. The cover is illustrative. The figures derive from the CSV files.

The [collection](scripts/collect.py), [replay](scripts/mobile.py) and [aggregation](scripts/report.py) scripts document the original procedure. They reference the private working directory, original search lists, reviewer files and transient HTML. They are included for inspection. A live collection would produce different results. The published data allow independent arithmetic verification, without reproducing private response snapshots.
