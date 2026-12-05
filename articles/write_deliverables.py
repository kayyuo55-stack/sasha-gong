#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, csv, re
from pathlib import Path

meta = json.loads(Path("/workspace/projects/sasha-gong/articles/episodes_meta.json").read_text())

def ep_date(e):
    m = re.search(r"(2026)年(\d{1,2})月(\d{1,2})日", e.get("title") or "")
    if m:
        return f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    ud = e.get("upload_date") or ""
    if len(ud) == 8:
        return f"{ud[:4]}-{ud[4:6]}-{ud[6:]}"
    return "unknown"

for e in meta:
    e["_date"] = ep_date(e)
meta_sorted = sorted(meta, key=lambda x: (x["_date"], x.get("upload_date") or "", x["id"]), reverse=True)

def ts(seconds):
    t = int(seconds or 0)
    return f"{t//60:02d}:{t%60:02d}"

# ---- Curated Nov 16 rows ----
VID = "ayWPPiGX1Qg"
VTITLE = "每日读报｜谁扳倒了黄仁勋 左派必须停止对马斯克的战争 法国以仇恨言论罪名刑事起诉作家 SpaceX新突破 卢比奥国务卿谈政治现实与未来 美国力量的道德正当性 短平快新闻｜2026年11月16日"
VURL = "https://www.youtube.com/watch?v=ayWPPiGX1Qg"
VDATE = "2026-11-16"

nov16 = [
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "03:31", "segment": "SpaceX新突破",
        "outlet": "The Economist / 经济学人",
        "headline": "source not found — she introduced it as 经济学人报道 of SpaceX catching Starship's upper stage on the launch-tower arms (Nov 14 flight; booster aborted and was destroyed off the Texas coast; heat-tile inspection; Starlink v3 satellites deployed). Web search found matching AP/BBC/Verge reports but no indexable Economist URL (economist.com returned 403 to direct probes). Do not guess the slug.",
        "article_date": "on or after 2026-11-14 (not stated as a dateline beyond the flight date)",
        "author": "",
        "article_url": "",
        "url_status": "source not found",
        "notes": "She said「我哋睇下經濟人的報道」(Cantonese sister episode) / chapter title SpaceX新突破. Main featured reading.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "05:26", "segment": "左派必须停止对马斯克的战争",
        "outlet": "The Hill / 国会山报",
        "headline": "Stop the political warfare against Elon Musk — our very survival may depend on him",
        "article_date": "2026-11-14",
        "author": "Douglas MacKinnon",
        "article_url": "https://thehill.com/opinion/campaign/6218513-musk-space-civilization-survival/",
        "url_status": "confirmed",
        "notes": "She said「本篇新聞選自國會山報」. Transcript matches the piece (Charlie Kirk, NPR/PBS/Marist violence poll, 67th IAC Mars speech). The Hill page fetch timed out; title/author/date/URL confirmed from The Hill search listing and matching text.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "08:10", "segment": "谁扳倒了黄仁勋",
        "outlet": "UnHerd",
        "headline": "Who whacked Jensen Huang?",
        "article_date": "2026-11-14",
        "author": "Tom Ough",
        "article_url": "https://unherd.com/2026/11/who-whacked-jensen-huang/",
        "url_status": "confirmed",
        "notes": "She called it a magazine commentary compiling explanations (chips/export policy, AI regulation, open-source, Anthropic/Dario Amodei, NYT leak). Transcript matches the UnHerd text almost line for line (Rubin GPU / 'charcuterie board', Denny's founding, Hasan Piker, Tripp Mickle, Glenn Greenwald, $550bn wipeout).",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "08:10", "segment": "谁扳倒了黄仁勋 (cited inside the UnHerd reading, and in her intro)",
        "outlet": "The New York Times / 纽约时报",
        "headline": "Nvidia Chief Seen as Target of Chinese Spy Plot",
        "article_date": "2026-10-29",
        "author": "Jonathan Swan, Maggie Haberman, Ana Swanson, Paul Mozur, Tripp Mickle, and Julian E. Barnes",
        "article_url": "https://www.nytimes.com/2026/10/29/us/politics/nvidia-china-jensen-huang-trump.html",
        "url_status": "confirmed",
        "notes": "In the intro she said many foreign papers, especially the NYT, asked who took down Huang. In the UnHerd reading she cites the Oct 29 NYT disclosure about Alice Huang (黄乐) and later names reporter Tripp Mickle. This is a cited source, not a separate full read.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "08:10", "segment": "谁扳倒了黄仁勋 (cited inside the UnHerd reading)",
        "outlet": "Bloomberg / 彭博社",
        "headline": "source not found — UnHerd (and her reading) says a Bloomberg report suggested Huang was distraught and faces a congressional hearing.",
        "article_date": "not stated",
        "author": "",
        "article_url": "",
        "url_status": "source not found",
        "notes": "Cited inside the UnHerd article, not a standalone segment. No confident Bloomberg URL found from that one-line mention.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "14:14", "segment": "短平快新闻 — US nationwide flight ground stop",
        "outlet": "not named in the episode",
        "headline": "FAA / US air-traffic halt after a contractor upgrade of air-traffic equipment; Friday 1,445 cancellations and Saturday 6,696 cited; described as the second nationwide no-takeoff order since 9/11; normal service expected late Friday.",
        "article_date": "event around 2026-11-13 and following weekend",
        "author": "",
        "article_url": "",
        "url_status": "outlet not named",
        "notes": "Sub-timestamps inside the 14:14–19:30 Mandarin short-news block were identified from the same-day Cantonese sister episode, not from on-screen Mandarin captions. Contemporaneous reports exist (FAA Q&A, AP, CNBC, Axios) but she did not name which one she used.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "14:14", "segment": "短平快新闻 — Zelensky on a US Donbas-for-NATO idea",
        "outlet": "not named in the episode",
        "headline": "Zelensky said the US floated trading the Donbas for Ukraine being allowed to join NATO; he called the idea dangerous.",
        "article_date": "around 2026-11-14",
        "author": "",
        "article_url": "",
        "url_status": "outlet not named",
        "notes": "Contemporaneous reports include BBC and Reuters/NBC, but the episode does not name the outlet.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "14:14", "segment": "短平快新闻 — Yemen / Bab el-Mandeb",
        "outlet": "not named in the episode",
        "headline": "Saudi-backed Yemeni government forces announced a withdrawal from the area around the Bab el-Mandeb Strait, leaving greater control to the Iran-backed Houthis.",
        "article_date": "around 2026-11-15/16",
        "author": "",
        "article_url": "",
        "url_status": "outlet not named",
        "notes": "Contemporaneous reports include Reuters, BBC, Al Jazeera; outlet not named on air.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "14:14", "segment": "短平快新闻 — Australia–Philippines defense agreement",
        "outlet": "not named in the episode",
        "headline": "Australia and the Philippines signed an agreement, during the ASEAN meetings in Manila, meant to make military cooperation easier, against the background of what Manila calls Chinese aggression in the South China Sea.",
        "article_date": "2026-11-15",
        "author": "",
        "article_url": "",
        "url_status": "outlet not named",
        "notes": "Official Australian and Philippine announcements exist; she did not name a news outlet.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "14:14", "segment": "短平快新闻 — ASEAN extends Myanmar restrictions",
        "outlet": "not named in the episode",
        "headline": "ASEAN leaders again expressed concern over bloodshed in Myanmar and extended limits on Myanmar's full participation; she noted the 2021 coup and a death toll of more than 100,000.",
        "article_date": "2026-11-15",
        "author": "",
        "article_url": "",
        "url_status": "outlet not named",
        "notes": "ASEAN issued a leaders' review/decision in Manila on 2026-11-15; AP and others reported it. Outlet not named on air.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "14:14", "segment": "短平快新闻 — Musk says hiring Huang would be an honor",
        "outlet": "not named in the episode (she described a social-media exchange)",
        "headline": "After a user on Wednesday night urged Musk to hire Jensen Huang, Musk replied that it would be an honor; no formal hiring was announced.",
        "article_date": "Wednesday night before the episode (2026-11-11 if 'wednesday' is literal; confirm before treating as exact)",
        "author": "Elon Musk (reply described, not quoted with a URL)",
        "article_url": "",
        "url_status": "source not found",
        "notes": "She described the posts but did not give a URL. Exact X post not independently located in this pass.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "14:14", "segment": "短平快新闻 — David Sacks questions the spy allegation",
        "outlet": "not named in the episode (she said he posted / 发文)",
        "headline": "David Sacks, formerly Trump White House AI and crypto lead, questioned the claim that Alice Huang is a Chinese spy, citing statements from the attorney general, CIA, DNI, and the House Intelligence Committee's Democratic leader, and asked who leaked the classified material and why.",
        "article_date": "not stated",
        "author": "David Sacks",
        "article_url": "",
        "url_status": "source not found",
        "notes": "She did not name the platform or give a URL. Do not invent one.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "14:14", "segment": "短平快新闻 — investors urge Nvidia board not to rush a replacement",
        "outlet": "not named in the episode",
        "headline": "Brad Gerstner of Altimeter Capital and Gavin Baker of Atreides Management urged Nvidia's board not to rush a CEO appointment and to leave room for Huang's return; she said the two firms held more than $20 billion of Nvidia stock as of June.",
        "article_date": "around 2026-11-13/14",
        "author": "Brad Gerstner and Gavin Baker (letter)",
        "article_url": "",
        "url_status": "outlet not named",
        "notes": "A matching CNBC report exists (https://www.cnbc.com/2026/11/14/nvidia-investors-jensen-huang-return-board-letter.html) but she did not name CNBC or another outlet, so the URL is not attributed as her source.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "19:30", "segment": "卢比奥国务卿谈政治现实与未来",
        "outlet": "U.S. Department of State (primary text of the speech); delivered at the Federalist Society 2026 National Lawyers Convention",
        "headline": "Secretary of State Marco Rubio at the Federalist Society’s 2026 National Lawyers Convention",
        "article_date": "2026-11-13",
        "author": "Marco Rubio",
        "article_url": "https://www.state.gov/releases/office-of-the-spokesman/2026/11/secretary-of-state-marco-rubio-at-the-federalist-societys-2026-national-lawyers-convention",
        "url_status": "confirmed",
        "notes": "She said「以下是卢比奥在联邦主义者协会的演讲」and read the speech. Venue: Mayflower Hotel, Washington. This is a speech, not a newspaper article, but it is one of the pieces she chose to report.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "27:33", "segment": "美国力量的道德正当性",
        "outlet": "American Greatness / 美国伟大",
        "headline": "Marco Rubio Reasserts the Moral Legitimacy of American Power",
        "article_date": "2026-11-15",
        "author": "Roger Kimball",
        "article_url": "https://amgreatness.com/2026/11/15/marco-rubio-reasserts-the-moral-legitimacy-of-american-power/",
        "url_status": "confirmed",
        "notes": "She said「本篇新聞選自美國偉大」. Opening line 'Well, Marco Rubio has done it again' and the Pompey / ICC / 22 U.S.C. § 7427 discussion match the Kimball essay.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "32:54", "segment": "法国以仇恨言论罪名刑事起诉作家",
        "outlet": "The Spectator / 旁观者",
        "headline": "Michel Houellebecq and the tyranny of Islamist sensitivity",
        "article_date": "2026-11-13",
        "author": "Brendan O’Neill",
        "article_url": "https://spectator.com/article/michel-houellebecq-and-the-tyranny-of-islamist-sensitivity/",
        "url_status": "confirmed",
        "notes": "Auto-captions heard「本篇新聞宣稱龐觀者」, i.e. 旁观者. Transcript matches the Spectator essay (Nanterre judge, 2022 Front Populaire interview with Michel Onfray, Union of Mosques of France, 'Bataclans in reverse'). Author confirmed from The Spectator writer page.",
    },
    {
        "episode_date": VDATE, "video_id": VID, "video_title": VTITLE, "video_url": VURL,
        "timestamp": "37:02", "segment": "美国靠什么与中国竞争：苏联的启示",
        "outlet": "(not an article — Sasha Gong's own closing commentary)",
        "headline": "After saying the recommended media articles were finished, she compared Soviet theft of the atomic bomb and Sputnik with China's tech acquisition, and argued that a command system can seize or copy advanced weapons without building a lastingly prosperous free country.",
        "article_date": "",
        "author": "Sasha Gong / 龚小夏",
        "article_url": "",
        "url_status": "n/a — host commentary",
        "notes": "Do not treat this as a cited news article.",
    },
]

# chapter-only rows for other episodes
skip = {"龚小夏导言", "導言", "导言", "每日读报"}
other_rows = []
for e in meta_sorted:
    if e["id"] == VID:
        continue
    for c in e.get("chapters") or []:
        title = (c.get("title") or "").strip()
        if title in skip or "导言" in title or "導言" in title:
            continue
        other_rows.append({
            "episode_date": e["_date"],
            "video_id": e["id"],
            "video_title": e["title"],
            "video_url": e.get("webpage_url") or f"https://youtu.be/{e['id']}",
            "timestamp": ts(c.get("start")),
            "segment": title,
            "outlet": "",
            "headline": title,
            "article_date": "",
            "author": "",
            "article_url": "",
            "url_status": "chapter title only — transcript/outlet not confirmed",
            "notes": "Taken from the official YouTube chapter/description on 自由美利坚. The Mandarin episode has no captions; Cantonese auto-captions for the 30-day window were blocked by YouTube 429 after earlier listing. Outlet and original URL not confirmed.",
        })

# CSV
fields = ["episode_date","video_id","video_title","video_url","timestamp","segment","outlet","headline","article_date","author","article_url","url_status","notes"]
csv_path = Path("/workspace/projects/sasha-gong/articles-cited.csv")
with csv_path.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in nov16 + other_rows:
        w.writerow(r)

# Markdown
def md_escape(s):
    return (s or "").replace("|", "\\|")

lines = []
A = lines.append
A("# Articles cited on Sasha Gong’s 每日读报")
A("")
A("Compiled 2026-11-18 (America/New_York) for Kong Gao.")
A("")
A("## Scope and method")
A("")
A("The video Kong linked, [ayWPPiGX1Qg](https://www.youtube.com/watch?v=ayWPPiGX1Qg), is **not** on the Elmer Yuen co-host channel 袁爸爸 袁弓夷政經評論 (the earlier `/workspace/projects/sasha-gong/` catalog). It is a 每日读报 episode on Sasha’s own Mandarin channel **自由美利坚** ([@AmericanLiberty-Sasha](https://www.youtube.com/@AmericanLiberty-Sasha), channel ID `UC48wBxI-qyh_hz3AfedTWPg`), published 2026-11-16, 41:44. A same-day Cantonese counterpart is on **粵讀天下** ([@粵讀天下DailyPress](https://www.youtube.com/@粵讀天下DailyPress), `UCZkNDxbkXf8vtdBaVQjWLGw`): [D6QjZfD0U48](https://www.youtube.com/watch?v=D6QjZfD0U48).")
A("")
A("How the Nov 16 list was built:")
A("")
A("- TubeAlfred `youtube_video_get` on ayWPPiGX1Qg: title, description, official chapters. TubeAlfred `youtube_video_transcript` on that video returned **no captions** (`no_captions`). yt-dlp agreed.")
A("- TubeAlfred `youtube_video_transcript` (language `yue`, auto) on the Cantonese sister episode D6QjZfD0U48: full auto-caption transcript, used to hear outlet names and to match English originals. Auto-captions garble some proper nouns; matches below were accepted only when the English text lined up with what she read.")
A("- Official chapter timestamps below are from the **Mandarin** video Kong linked. Sub-items inside 短平快新闻 do not have Mandarin chapter marks; those were identified from the sister episode and sit inside 14:14–19:30.")
A("- Original URLs were searched on the open web. If a URL could not be found with confidence, it is marked **source not found** or **outlet not named**. Headlines and URLs were not invented.")
A("")
A("## 2026-11-16 episode — full article list")
A("")
A(f"**Title:** {VTITLE}  ")
A(f"**Video:** {VURL}  ")
A("**Channel:** 自由美利坚  ")
A("**Published:** 2026-11-16")
A("")
A("| Time | Segment | Outlet | Headline | Date | URL |")
A("|---|---|---|---|---|---|")

def row_md(r):
    url = r["article_url"] or r["url_status"]
    if r["article_url"]:
        url = f"[link]({r['article_url']})"
    else:
        url = r["url_status"]
    hl = r["headline"]
    if len(hl) > 220:
        hl = hl[:217] + "..."
    return f"| {r['timestamp']} | {md_escape(r['segment'])} | {md_escape(r['outlet'])} | {md_escape(hl)} | {md_escape(r['article_date'])} | {url} |"

for r in nov16:
    A(row_md(r))

A("")
A("### Featured readings (she introduced these as the day’s media pieces)")
A("")
A("1. **The Economist** (经济学人), from 03:31 — SpaceX Starship upper-stage catch on 2026-11-14. She named the outlet. **URL: source not found.** Search found matching event coverage (AP, BBC, The Verge, etc.) but no confidently indexable Economist page. Direct economist.com fetches were blocked (HTTP 403).")
A("2. **The Hill**, [Stop the political warfare against Elon Musk — our very survival may depend on him](https://thehill.com/opinion/campaign/6218513-musk-space-civilization-survival/), Douglas MacKinnon, 2026-11-14, from 05:26. She said 本篇新闻选自国会山报.")
A("3. **UnHerd**, [Who whacked Jensen Huang?](https://unherd.com/2026/11/who-whacked-jensen-huang/), Tom Ough, 2026-11-14, from 08:10. In the intro she preferred this magazine commentary over the many NYT pieces on Huang.")
A("4. **Marco Rubio’s Federalist Society speech**, [State Department transcript](https://www.state.gov/releases/office-of-the-spokesman/2026/11/secretary-of-state-marco-rubio-at-the-federalist-societys-2026-national-lawyers-convention), 2026-11-13 at the National Lawyers Convention, Mayflower Hotel, from 19:30. She read the speech itself.")
A("5. **American Greatness**, [Marco Rubio Reasserts the Moral Legitimacy of American Power](https://amgreatness.com/2026/11/15/marco-rubio-reasserts-the-moral-legitimacy-of-american-power/), Roger Kimball, 2026-11-15, from 27:33. She said 本篇新闻选自美国伟大.")
A("6. **The Spectator**, [Michel Houellebecq and the tyranny of Islamist sensitivity](https://spectator.com/article/michel-houellebecq-and-the-tyranny-of-islamist-sensitivity/), Brendan O’Neill, 2026-11-13, from 32:54. She named 旁观者 (auto-captions heard 龐觀者).")
A("")
A("### Cited inside those readings, or in her intro, but not read as standalone pieces")
A("")
A("- **New York Times**, [Nvidia Chief Seen as Target of Chinese Spy Plot](https://www.nytimes.com/2026/10/29/us/politics/nvidia-china-jensen-huang-trump.html), Swan, Haberman, Swanson, Mozur, Mickle, and Barnes, 2026-10-29.")
A("- **Bloomberg** report that Huang was distraught and faces a congressional hearing — mentioned in the UnHerd piece; **Bloomberg URL not found** from that one-line cite.")
A("- **NPR / PBS News / Marist** poll on political violence, cited inside the Hill opinion piece, not chosen as its own segment.")
A("")
A("### 短平快新闻 (14:14–19:30) — outlets not named")
A("")
A("She ran a rapid block of news items without naming outlets. Items identified from the sister-episode transcript: the FAA nationwide ground stop; Zelensky on a US Donbas-for-NATO idea; Yemeni forces leaving the Bab el-Mandeb area to the Houthis; an Australia–Philippines defense agreement at ASEAN in Manila; ASEAN extending Myanmar restrictions; Musk saying it would be an honor to hire Huang; David Sacks questioning the Alice Huang spy allegation; Altimeter’s Brad Gerstner and Atreides’ Gavin Baker urging Nvidia’s board not to rush a replacement. Contemporaneous reports exist for several of these, but they are **not** attributed as her sources.")
A("")
A("### Host commentary, not a cited article")
A("")
A("From 37:02, after she said the recommended media articles were finished, she gave her own comparison of Soviet technology theft (the bomb, Sputnik) with China’s position, and argued that copying advanced weapons is not the same as building a lastingly prosperous free country.")
A("")
A("## 30-day sweep (2026-10-19 through 2026-11-17)")
A("")
A("Today is 2026-11-18 in America/New_York. The window is the last ~30 days. No 每日读报 episode for Nov 18 had been posted at the time of the channel listing.")
A("")
A("### Counts")
A("")
A("- **22 public 每日读报 episodes** on 自由美利坚 in the window (weekdays; no weekend shows in this stretch).")
A("- **1 members-only upload** with the same Nov 13 title, `0ltqb7GWnfI`, could not be opened (“Join this channel to get access”). The public Nov 13 episode is `de2MBeKJ3wk`.")
A("- From official chapters/descriptions: **149 named feature segments** plus **22 短平快新闻 blocks** (one per episode; a few episodes also have a closing/speech/book chapter). Intros are omitted from the count.")
A("- **Outlet and original-URL confirmation for this 30-day list is complete only for the Nov 16 episode above.** The other Mandarin episodes also have no captions. Cantonese auto-captions exist on 粵讀天下, but a batch download hit YouTube “too many requests” / bot checks, so those transcripts were not collected in this pass. TubeAlfred credits were already low after the Nov 16 work (4 remaining after the Cantonese transcript call).")
A("- Four short **李南央龚小夏周三时评** clips also appear near the top of the channel (`ZolvtYmq-Q4`, `_Ya655Mj8UM`, `mmhlu2Xxa2s`, `QOUioANDw2o`). They are commentary excerpts, not 每日读报, and were not treated as newspaper-reading episodes.")
A("")
A("### Recurring outlets she favors")
A("")
A("Honest count of outlets she **named** is only possible where a transcript was read. For the Nov 16 episode that is:")
A("")
A("| Outlet | Times named as a piece she chose or clearly cited | Role on Nov 16 |")
A("|---|---|---|")
A("| The Economist | 1 | featured reading (URL not found) |")
A("| The Hill | 1 | featured reading |")
A("| UnHerd | 1 | featured reading |")
A("| U.S. State Department / Federalist Society speech | 1 | featured reading |")
A("| American Greatness | 1 | featured reading |")
A("| The Spectator | 1 | featured reading |")
A("| The New York Times | 1 | cited in the intro and inside the UnHerd piece |")
A("| Bloomberg | 1 | cited inside the UnHerd piece (URL not found) |")
A("")
A("That is **one episode**, not a 30-day frequency table. Chapter titles across the month show a steady diet of US politics (midterms, Congress, Iran, Nvidia/Huang), France, China, and short-news blocks, which is consistent with English-language broadsheet and magazine opinion, but **naming favorite outlets from titles alone would be invention**. A later caption pass on the 粵讀天下 copies would make a real 30-day outlet tally possible.")
A("")
A("### Episodes in the window, newest first")
A("")

for e in meta_sorted:
    A(f"#### {e['_date']} — [{e['id']}]({e.get('webpage_url') or 'https://youtu.be/'+e['id']})")
    A("")
    A(e["title"])
    A("")
    if e["id"] == VID:
        A("Full article list is in the Nov 16 section above.")
        A("")
        continue
    A("| Time | Chapter (her title for the piece or segment) |")
    A("|---|---|")
    for c in e.get("chapters") or []:
        title = (c.get("title") or "").strip()
        A(f"| {ts(c.get('start'))} | {md_escape(title)} |")
    A("")
    A("Outlet and original URL: not confirmed (no usable transcript in this pass).")
    A("")

A("## What could not be accessed")
A("")
A("- Mandarin video ayWPPiGX1Qg: no official or auto captions (TubeAlfred and yt-dlp). A local Whisper large-v3-turbo transcript was started as a backup; quality was too unstable on mixed Chinese/English readings to use for outlet names. The Cantonese sister transcript was used instead.")
A("- Economist URL for the Starship catch story: not found with confidence.")
A("- Bloomberg URL cited inside the UnHerd Huang piece: not found.")
A("- Exact X/social posts for Musk’s “honor to hire Huang” reply and David Sacks’s post: not found in this pass.")
A("- 短平快 items: outlets not named on air.")
A("- Members-only video `0ltqb7GWnfI` (Nov 13 title): inaccessible.")
A("- Cantonese auto-captions for the rest of the 30-day window: YouTube 429 / bot check after the channel was listed. Not a TubeAlfred outage; the Nov 16 Cantonese transcript did come through TubeAlfred.")
A("- TubeAlfred billing after these calls: credits were already low (4 remaining after the D6QjZfD0U48 transcript). Remaining credits were not spent on a partial 30-day caption sweep.")
A("")
A("## File paths")
A("")
A("- `/workspace/projects/sasha-gong/articles-cited.md` (this file)")
A("- `/workspace/projects/sasha-gong/articles-cited.csv`")
A("- Working notes and transcripts: `/workspace/projects/sasha-gong/articles/` (chapter inventory, episode metadata, Cantonese transcript of D6QjZfD0U48)")
A("")

md_path = Path("/workspace/projects/sasha-gong/articles-cited.md")
md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("WROTE", md_path, "lines", len(lines))
print("WROTE", csv_path)
# counts
print("csv rows", 1+len(nov16)+len(other_rows)-1)
print("nov16", len(nov16), "other", len(other_rows))
