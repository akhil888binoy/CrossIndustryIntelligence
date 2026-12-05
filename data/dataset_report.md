# Advertisement dataset report

> **`ads.csv` and `images/` now hold 30 DUMMY rows for loader testing.** Brands, images and
> `days_running` are invented. The report below describes the real-ad collection (0 verified).

Collection date: 2026-12-03

## Result: 0 of 30 verified advertisements

`ads.csv` contains the header only. `images/` is empty. No advertisement was collected,
so there are no per-ad source URLs, brands or start dates to document.

| Industry | Target | Collected | Shortfall |
|---|---|---|---|
| Beauty | 10 | 0 | 10 |
| Fitness | 10 | 0 | 10 |
| Finance | 10 | 0 | 10 |

## Why

The collection environment had command-line HTTP and web search, but no interactive browser
and no API credentials.

| Source | What was observed | Consequence |
|---|---|---|
| [Meta Ad Library](https://www.facebook.com/ads/library/) | `robots.txt` disallows all unlisted agents and states that automated collection needs written permission. | Ad pages were not requested. |
| [Google Ads Transparency Center](https://adstransparency.google.com/) | The page returns a JavaScript application; no image tags or first/last-shown text were found in the HTML. | No creative or date could be read. Undocumented internal endpoints were not used. |
| [TikTok Creative Center Top Ads](https://ads.tiktok.com/business/creativecenter/inspiration/topads/) | `robots.txt` allows crawling. The fetched HTML had no first/last-shown text. Its terms were not read, and whether it shows start dates was not established. | No ad could be verified. |

## How to complete it

**Manual collection (works with the sources as published):**

1. Open an ad in Meta Ad Library, which shows "Started running on <date>" (or in Google Ads
   Transparency Center, if the ad detail shows a first-shown date).
2. Check the source's terms permit saving the creative for your use, then screenshot or save it
   to `images/` as `<industry>_<nnn>.png`.
3. Record: filename, industry, brand, source URL, start date, collection date.
4. `days_running` = collection date - start date, in days. For an ad that has stopped,
   use its end date instead of the collection date and note that here.
5. Use several brands per industry and skip repeat creatives.

**Official programmatic routes (not tested):**

- Google publishes a BigQuery dataset, `bigquery-public-data.google_ads_transparency_center`.
  It needs a Google Cloud account, search results indicate it covers the EEA and Turkey only,
  and it may not supply image files.
- Meta's Ad Library API needs identity verification and a token, and by third-party accounts
  covers commercial ads only where delivered to the EU or UK.

## Limitation to carry forward

A long running duration does not show that an ad performed well.
