# Sasha Gong Patreon article catalog

Built 2026-11-18 (America/New_York) from the public Patreon posts API for campaign 9363313, [patreon.com/u80682909](https://www.patreon.com/u80682909). No login. Paywalled bodies were not used.

## What’s here

| File | What it is |
|---|---|
| `raw/page_XXXX.json` | Raw API pages (73 files, 3,613 unique posts) |
| `patreon-articles.csv` / `.md` | Article translations and article-audio posts, newest first, grouped by month in the markdown |
| `patreon-episodes.csv` | Daily 每日讀報 / 粵讀天下 episode posts, with segment topics when a viewable body or public teaser listed them |
| `outlet-tally.csv` | Unique-article counts by normalized outlet |
| `all-posts.csv` / `all-posts.jsonl` | Every post with a category |
| `websearch-recent60.json` | Log of English-original searches for the most recent 60 article posts that had no URL in the post |
| `distillation-by-episode.csv` | Episode-by-episode distillation: date, video title, YouTube/Patreon links, and articles featured that day (same-day posts, conservative topic matches, or the Nov 16 YouTube list). One row per featured item, or one empty item row when an episode has none. |
| `distillation-by-episode.json` / `distillation-stats.json` | Compact page payload and counts from that distillation |
| `raw/episode-embeds.json` | Public embed.subject / chapters for 191 viewable episode posts |
| `RECONCILIATION.md` | How this catalog relates to the earlier YouTube work |
| `fetch_patreon.py` / `parse_patreon.py` / `apply_websearch_urls.py` / `build_distillation.py` | Rebuild scripts |

The Nov 16 YouTube timestamped list Kong asked about first is still at `/workspace/projects/sasha-gong/articles-cited.md`. That file no longer repeats the incomplete 30-day chapter inventory.
