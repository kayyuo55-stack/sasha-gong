#!/usr/bin/env python3
"""Fetch all public Patreon posts for campaign 9363313. Polite: ~1 req/sec, backoff on 429."""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

RAW = Path("/workspace/projects/sasha-gong/patreon/raw")
RAW.mkdir(parents=True, exist_ok=True)
STATE = RAW / "_state.json"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
BASE = "https://www.patreon.com/api/posts"
FIELDS = "title,published_at,url,current_user_can_view,min_cents_pledged_to_view,post_type,content_json_string,teaser_text_json_string"

def build_url(cursor=None, count=50):
    q = {
        "filter[campaign_id]": "9363313",
        "filter[contains_exclusive_posts]": "true",
        "sort": "-published_at",
        "fields[post]": FIELDS,
        "page[count]": str(count),
    }
    if cursor:
        q["page[cursor]"] = cursor
    # urllib will encode brackets
    return BASE + "?" + urllib.parse.urlencode(q)

def load_state():
    if STATE.exists():
        return json.loads(STATE.read_text())
    return {"next_page": 1, "cursor": None, "done": False, "total": None, "fetched_posts": 0}

def save_state(st):
    STATE.write_text(json.dumps(st, indent=2))

def fetch(url, attempt=0):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = resp.read()
            code = resp.status
            return code, body
    except urllib.error.HTTPError as e:
        body = e.read() if e.fp else b""
        return e.code, body

def main():
    st = load_state()
    if st.get("done"):
        print(f"Already done. pages={st['next_page']-1} posts={st['fetched_posts']} total={st['total']}")
        return
    page = st["next_page"]
    cursor = st["cursor"]
    while True:
        url = build_url(cursor)
        print(f"[page {page}] fetching cursor={cursor!r} ...", flush=True)
        code, body = fetch(url)
        if code == 429:
            wait = min(60, 5 * (2 ** min(attempt if False else 0, 5)))
            # simple increasing backoff from file?
            wait = 15
            # peek Retry-After if we can; we didn't keep headers. sleep 15, then 30, 60
            n429 = st.get("n429", 0) + 1
            st["n429"] = n429
            wait = min(120, 15 * (2 ** min(n429 - 1, 3)))
            print(f"  429 backoff {wait}s (n429={n429})", flush=True)
            save_state(st)
            time.sleep(wait)
            continue
        if code != 200:
            print(f"  HTTP {code} body={body[:300]!r}", flush=True)
            st["last_error"] = {"code": code, "body": body[:500].decode("utf-8", "replace")}
            save_state(st)
            time.sleep(10)
            # retry same page
            continue
        # success
        st["n429"] = 0
        data = json.loads(body)
        out = RAW / f"page_{page:04d}.json"
        out.write_bytes(body)
        n = len(data.get("data") or [])
        meta = data.get("meta") or {}
        pag = meta.get("pagination") or {}
        total = pag.get("total")
        next_cur = (pag.get("cursors") or {}).get("next")
        st["total"] = total
        st["fetched_posts"] = st.get("fetched_posts", 0) + n
        print(f"  saved {out.name} n={n} running={st['fetched_posts']} total={total} next={bool(next_cur)}", flush=True)
        if not next_cur or n == 0:
            st["done"] = True
            st["next_page"] = page + 1
            st["cursor"] = None
            save_state(st)
            print("DONE", flush=True)
            break
        st["next_page"] = page + 1
        st["cursor"] = next_cur
        save_state(st)
        page += 1
        cursor = next_cur
        time.sleep(1.1)

if __name__ == "__main__":
    main()
