#!/usr/bin/env python3
"""Build episode-by-date distillation of Sasha Gong's featured articles.

Sources: patreon-episodes.csv, patreon-articles.csv, raw post JSON,
raw/episode-embeds.json (viewable embeds), articles-cited.csv (Nov 16
YouTube list), and local YouTube metadata under ../articles/.

Matching is conservative: no guessed outlets or URLs. A segment topic is
left unmatched unless the article title or English headline clearly
overlaps it.
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

import zhconv

ROOT = Path("/workspace/projects/sasha-gong")
PAT = ROOT / "patreon"
ART = ROOT / "articles"
OUT_CSV = PAT / "distillation-by-episode.csv"
OUT_JSON = PAT / "distillation-by-episode.json"
OUT_STATS = PAT / "distillation-stats.json"

sys.path.insert(0, str(PAT))
from parse_patreon import extract_text_and_links  # noqa: E402

YT_RE = re.compile(
    r"(?:https?://)?(?:www\.)?(?:youtube\.com/(?:watch\?v=|shorts/|live/|embed/)|youtu\.be/)([\w-]{11})",
    re.I,
)
DATE_ISO_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
DATE_YMD_NUM_RE = re.compile(r"(\d{4})年(\d{1,2})月(\d{1,2})日")
CN_MONTH_RE = r"([一二三四五六七八九十兩两]{1,3})"
CN_DAY_RE = r"([一二三四五六七八九十]{1,3})"
DATE_YMD_CN_RE = re.compile(rf"(\d{{4}})年{CN_MONTH_RE}月{CN_DAY_RE}日?")
DATE_MD_CN_RE = re.compile(rf"{CN_MONTH_RE}月{CN_DAY_RE}(?:日|節目|节目)")
DATE_MD_NUM_RE = re.compile(r"(?:^|[：:，,\s])(\d{1,2})月(\d{1,2})(?:日|節目|节目)")

CN_DIGITS = {
    "零": 0, "〇": 0, "○": 0, "一": 1, "二": 2, "兩": 2, "两": 2,
    "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9,
}

STOP = {
    "的", "了", "與", "与", "和", "在", "是", "為", "为", "被", "及", "跟",
    "對", "对", "就", "也", "而", "並", "并", "或", "把", "從", "从", "到",
    "及其", "以及", "一個", "一个", "这个", "這個", "如何", "什么", "什麼",
    "是否", "因为", "因為", "所以", "以及",
}

GENERIC_TOPICS = {
    "短平快新聞", "短平快新闻", "导言", "導言", "龚小夏导言", "龔小夏導言",
    "sasha导言", "开场", "開場",
}

INTRO_RE = re.compile(
    r"^(龚小夏|龔小夏)?(导言|導言)$|^(开场|開場)$",
    re.I,
)
COMMENTARY_RE = re.compile(
    r"(龚小夏|龔小夏).{0,8}(看法|评论|評論|點評|点评|感言)|"
    r"美国靠什么与中国竞争|美國靠什麼與中國競爭"
)

PUNCT_RE = re.compile(
    r"[\s\u3000·・•．，。、，,;；:：！!？?\"“”‘’'（）()\[\]【】《》〈〉—–\-_/\\|…]+"
)


def simp(s: str) -> str:
    return zhconv.convert(s or "", "zh-cn")


def cn_to_int(s: str) -> int | None:
    s = (s or "").strip()
    if not s:
        return None
    if s.isdigit():
        return int(s)
    if s == "十":
        return 10
    if s.startswith("十"):
        rest = cn_to_int(s[1:])
        return 10 + (rest or 0)
    if "十" in s:
        a, b = s.split("十", 1)
        tens = cn_to_int(a) or 1
        ones = cn_to_int(b) or 0
        return tens * 10 + ones
    if len(s) == 1 and s in CN_DIGITS:
        return CN_DIGITS[s]
    return None


def parse_ymd(y, m, d) -> str | None:
    try:
        yy, mm, dd = int(y), int(m) if str(m).isdigit() else cn_to_int(str(m)), int(d) if str(d).isdigit() else cn_to_int(str(d))
        if not (yy and mm and dd):
            return None
        return date(yy, mm, dd).isoformat()
    except (TypeError, ValueError):
        return None


def parse_dates_in_text(text: str, default_year: int | None = None) -> list[str]:
    """Return unique ISO dates found in a title, in order of appearance."""
    out: list[str] = []
    seen: set[str] = set()

    def add(iso: str | None):
        if iso and iso not in seen:
            seen.add(iso)
            out.append(iso)

    t = text or ""
    for m in DATE_YMD_NUM_RE.finditer(t):
        add(parse_ymd(*m.groups()))
    for m in DATE_YMD_CN_RE.finditer(t):
        add(parse_ymd(*m.groups()))
    for m in DATE_ISO_RE.finditer(t):
        add(parse_ymd(*m.groups()))
    if default_year:
        for m in DATE_MD_CN_RE.finditer(t):
            add(parse_ymd(default_year, m.group(1), m.group(2)))
        for m in DATE_MD_NUM_RE.finditer(t):
            add(parse_ymd(default_year, m.group(1), m.group(2)))
    return out


def show_kind(title: str) -> str:
    t = title or ""
    if re.search(r"李南央", t):
        return "linanyang"
    if re.search(r"袁弓夷|談天說地|谈天说地|海納百川|海纳百川", t):
        return "cohost"
    if re.search(r"粵讀天下|粤读天下|粵語節目|粤语节目", t):
        return "cantonese"
    if re.search(r"國語|国语|普通話|普通话|每日讀報|每日读报", t):
        return "mandarin"
    if re.match(r"^\d{4}-\d{2}-\d{2}\s+", t):
        return "rundown"
    if re.search(r"讀報分享|读报分享", t):
        return "rundown"
    if re.search(r"節目|节目", t):
        return "program_generic"
    return "other"


def norm_text(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "")
    s = simp(s).lower()
    s = PUNCT_RE.sub("", s)
    return s


def tokens(s: str) -> list[str]:
    n = norm_text(s)
    if not n:
        return []
    parts = re.split(
        r"(?:的|了|與|与|和|在|是|為|为|被|及|跟|對|对|就|也|而|並|并|或|把|從|从|到)+",
        n,
    )
    out = []
    for p in parts:
        if not p or p in STOP:
            continue
        if len(p) >= 2:
            out.append(p)
    return out


def is_generic_topic(topic: str) -> bool:
    n = simp(topic or "").strip()
    return n in GENERIC_TOPICS or bool(INTRO_RE.match(n))


def is_commentary(topic: str) -> bool:
    return bool(COMMENTARY_RE.search(topic or ""))


def match_strength(topic: str, title: str, headline: str = "") -> str | None:
    """Return 'A' (near-substring), 'B' (all tokens), or None. Never guess."""
    if is_generic_topic(topic) or is_commentary(topic):
        return None
    nt = norm_text(topic)
    hay_title = norm_text(title)
    hay_head = norm_text(headline)
    hay = hay_title + hay_head
    if not nt or not hay:
        return None
    # Strength A: one is a substring of the other, reasonably long
    if len(nt) >= 5 and (nt in hay_title or nt in hay_head):
        return "A"
    if hay_title and len(hay_title) >= 6 and hay_title in nt:
        return "A"
    if hay_head and len(hay_head) >= 8 and hay_head in nt:
        return "A"
    # Same check after dropping light function particles (在/着/了/的/地/得)
    # so "福利国家正压垮英国" still matches "福利国家正在压垮英国".
    def stem(s: str) -> str:
        return re.sub(r"[在着了過过得地的]", "", s)
    st, sty, sth = stem(nt), stem(hay_title), stem(hay_head)
    if len(st) >= 5 and (st in sty or (sth and st in sth)):
        return "A"
    if sty and len(sty) >= 6 and sty in st:
        return "A"
    toks = tokens(topic)
    if not toks:
        return None
    hits = [t for t in toks if t in hay]
    if len(toks) == 1:
        if len(toks[0]) >= 5 and toks[0] in hay:
            return "B"
        return None
    # all significant tokens must appear
    if len(hits) == len(toks) and len(hits) >= 2:
        return "B"
    return None


def allowed_window(strength: str, delta_days: int) -> bool:
    if delta_days == 0:
        return True
    ad = abs(delta_days)
    if strength == "A":
        return ad <= 14
    if strength == "B":
        return ad <= 3
    return False


def yt_url(vid: str) -> str:
    return f"https://www.youtube.com/watch?v={vid}"


def extract_yt_ids(*blobs: str) -> list[str]:
    ids: list[str] = []
    seen: set[str] = set()
    for b in blobs:
        if not b:
            continue
        for vid in YT_RE.findall(b):
            if vid not in seen:
                seen.add(vid)
                ids.append(vid)
    return ids


def load_csv(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_youtube_catalogs() -> dict[str, dict]:
    """video_id -> {id, title, url, show_dates, upload_date, channel, chapters, lang}"""
    videos: dict[str, dict] = {}

    def upsert(vid, **kw):
        if not vid:
            return
        rec = videos.setdefault(vid, {"id": vid, "url": yt_url(vid), "show_dates": [], "chapters": []})
        for k, v in kw.items():
            if k == "show_dates":
                for d in v or []:
                    if d and d not in rec["show_dates"]:
                        rec["show_dates"].append(d)
            elif k == "chapters":
                if v and not rec.get("chapters"):
                    rec["chapters"] = v
            elif v and not rec.get(k):
                rec[k] = v

    # Mandarin recent list
    p = ART / "all80.tsv"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) >= 2:
                vid, title = parts[0].strip(), parts[1].strip()
                url = parts[3].strip() if len(parts) >= 4 and parts[3].startswith("http") else yt_url(vid)
                upsert(vid, title=title, url=url, lang="mandarin",
                       show_dates=parse_dates_in_text(title),
                       kind="daily_mandarin" if re.search(r"每日读报|每日讀報", title) else (
                           "linanyang" if "李南央" in title else "other"))

    # Cantonese list (sometimes literal \t)
    p = ART / "cantonese_channel_flat.tsv"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            raw = line.strip()
            parts = raw.split("\t") if "\t" in raw else raw.split("\\t")
            if len(parts) >= 2:
                vid, title = parts[0].strip(), parts[1].strip()
                upsert(vid, title=title, url=yt_url(vid), lang="cantonese",
                       show_dates=parse_dates_in_text(title),
                       kind="daily_cantonese" if re.search(r"粵讀天下|粤读天下", title) else "other")

    for fname, lang, kind in (
        ("dailypress_window.tsv", "mandarin", "daily_mandarin"),
        ("cantonese_window.tsv", "cantonese", "daily_cantonese"),
    ):
        p = ART / fname
        if not p.exists():
            continue
        for line in p.read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) >= 4:
                upload, vid, _dur, title = parts[0], parts[1], parts[2], parts[3]
                upsert(vid, title=title, url=yt_url(vid), lang=lang, kind=kind,
                       upload_date=upload, show_dates=parse_dates_in_text(title) or [upload])

    meta_path = ART / "episodes_meta.json"
    if meta_path.exists():
        for rec in json.loads(meta_path.read_text(encoding="utf-8")):
            vid = rec.get("id")
            ch = []
            if rec.get("chapters"):
                for c in rec["chapters"]:
                    title = (c.get("title") or "").strip()
                    if title:
                        ch.append(title)
            elif rec.get("desc_chapters"):
                for c in rec["desc_chapters"]:
                    if isinstance(c, (list, tuple)) and len(c) >= 2:
                        ch.append(str(c[1]).strip())
            upsert(
                vid,
                title=rec.get("title"),
                url=rec.get("webpage_url") or yt_url(vid),
                lang="mandarin",
                kind="daily_mandarin" if rec.get("title") and "每日读报" in rec["title"] else None,
                upload_date=(
                    f"{rec['upload_date'][:4]}-{rec['upload_date'][4:6]}-{rec['upload_date'][6:]}"
                    if rec.get("upload_date") and len(rec["upload_date"]) == 8 else rec.get("upload_date")
                ),
                show_dates=parse_dates_in_text(rec.get("title") or ""),
                chapters=ch,
                channel=rec.get("channel"),
            )

    # Elmer / co-host catalog — do not use for 每日读报 matching
    cat = ROOT / "catalog.json"
    if cat.exists():
        for rec in json.loads(cat.read_text(encoding="utf-8")):
            title = rec.get("title") or ""
            if re.search(r"每日读报|每日讀報|粵讀天下|粤读天下", title):
                continue
            d = rec.get("date") or ""
            upload = f"{d[:4]}-{d[4:6]}-{d[6:]}" if len(d) == 8 else ""
            upsert(
                rec.get("id"),
                title=title,
                url=yt_url(rec.get("id")),
                lang="cohost",
                kind="cohost",
                upload_date=upload,
                show_dates=[upload] if upload else [],
            )
    return videos


def chapters_from_description(desc: str) -> list[str]:
    if not desc:
        return []
    out = []
    for line in desc.splitlines():
        m = re.match(r"^\s*(\d{1,2}:\d{2}(?::\d{2})?)\s+(.+?)\s*$", line)
        if m:
            title = m.group(2).strip()
            if title and not re.match(r"^#", title):
                out.append(title)
    return out


def clean_topic_list(topics: list[str]) -> list[str]:
    seen = set()
    out = []
    for t in topics:
        t = (t or "").strip(" 、,，;；")
        if not t:
            continue
        key = norm_text(t)
        if not key or key in seen:
            continue
        if INTRO_RE.match(simp(t).strip()):
            continue
        seen.add(key)
        out.append(t)
    return out


def topics_from_rundown_title(title: str) -> list[str]:
    m = re.match(r"^\d{4}-\d{2}-\d{2}\s+(.+)$", title or "")
    if not m:
        return []
    rest = m.group(1).strip()
    parts = re.split(r"[；;]", rest)
    return clean_topic_list(parts)



OUTLET_NORM = {
    "The Economist / 经济学人": "Economist",
    "The Hill / 国会山报": "The Hill",
    "The New York Times / 纽约时报": "NYT",
    "Bloomberg / 彭博社": "Bloomberg",
    "American Greatness / 美国伟大": "American Greatness",
    "The Spectator / 旁观者": "Spectator",
    "UnHerd": "UnHerd",
}

def normalize_outlet(outlet: str) -> str:
    o = (outlet or "").strip()
    if o in OUTLET_NORM:
        return OUTLET_NORM[o]
    if o.lower().startswith("u.s. department of state"):
        return "State Department"
    if o.startswith("(not an article"):
        return ""
    if "not named" in o.lower():
        return ""
    return o


def load_nov16_items() -> list[dict]:
    rows = load_csv(ROOT / "articles-cited.csv")
    items = []
    for r in rows:
        if r.get("episode_date") != "2026-11-16":
            continue
        segment = (r.get("segment") or "").strip()
        notes = r.get("notes") or ""
        headline = r.get("headline") or ""
        raw_outlet = (r.get("outlet") or "").strip()
        outlet = normalize_outlet(raw_outlet)
        url = (r.get("article_url") or "").strip()
        status = (r.get("url_status") or "").strip()
        blob = " ".join([headline, notes, raw_outlet, status, url])

        if "host commentary" in blob.lower() or "not an article" in blob.lower():
            items.append({
                "item_kind": "commentary",
                "topic": segment,
                "outlet": "",
                "article_title": segment,
                "english_headline": "",
                "article_url": "",
                "patreon_article_url": "",
                "article_id": "",
                "article_date": "",
                "authors": "",
                "match_method": "youtube_nov16_commentary",
                "url_status": "n/a",
                "note": "Host commentary, not a cited article.",
            })
            continue

        cited_inside = "cited inside" in segment.lower() or "cited inside" in notes.lower()
        short_news = segment.startswith("短平快")
        if short_news:
            items.append({
                "item_kind": "unmatched_topic",
                "topic": segment,
                "outlet": "",
                "article_title": segment,
                "english_headline": "",
                "article_url": "",
                "patreon_article_url": "",
                "article_id": "",
                "article_date": r.get("article_date") or "",
                "authors": r.get("author") or "",
                "match_method": "youtube_nov16_short_news",
                "url_status": status or "outlet not named",
                "note": "Short-news item; outlet was not named in the episode.",
            })
            continue

        if cited_inside:
            kind = "cited_inside"
            method = "youtube_nov16_cited_inside"
            title = headline if headline and not headline.startswith("source not found") else segment
            en = headline if headline and not headline.startswith("source not found") else ""
            note = "Cited inside a featured reading, not a standalone segment. URL not found." if not url else "Cited inside a featured reading, not a standalone segment."
        else:
            kind = "article"
            method = "youtube_nov16_featured"
            if headline and not headline.startswith("source not found"):
                title = headline
                en = headline
            else:
                title = segment
                en = ""
            note = "She named the outlet; the original URL was not found." if not url and "source not found" in (status + " " + headline) else ""

        items.append({
            "item_kind": kind,
            "topic": re.sub(r"\s*\(cited inside.*$", "", segment).strip(),
            "outlet": outlet,
            "article_title": title,
            "english_headline": en,
            "article_url": url,
            "patreon_article_url": "",
            "article_id": "",
            "article_date": r.get("article_date") or "",
            "authors": r.get("author") or "",
            "match_method": method,
            "url_status": status,
            "note": note,
        })
    return items


def main():
    episodes = load_csv(PAT / "patreon-episodes.csv")
    articles_all = load_csv(PAT / "patreon-articles.csv")
    articles = [a for a in articles_all if a.get("is_primary") == "y"]
    cited_nov16 = load_nov16_items()
    ytcat = load_youtube_catalogs()

    embeds = {}
    emb_path = PAT / "raw" / "episode-embeds.json"
    if emb_path.exists():
        embeds = json.loads(emb_path.read_text(encoding="utf-8"))

    # YouTube IDs from raw post bodies / teasers
    post_yt: dict[str, list[str]] = {}
    raw_by_id: dict[str, dict] = {}
    ep_ids = {e["id"] for e in episodes}
    for pf in sorted((PAT / "raw").glob("page_*.json")):
        d = json.loads(pf.read_text(encoding="utf-8"))
        for p in d.get("data") or []:
            pid = str(p.get("id"))
            if pid not in ep_ids:
                continue
            a = p.get("attributes") or {}
            raw_by_id[pid] = a
            blobs = []
            for raw in (a.get("teaser_text_json_string"), a.get("content_json_string") if a.get("current_user_can_view") else None):
                if not raw:
                    continue
                text, links = extract_text_and_links(raw)
                blobs.append(text)
                blobs.extend(href for _t, href in links)
                if isinstance(raw, str):
                    blobs.append(raw)
            ids = extract_yt_ids(*blobs)
            if ids:
                post_yt[pid] = ids

    # Add ids from embeds
    for pid, rec in embeds.items():
        emb = rec.get("embed") if isinstance(rec, dict) else None
        if not emb:
            continue
        url = emb.get("url") or ""
        ids = extract_yt_ids(url)
        if ids:
            have = post_yt.get(pid, [])
            for i in ids:
                if i not in have:
                    have.append(i)
            post_yt[pid] = have
            # store embed subject / chapters into ytcat
            subj = (emb.get("subject") or "").strip()
            if subj and ids:
                ytcat.setdefault(ids[0], {"id": ids[0], "url": yt_url(ids[0]), "show_dates": [], "chapters": []})
                if not ytcat[ids[0]].get("title"):
                    ytcat[ids[0]]["title"] = subj
                ytcat[ids[0]]["show_dates"] = list(dict.fromkeys((ytcat[ids[0]].get("show_dates") or []) + parse_dates_in_text(subj)))
                ch = chapters_from_description(emb.get("description") or "")
                if ch and not ytcat[ids[0]].get("chapters"):
                    ytcat[ids[0]]["chapters"] = ch

    # Build episode records
    ep_recs = []
    for e in episodes:
        pub = e["date"]
        year = int(pub[:4]) if pub else None
        show_dates = parse_dates_in_text(e["title"], default_year=year)
        # If title has no show date, do not invent one from publish date for YT matching.
        kind = show_kind(e["title"])
        topics = clean_topic_list([t for t in (e.get("topics") or "").split("；") if t.strip()])
        topic_source = "patreon_body" if topics else ""
        # rundown titles
        if not topics:
            rt = topics_from_rundown_title(e["title"])
            if rt:
                topics = rt
                topic_source = "patreon_title"

        yt_ids = list(post_yt.get(e["id"], []))
        # chapters / titles from known ids
        video_title = ""
        youtube_url = ""
        yt_c_title = ""
        yt_c_url = ""
        chapters = []

        # Prefer official video titles from catalog / embed
        def info(vid):
            return ytcat.get(vid) or {}

        # Date-based YT attach (only with explicit show dates, kind-aware)
        if show_dates:
            target = set(show_dates)
            for vid, rec in ytcat.items():
                rec_dates = set(rec.get("show_dates") or [])
                if not rec_dates & target:
                    continue
                rk = rec.get("kind") or ""
                if kind == "cantonese" and rk not in {"daily_cantonese"}:
                    continue
                if kind == "mandarin" and rk not in {"daily_mandarin"}:
                    continue
                if kind == "cohost" and rk not in {"cohost"}:
                    continue
                if kind == "linanyang" and rk not in {"linanyang"}:
                    continue
                if kind in {"program_generic", "other", "rundown"}:
                    # combined daily-program posts may embed either daily show
                    if rk not in {"daily_mandarin", "daily_cantonese"}:
                        continue
                if vid not in yt_ids:
                    yt_ids.append(vid)

        # Dedup yt ids
        yt_ids = list(dict.fromkeys(yt_ids))

        mandarin = [v for v in yt_ids if (ytcat.get(v) or {}).get("lang") == "mandarin" or (ytcat.get(v) or {}).get("kind") == "daily_mandarin"]
        cantonese = [v for v in yt_ids if (ytcat.get(v) or {}).get("lang") == "cantonese" or (ytcat.get(v) or {}).get("kind") == "daily_cantonese"]
        others = [v for v in yt_ids if v not in mandarin and v not in cantonese]

        # Primary video: Mandarin 每日读报 if present, else embed/first, else cantonese
        primary = None
        if mandarin:
            primary = mandarin[0]
        elif others:
            primary = others[0]
        elif cantonese:
            primary = cantonese[0]
        if primary:
            video_title = (info(primary).get("title") or "").strip()
            youtube_url = info(primary).get("url") or yt_url(primary)
            chapters = list(info(primary).get("chapters") or [])
        # Cantonese companion
        if cantonese:
            cvid = cantonese[0]
            if cvid != primary:
                yt_c_title = (info(cvid).get("title") or "").strip()
                yt_c_url = info(cvid).get("url") or yt_url(cvid)
            if not chapters:
                chapters = list(info(cvid).get("chapters") or [])
        if not video_title and yt_c_title:
            video_title, youtube_url = yt_c_title, yt_c_url
            yt_c_title, yt_c_url = "", ""

        # If still no title but we have embed subject (maybe id missed)
        emb = (embeds.get(e["id"]) or {}).get("embed") if embeds.get(e["id"]) else None
        if emb and not video_title:
            video_title = (emb.get("subject") or "").strip()
            if emb.get("url"):
                youtube_url = emb["url"] if emb["url"].startswith("http") else yt_url(extract_yt_ids(emb.get("url") or "")[0]) if extract_yt_ids(emb.get("url") or "") else ""
            if not chapters:
                chapters = chapters_from_description(emb.get("description") or "")

        if not topics and chapters:
            topics = clean_topic_list(chapters)
            topic_source = "youtube_chapters"

        ep_recs.append({
            "date": pub,
            "show_date": show_dates[0] if show_dates else "",
            "episode_id": e["id"],
            "patreon_title": e["title"],
            "patreon_url": e["patreon_url"],
            "viewable": e["viewable"],
            "kind": kind,
            "video_title": video_title,
            "youtube_url": youtube_url,
            "youtube_title_cantonese": yt_c_title,
            "youtube_url_cantonese": yt_c_url,
            "topics": topics,
            "topic_source": topic_source,
            "published_at_et": e.get("published_at_et") or "",
        })

    # YouTube-only daily-press dates with no Patreon episode post
    patreon_show_dates = set()
    patreon_pub_dates = set()
    for rec in ep_recs:
        patreon_pub_dates.add(rec["date"])
        if rec["show_date"]:
            patreon_show_dates.add(rec["show_date"])
        # also treat parsed dates from attached video titles as covered
        if rec.get("video_title"):
            for d in parse_dates_in_text(rec["video_title"]):
                patreon_show_dates.add(d)

    yt_only = []
    covered_dates = patreon_show_dates | patreon_pub_dates
    # Group daily videos by show date
    by_show = defaultdict(lambda: {"mandarin": [], "cantonese": []})
    for vid, rec in ytcat.items():
        kind = rec.get("kind")
        if kind not in {"daily_mandarin", "daily_cantonese"}:
            continue
        dates = rec.get("show_dates") or []
        if not dates:
            continue
        lang = "mandarin" if kind == "daily_mandarin" else "cantonese"
        for d in dates:
            by_show[d][lang].append(rec)
    for d, bags in sorted(by_show.items(), reverse=True):
        if d in covered_dates:
            continue
        man = bags["mandarin"][0] if bags["mandarin"] else None
        can = bags["cantonese"][0] if bags["cantonese"] else None
        primary = man or can
        if not primary:
            continue
        chapters = primary.get("chapters") or (can.get("chapters") if can else []) or []
        topics = clean_topic_list(chapters)
        # Nov 16 uses curated list; still record the episode shell
        yt_only.append({
            "date": d,
            "show_date": d,
            "episode_id": "",
            "patreon_title": "",
            "patreon_url": "",
            "viewable": "",
            "kind": "youtube_only",
            "video_title": (man or primary).get("title") or "",
            "youtube_url": (man or primary).get("url") or yt_url(primary["id"]),
            "youtube_title_cantonese": (can.get("title") if can and man else ""),
            "youtube_url_cantonese": (can.get("url") if can and man else ""),
            "topics": topics if d != "2026-11-16" else [],
            "topic_source": "youtube_chapters" if topics and d != "2026-11-16" else ("youtube_nov16" if d == "2026-11-16" else ""),
            "published_at_et": "",
            "youtube_only": True,
        })

    all_eps = ep_recs + yt_only
    # newest first: date desc, then patreon published, youtube-only after same-date patreon? or by title
    all_eps.sort(key=lambda r: (r["date"], r.get("published_at_et") or "", r.get("episode_id") or ""), reverse=True)

    # --- Article matching ---
    # Precompute article norms
    art_index = []
    for a in articles:
        art_index.append({
            "id": a["id"],
            "date": a["date"],
            "title": a["title"],
            "outlet": a.get("outlet") or "",
            "authors": a.get("authors") or "",
            "english_headline": a.get("english_headline") or "",
            "original_url": a.get("original_url") or "",
            "patreon_url": a.get("patreon_url") or "",
            "url_status": a.get("url_status") or "",
            "category": a.get("category") or "",
        })

    used_articles: set[str] = set()
    # items keyed by episode identity (episode_id or youtube:date)
    items_by_ep: dict[str, list[dict]] = defaultdict(list)

    def ep_key(rec):
        return rec["episode_id"] or f"yt:{rec['date']}:{rec.get('video_title')[:20]}"

    def article_item(a, kind, method, topic=""):
        url = a.get("original_url") or ""
        return {
            "item_kind": kind,
            "topic": topic,
            "outlet": a.get("outlet") or "",
            "article_title": a.get("title") or "",
            "english_headline": a.get("english_headline") or "",
            "article_url": url or a.get("patreon_url") or "",
            "patreon_article_url": a.get("patreon_url") or "",
            "article_id": a.get("id") or "",
            "article_date": a.get("date") or "",
            "authors": a.get("authors") or "",
            "match_method": method,
            "url_status": a.get("url_status") or ("patreon" if not url else "original"),
            "note": "",
        }

    def topic_item(topic, kind="unmatched_topic", method="unmatched"):
        k = "commentary" if is_commentary(topic) else kind
        m = "commentary" if k == "commentary" else method
        return {
            "item_kind": k,
            "topic": topic,
            "outlet": "",
            "article_title": topic,
            "english_headline": "",
            "article_url": "",
            "patreon_article_url": "",
            "article_id": "",
            "article_date": "",
            "authors": "",
            "match_method": m,
            "url_status": "",
            "note": "Host commentary, not a cited article." if k == "commentary" else "No matching Patreon translation post.",
        }

    # Nov 16 curated items first
    for rec in all_eps:
        if rec["date"] == "2026-11-16" and rec.get("kind") == "youtube_only":
            items_by_ep[ep_key(rec)] = list(cited_nov16)
            rec["topics"] = []  # already represented in curated items
            rec["topic_source"] = "youtube_nov16"

    # Pass 1: same-day / windowed topic matches, exclusive
    # Gather candidate pairs
    # We'll assign per episode: first same-day, then nearest.
    def day(iso):
        try:
            return date.fromisoformat(iso)
        except Exception:
            return None

    # For each episode with topics, find best unused article per topic
    for rec in all_eps:
        if rec["date"] == "2026-11-16" and rec.get("kind") == "youtube_only":
            continue
        key = ep_key(rec)
        remaining = []
        ep_day = day(rec["date"])
        for topic in rec["topics"]:
            if is_generic_topic(topic) or is_commentary(topic):
                remaining.append(topic)
                continue
            best = None  # (delta, strength_rank, article)
            for a in art_index:
                if a["id"] in used_articles:
                    continue
                strength = match_strength(topic, a["title"], a["english_headline"])
                if not strength:
                    continue
                aday = day(a["date"])
                if not ep_day or not aday:
                    continue
                delta = (aday - ep_day).days
                if not allowed_window(strength, delta):
                    continue
                rank = 0 if strength == "A" else 1
                cand = (abs(delta), rank, a, strength, delta)
                if best is None or cand[:2] < best[:2]:
                    best = cand
            if best:
                _abs, _r, a, strength, delta = best
                used_articles.add(a["id"])
                method = f"topic_match_{strength}" + ("_sameday" if delta == 0 else f"_d{delta:+d}")
                items_by_ep[key].append(article_item(a, "article", method, topic=topic))
            else:
                remaining.append(topic)
        rec["_remaining_topics"] = remaining

    # Pass 2: leftover same-day primary articles not yet used, attached to
    # episodes published that date (not youtube-only unless no patreon episode).
    arts_by_date: dict[str, list] = defaultdict(list)
    for a in art_index:
        if a["id"] not in used_articles:
            arts_by_date[a["date"]].append(a)

    eps_by_date: dict[str, list] = defaultdict(list)
    for rec in all_eps:
        eps_by_date[rec["date"]].append(rec)

    for d, leftover in arts_by_date.items():
        recs = eps_by_date.get(d) or []
        if not recs:
            continue
        # Prefer a single date-level attachment: the first program_generic or
        # the only episode; if several, attach to the first in sort order only
        # so the Page can union by date without inventing extra features.
        target = recs[0]
        for r in recs:
            if r["kind"] in {"program_generic", "mandarin", "youtube_only"}:
                target = r
                break
        for a in leftover:
            used_articles.add(a["id"])
            items_by_ep[ep_key(target)].append(
                article_item(a, "article", "patreon_same_day", topic="")
            )

    # Pass 3: remaining topics (generic, commentary, unmatched)
    for rec in all_eps:
        if rec["date"] == "2026-11-16" and rec.get("kind") == "youtube_only":
            continue
        key = ep_key(rec)
        for topic in rec.get("_remaining_topics") or []:
            if is_commentary(topic):
                items_by_ep[key].append(topic_item(topic, "commentary", "commentary"))
            elif is_generic_topic(topic):
                items_by_ep[key].append(topic_item(topic, "unmatched_topic", "unmatched_roundup"))
            else:
                items_by_ep[key].append(topic_item(topic, "unmatched_topic", "unmatched"))

    # Build long CSV rows and page data
    csv_fields = [
        "date", "episode_id", "patreon_title", "patreon_url", "show_date",
        "video_title", "youtube_url", "youtube_title_cantonese", "youtube_url_cantonese",
        "viewable", "episode_kind", "topic_source",
        "item_index", "item_kind", "topic", "outlet", "article_title",
        "english_headline", "article_url", "patreon_article_url", "article_id",
        "article_date", "authors", "match_method", "url_status", "note",
    ]

    long_rows = []
    page_eps = []
    n_ep_with_article = 0
    n_ep_with_video_title = 0
    n_ep_with_topics = 0
    outlet_counter = Counter()
    match_methods = Counter()
    item_kinds = Counter()

    for rec in all_eps:
        key = ep_key(rec)
        items = items_by_ep.get(key) or []
        # stable item order: topic order first (articles/unmatched in original topic sequence), then same-day leftovers
        # already roughly in that order from the passes
        has_article = any(it["item_kind"] == "article" for it in items)
        if has_article:
            n_ep_with_article += 1
        if rec.get("video_title") and rec.get("youtube_url"):
            n_ep_with_video_title += 1
        if rec.get("topics") or rec.get("topic_source") == "youtube_nov16":
            n_ep_with_topics += 1
        for it in items:
            item_kinds[it["item_kind"]] += 1
            match_methods[it["match_method"]] += 1
            if it["item_kind"] in {"article", "cited_inside"} and it.get("outlet"):
                # normalize unknown
                outlet_counter[it["outlet"]] += 1

        if not items:
            long_rows.append({
                "date": rec["date"],
                "episode_id": rec["episode_id"],
                "patreon_title": rec["patreon_title"],
                "patreon_url": rec["patreon_url"],
                "show_date": rec.get("show_date") or "",
                "video_title": rec.get("video_title") or "",
                "youtube_url": rec.get("youtube_url") or "",
                "youtube_title_cantonese": rec.get("youtube_title_cantonese") or "",
                "youtube_url_cantonese": rec.get("youtube_url_cantonese") or "",
                "viewable": rec.get("viewable") or "",
                "episode_kind": rec.get("kind") or "",
                "topic_source": rec.get("topic_source") or "",
                "item_index": "",
                "item_kind": "",
                "topic": "",
                "outlet": "",
                "article_title": "",
                "english_headline": "",
                "article_url": "",
                "patreon_article_url": "",
                "article_id": "",
                "article_date": "",
                "authors": "",
                "match_method": "",
                "url_status": "",
                "note": "",
            })
        else:
            for i, it in enumerate(items, 1):
                long_rows.append({
                    "date": rec["date"],
                    "episode_id": rec["episode_id"],
                    "patreon_title": rec["patreon_title"],
                    "patreon_url": rec["patreon_url"],
                    "show_date": rec.get("show_date") or "",
                    "video_title": rec.get("video_title") or "",
                    "youtube_url": rec.get("youtube_url") or "",
                    "youtube_title_cantonese": rec.get("youtube_title_cantonese") or "",
                    "youtube_url_cantonese": rec.get("youtube_url_cantonese") or "",
                    "viewable": rec.get("viewable") or "",
                    "episode_kind": rec.get("kind") or "",
                    "topic_source": rec.get("topic_source") or "",
                    "item_index": str(i),
                    "item_kind": it["item_kind"],
                    "topic": it.get("topic") or "",
                    "outlet": it.get("outlet") or "",
                    "article_title": it.get("article_title") or "",
                    "english_headline": it.get("english_headline") or "",
                    "article_url": it.get("article_url") or "",
                    "patreon_article_url": it.get("patreon_article_url") or "",
                    "article_id": it.get("article_id") or "",
                    "article_date": it.get("article_date") or "",
                    "authors": it.get("authors") or "",
                    "match_method": it.get("match_method") or "",
                    "url_status": it.get("url_status") or "",
                    "note": it.get("note") or "",
                })

        page_eps.append({
            "d": rec["date"],
            "sd": rec.get("show_date") or "",
            "id": rec["episode_id"],
            "pt": rec["patreon_title"],
            "pu": rec["patreon_url"],
            "vt": rec.get("video_title") or "",
            "yu": rec.get("youtube_url") or "",
            "ct": rec.get("youtube_title_cantonese") or "",
            "cu": rec.get("youtube_url_cantonese") or "",
            "k": rec.get("kind") or "",
            "ts": rec.get("topic_source") or "",
            "items": [
                {
                    "k": it["item_kind"],
                    "tp": it.get("topic") or "",
                    "o": it.get("outlet") or "",
                    "t": it.get("article_title") or "",
                    "en": it.get("english_headline") or "",
                    "u": it.get("article_url") or "",
                    "m": it.get("match_method") or "",
                }
                for it in items
            ],
        })

    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(long_rows)

    page_payload = {
        "generated": "2026-11-18",
        "timezone": "America/New_York",
        "episodes": page_eps,
    }
    def compact(obj):
        if isinstance(obj, dict):
            return {k: compact(v) for k, v in obj.items() if v not in ("", None, [], {})}
        if isinstance(obj, list):
            return [compact(x) for x in obj]
        return obj

    OUT_JSON.write_text(json.dumps(compact(page_payload), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    n_patreon = sum(1 for r in all_eps if r.get("kind") != "youtube_only")
    n_yt_only = sum(1 for r in all_eps if r.get("kind") == "youtube_only")
    n_dates = len({r["date"] for r in all_eps})
    n_with_video = n_ep_with_video_title
    n_articles_featured = item_kinds["article"]
    n_unmatched = item_kinds["unmatched_topic"]
    n_cited = item_kinds["cited_inside"]
    n_comm = item_kinds["commentary"]

    stats = {
        "n_patreon_episodes": n_patreon,
        "n_youtube_only_dates": n_yt_only,
        "n_episode_rows": len(all_eps),
        "n_dates": n_dates,
        "n_episodes_with_matched_or_sameday_article": n_ep_with_article,
        "n_episodes_with_video_title_and_url": n_with_video,
        "n_episodes_with_topics": n_ep_with_topics,
        "item_kinds": dict(item_kinds),
        "match_methods": dict(match_methods),
        "outlet_tally_featured": outlet_counter.most_common(),
        "csv_rows": len(long_rows),
        "json_bytes": OUT_JSON.stat().st_size,
        "csv_path": str(OUT_CSV),
        "json_path": str(OUT_JSON),
    }
    OUT_STATS.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=== DISTILLATION STATS ===")
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    print("\n=== SAMPLE Nov 2026 ===")
    for rec in all_eps:
        if rec["date"].startswith("2026-11"):
            key = ep_key(rec)
            print(f"\n{rec['date']} [{rec['kind']}] {rec['patreon_title'] or '(no patreon)'} | video={rec.get('video_title','')[:80]}")
            print(f"  yt={rec.get('youtube_url')} topics_src={rec.get('topic_source')} n_topics={len(rec.get('topics') or [])}")
            for it in items_by_ep.get(key, []):
                print(f"  - {it['item_kind']:16} {it.get('match_method'):28} {(it.get('outlet') or '-'):12} {it.get('topic') or it.get('article_title')}"[:200])

    print("\n=== QA: topic_match samples (first 25) ===")
    n = 0
    for row in long_rows:
        if row["item_kind"] == "article" and row["match_method"].startswith("topic_match"):
            print(f"  {row['date']} topic={row['topic']!r} -> {row['outlet'] or '-'} | {row['article_title'][:60]} | {row['match_method']}")
            n += 1
            if n >= 25:
                break

    print("\nWrote", OUT_CSV, "rows", len(long_rows))
    print("Wrote", OUT_JSON, "bytes", OUT_JSON.stat().st_size)


if __name__ == "__main__":
    main()
