#!/usr/bin/env python3
"""Merge conservative web-search originals into the article catalog.

Only rows among the most recent 60 unique article posts that lacked a URL.
Headlines and URLs come from the identified original; nothing was invented.
"""
import csv
import json
from collections import Counter
from pathlib import Path

OUT = Path("/workspace/projects/sasha-gong/patreon")

# Keyed by exact Patreon title
SEARCHES = {
    "黃仁勳的婚外情如何演變成一場國家安全噩夢": {
        "original_url": "https://www.wsj.com/tech/ai/how-jensen-huangs-affair-spiraled-into-a-national-security-nightmare-d9b43304",
        "english_headline": "How Jensen Huang's Affair Spiraled Into a National Security Nightmare",
        "outlet": "WSJ",
        "outlet_raw": "Wall Street Journal",
        "authors": "Robbie Whelan、Amrith Ramkumar",
        "url_status": "websearch",
    },
    "中期選舉：藍色浪潮、參議院爭奪戰與不擇手段的競選": {
        "original_url": "https://www.realclearpolitics.com/articles/2026/11/03/the_midterms_a_blue_wave_a_senate_fight_and_a_campaign_without_rules_154646.html",
        "english_headline": "The Midterms: A Blue Wave, a Senate Fight and a Campaign Without Rules",
        "outlet": "RealClearPolitics",
        "outlet_raw": "RealClearPolitics",
        "url_status": "websearch",
    },
    "《華爾街日報》：博索納羅如何逃離巴西：誘餌車隊、私人飛機與白宮盟友": {
        "original_url": "https://www.wsj.com/world/americas/how-bolsonaro-fled-brazil-decoys-a-private-jet-and-a-friend-in-the-white-house-a752b829",
        "english_headline": "How Bolsonaro Fled Brazil: Decoys, a Private Jet and a Friend in the White House",
        "outlet": "WSJ",
        "authors": "Vera Bergengruen, Samantha Pearson, Ryan Dubé and Philip Wegmann",
        "url_status": "websearch",
    },
    "《紐約時報》驚天爆料：民主黨秘密操縱阿拉斯加州選舉候選人名單的內幕": {
        "original_url": "https://www.nytimes.com/2026/10/28/us/politics/alaska-dan-sullivan-conspiracy-peltola.html",
        "english_headline": "Inside Democrats' Secret Effort to Stack Alaska's Ballot",
        "outlet": "NYT",
        "url_status": "websearch",
    },
    "大衛·薩巴蒂尼遭性騷擾指控後失去一切，如今獲判600萬美元賠償": {
        "original_url": "https://www.thefp.com/p/david-sabatini-lost-everything-then-he-won",
        "english_headline": "David Sabatini Lost Everything After Being Accused of Sexual Harassment. He Just Won $6 Million.",
        "outlet": "Free Press",
        "outlet_raw": "The Free Press",
        "url_status": "websearch",
    },
    "加州擬議中的億萬富豪稅如何成為民主黨的一場「混亂鬧劇」": {
        "original_url": "https://www.wsj.com/politics/california-billionaire-tax-democratic-party-f4729c1d",
        "english_headline": "How the Proposed California Billionaire Tax Became a ‘Hot Mess’ for Democrats",
        "outlet": "WSJ",
        "url_status": "websearch",
    },
    "革命來到阿爾巴尼亞": {
        "original_url": "https://unherd.com/2026/10/the-revolution-arrives-in-albania/",
        "english_headline": "The revolution arrives in Albania",
        "outlet": "UnHerd",
        "url_status": "websearch",
    },
    "司法部要求隔離「非公民」選票 加州選務官員感到困惑與不安": {
        "original_url": "https://apnews.com/article/california-elections-voter-fraud-noncitizen-voting-trump-c0d91dbb27593bbc29b65cda1a80ee5e",
        "english_headline": "California election officials rattled by DOJ demand to sequester ballots within 48 hours",
        "outlet": "AP",
        "url_status": "websearch",
    },
    "深層次的中期選舉": {
        "original_url": "https://amgreatness.com/2026/10/20/the-deep-midterms/",
        "english_headline": "The Deep Midterms",
        "outlet": "American Greatness",
        "authors": "Victor Davis Hanson",
        "url_status": "websearch",
    },
    "史密森尼學會參觀人數持續下降": {
        "original_url": "https://www.city-journal.org/article/smithsonian-museums-national-museum-of-american-history-attendance",
        "english_headline": "The Smithsonian’s Dwindling Attendance",
        "outlet": "City Journal",
        "authors": "Jeffrey H. Anderson",
        "url_status": "websearch",
    },
    "《華爾街日報》：福利國家正在壓垮英國": {
        "original_url": "https://www.wsj.com/world/uk/united-kingdom-welfare-disability-payouts-737d77a0",
        "english_headline": "The Welfare State Is Crushing Britain",
        "outlet": "WSJ",
        "authors": "Max Colchester and David Luhnow",
        "url_status": "websearch",
    },
    "華爾街日報：中國經濟走弱 正在造就失落的一代": {
        "original_url": "https://www.wsj.com/world/china-economy-gen-z-f9058941",
        "english_headline": "China’s Weakening Economy Is Creating a Lost Generation",
        "outlet": "WSJ",
        "authors": "Hannah Miao",
        "url_status": "websearch",
    },
    "《經濟學人》：啟發馬斯克奔向火星的人": {
        "original_url": "https://www.economist.com/interactive/1843/2026/10/09/the-man-who-inspired-elon-musk-to-shoot-for-mars",
        "english_headline": "The man who inspired Elon Musk to shoot for Mars",
        "outlet": "Economist",
        "authors": "Jacob Mikanowski",
        "url_status": "websearch",
    },
    "《紐約時報》轟動文章：為每一個黑人孩子而戰，我是否背叛了自己的孩子？": {
        "original_url": "https://www.nytimes.com/2026/09/20/magazine/ny-public-schools-black-students-segregation.html",
        "english_headline": "In Fighting for Every Black Child, Did I Betray My Own?",
        "outlet": "NYT",
        "authors": "Nikole Hannah-Jones",
        "url_status": "websearch",
    },
    "關於伊斯蘭、歐洲以及我們所面臨危險的謊言": {
        "original_url": "https://www.thefp.com/p/ayaan-hirsi-ali-the-lie-about-islam",
        "english_headline": "The Lie About Islam, Europe, and the Dangers We Face",
        "outlet": "Free Press",
        "outlet_raw": "The Free Press",
        "authors": "Ayaan Hirsi Ali",
        "url_status": "websearch",
    },
    "中國駭客公司如何利用AI大幅提升網路間諜能力": {
        "original_url": "https://www.wsj.com/tech/how-a-chinese-hacking-firm-tapped-ai-to-supercharge-cyber-spying-b577c846",
        "english_headline": "How a Chinese Hacking Firm Tapped AI to Supercharge Cyber-Spying",
        "outlet": "WSJ",
        "authors": "Josh Chin、Gabriele Steinhauser、Tripti Lahiri",
        "url_status": "websearch",
    },
    "傑森·阿戴的悲劇": {
        "original_url": "https://www.vogue.com/article/the-tragedy-of-jason-arday",
        "english_headline": "The Tragedy of Jason Arday",
        "outlet": "Vogue",
        "authors": "Raven Smith",
        "url_status": "websearch",
    },
    # Explicit not-found: title too generic, or several plausible originals
    "藍色海嘯": {"url_status": "not found"},
    "校園強姦迷思": {"url_status": "not found"},
    "康奈爾大學前學生指控遭兄弟會成員輪姦案披露更多細節": {"url_status": "not found"},
    "白宮從習近平訪問中得到了什麼": {"url_status": "not found"},
    "民調專家：如何看待這次密西根州選舉": {"url_status": "not found"},
    "《泰晤士報》：劍橋大學年輕黑人教授抄襲與作假風波": {"url_status": "not found"},
}

NOTES = {
    "藍色海嘯": "Several 2026 midterm pieces used this phrase, including an NYT student briefing of the same title; no single original could be confirmed from the locked Patreon title alone.",
    "校園強姦迷思": "A common essay title (including older Heather Mac Donald work) and 2026 campus-rape commentary; no unique 2026 original matched with confidence.",
    "康奈爾大學前學生指控遭兄弟會成員輪姦案披露更多細節": "AP, CNN and local outlets all ran similar 'new details' stories in late September–early October 2026; which one she translated could not be confirmed.",
    "白宮從習近平訪問中得到了什麼": "Multiple summit takeaway pieces (WaPo, NPR, BBC, CSIS, Heritage) ran that week; no unique match.",
    "民調專家：如何看待這次密西根州選舉": "Several Michigan-polling explainers ran around the same date; no unique match.",
    "《泰晤士報》：劍橋大學年輕黑人教授抄襲與作假風波": "The Times published several Jason Arday plagiarism stories in late July–early August 2026; the Aug 4 post cannot be tied to one URL.",
}


def main():
    articles_path = OUT / "patreon-articles.csv"
    rows = list(csv.DictReader(articles_path.open(encoding="utf-8")))
    fields = list(rows[0].keys())
    if "search_note" not in fields:
        fields.append("search_note")
    updated = 0
    not_found = 0
    prim = [r for r in rows if r.get("is_primary") != "n"]
    # only apply to the most recent 60 primaries
    recent_titles = {r["title"] for r in prim[:60]}
    for r in rows:
        title = r["title"]
        if title not in SEARCHES:
            continue
        if title not in recent_titles:
            continue
        if r.get("original_url") and r.get("url_status") == "in_post":
            continue
        patch = SEARCHES[title]
        for k, v in patch.items():
            if k in ("authors", "outlet", "outlet_raw") and r.get(k) and k != "outlet":
                # keep existing authors if present unless empty
                if r.get(k):
                    if k == "authors" and r.get("authors"):
                        continue
            if v:
                r[k] = v
        if patch.get("url_status") == "not found":
            r["url_status"] = "not found"
            r["search_note"] = NOTES.get(title, "")
            not_found += 1
        else:
            r["url_status"] = "websearch"
            r["search_note"] = "English original identified by web search from the Patreon title (and outlet/authors when present). Not present in the (locked) post body."
            updated += 1
    # write csv
    with articles_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"updated urls={updated} not_found={not_found}")

    # also patch all-posts.csv and jsonl
    all_path = OUT / "all-posts.csv"
    all_rows = list(csv.DictReader(all_path.open(encoding="utf-8")))
    afields = list(all_rows[0].keys())
    by_title = {r["title"]: r for r in rows}
    for r in all_rows:
        src = by_title.get(r["title"])
        if not src:
            continue
        for k in ("original_url", "english_headline", "outlet", "authors", "url_status"):
            if src.get(k) and (not r.get(k) or r.get("url_status") != "in_post"):
                if k in src:
                    r[k] = src[k]
    with all_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=afields, extrasaction="ignore")
        w.writeheader()
        w.writerows(all_rows)

    jsonl = OUT / "all-posts.jsonl"
    new_lines = []
    for line in jsonl.read_text(encoding="utf-8").splitlines():
        rec = json.loads(line)
        src = by_title.get(rec.get("title"))
        if src:
            for k in ("original_url", "english_headline", "outlet", "authors", "url_status"):
                if src.get(k):
                    if rec.get("url_status") == "in_post" and k in ("original_url", "english_headline"):
                        continue
                    rec[k] = src[k]
        new_lines.append(json.dumps(rec, ensure_ascii=False))
    jsonl.write_text("\n".join(new_lines) + "\n", encoding="utf-8")

    # recount outlet tally from primary articles
    prim = [r for r in rows if r.get("is_primary") != "n"]
    counts = Counter(r["outlet"] if r.get("outlet") else "(unknown)" for r in prim)
    with (OUT / "outlet-tally.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["outlet", "count"])
        for name, c in counts.most_common():
            w.writerow([name, c])
    print("unknown", counts.get("(unknown)", 0), "of", len(prim))
    print("top 15:")
    shown = 0
    for name, c in counts.most_common():
        if name == "(unknown)":
            continue
        print(f"  {c:4d}  {name}")
        shown += 1
        if shown >= 15:
            break

    # save search log
    log = {
        "scope": "most recent 60 unique article posts lacking a URL already in the post",
        "found": updated,
        "not_found": not_found,
        "results": SEARCHES,
        "not_found_notes": NOTES,
    }
    (OUT / "websearch-recent60.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
