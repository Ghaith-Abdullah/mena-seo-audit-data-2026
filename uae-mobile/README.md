# UAE mobile landing pages across four industries

**DO-UAE-2026-12-002** · Ghaith Abdullah · Dynamic ORD · 28 December 2026

[Read the article](https://blog.ghayth-abdallah.com/blog/uae-mobile-seo-image-audit) · [Methodology](METHODOLOGY.md) · [Metadata](metadata.json) · [All studies](../README.md)

[Landing pages](data/collection.csv) · [Measurements](data/observations.csv) · [Image data](data/images.csv)

**Question.** How much image traffic can a page generate in a mobile browser without JavaScript, and how often could fixing just one file bring the measured total under 2 MB? A second check examines contact links in the HTML and the resulting layout.

## What we found

Across 171 pages we recorded 4,420 image transfers. On 42 pages they added up to at least 2 MB. Removing one largest transfer from each total would still leave 33 at or above that level. Halving that transfer would bring only five under budget. On 24 of the 42, every individual response was below 1 MB. We counted transfers, including one repeated URL on a smaller page.

![Recorded image traffic by search topic](sectors.png)

![Comparing the largest transfer with all remaining transfers on property pages 1-084 and 1-128](comparison.png)

Of 137 pages with a direct contact link, eight lacked a matching layout link. A separate stylesheet-only check on those eight confirmed the result. Seven still laid out other links. A closed menu can account for hidden controls.

[Search results](data/search.csv) · [Verify the findings](scripts/verify.py) · [Recreate charts](scripts/charts.py)
