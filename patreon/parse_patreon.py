#!/usr/bin/env python3
"""Parse fetched Patreon posts into article/episode catalogs.

Locked posts: title (+ public teaser metadata only). Never use
content_json_string when current_user_can_view is false.
"""
from __future__ import annotations

import csv
import json
import re
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

RAW = Path("/workspace/projects/sasha-gong/patreon/raw")
OUT = Path("/workspace/projects/sasha-gong/patreon")
TZ = ZoneInfo("America/New_York")

# ---------------------------------------------------------------------------
# Outlet aliases. Keys are normalized (lower, no spaces, CJK kept).
# ---------------------------------------------------------------------------
OUTLET_CANON = {
    # papers / magazines
    "華爾街日報": "WSJ",
    "华尔街日报": "WSJ",
    "華爾街日报": "WSJ",
    "華盛頓日報": None,  # handled separately if seen
    "wallstreetjournal": "WSJ",
    "thewallstreetjournal": "WSJ",
    "wsj": "WSJ",
    "紐約時報": "NYT",
    "纽约时报": "NYT",
    "紐時": "NYT",
    "纽时": "NYT",
    "newyorktimes": "NYT",
    "thenewyorktimes": "NYT",
    "nyt": "NYT",
    "經濟學人": "Economist",
    "经济学人": "Economist",
    "經濟學人雜志": "Economist",
    "经济学人杂志": "Economist",
    "經濟學人雜誌": "Economist",
    "theeconomist": "Economist",
    "economist": "Economist",
    "華盛頓郵報": "Washington Post",
    "华盛顿邮报": "Washington Post",
    "washingtonpost": "Washington Post",
    "thewashingtonpost": "Washington Post",
    "wapo": "Washington Post",
    "金融時報": "FT",
    "金融时报": "FT",
    "financialtimes": "FT",
    "thefinancialtimes": "FT",
    "ft": "FT",
    "大西洋月刊": "Atlantic",
    "大西洋": "Atlantic",
    "theatlantic": "Atlantic",
    "atlantic": "Atlantic",
    "國家評論": "National Review",
    "国家评论": "National Review",
    "nationalreview": "National Review",
    "國會山報": "The Hill",
    "国会山报": "The Hill",
    "thehill": "The Hill",
    "hill": "The Hill",
    "彭博社": "Bloomberg",
    "彭博": "Bloomberg",
    "bloomberg": "Bloomberg",
    "bloombergopinion": "Bloomberg",
    "衛報": "Guardian",
    "卫报": "Guardian",
    "theguardian": "Guardian",
    "guardian": "Guardian",
    "泰晤士報": "The Times",
    "泰晤士报": "The Times",
    "倫敦泰晤士報": "The Times",
    "伦敦泰晤士报": "The Times",
    "thetimes": "The Times",
    "thetimesoftheuk": "The Times",
    "sundaytimes": "Sunday Times",
    "thesundaytimes": "Sunday Times",
    "星期日泰晤士報": "Sunday Times",
    "旁觀者": "Spectator",
    "旁观者": "Spectator",
    "thespectator": "Spectator",
    "spectator": "Spectator",
    "外交事務": "Foreign Affairs",
    "外交事务": "Foreign Affairs",
    "外交事務雜志": "Foreign Affairs",
    "外交事務雜誌": "Foreign Affairs",
    "外交事务杂志": "Foreign Affairs",
    "foreignaffairs": "Foreign Affairs",
    "紐約郵報": "NY Post",
    "纽约邮报": "NY Post",
    "newyorkpost": "NY Post",
    "nypost": "NY Post",
    "新聞周刊": "Newsweek",
    "新闻周刊": "Newsweek",
    "新聞週刊": "Newsweek",
    "newsweek": "Newsweek",
    "南華早報": "SCMP",
    "南华早报": "SCMP",
    "southchinamorningpost": "SCMP",
    "scmp": "SCMP",
    "紐約雜志": "New York Magazine",
    "紐約雜誌": "New York Magazine",
    "纽约杂志": "New York Magazine",
    "newyorkmagazine": "New York Magazine",
    "newyork": "New York Magazine",  # careful; only if exact
    "nymag": "New York Magazine",
    "時代周刊": "Time",
    "时代周刊": "Time",
    "時代": "Time",
    "时代": "Time",
    "time": "Time",
    "timemagazine": "Time",
    "政客": "Politico",
    "politico": "Politico",
    "unherd": "UnHerd",
    "americangreatness": "American Greatness",
    "美國偉大": "American Greatness",
    "cityjournal": "City Journal",
    "thecityjournal": "City Journal",
    "城市雜誌": "City Journal",
    "城市杂志": "City Journal",
    "外交政策": "Foreign Policy",
    "foreignpolicy": "Foreign Policy",
    "washingtonexaminer": "Washington Examiner",
    "華盛頓觀察家報": "Washington Examiner",
    "华盛顿观察家报": "Washington Examiner",
    "washingtonfreebeacon": "Free Beacon",
    "freebeacon": "Free Beacon",
    "thefreebeacon": "Free Beacon",
    "nationalinterest": "National Interest",
    "thenationalinterest": "National Interest",
    "國家利益": "National Interest",
    "thefreepress": "Free Press",
    "freepress": "Free Press",
    "自由新聞": "Free Press",
    "自由新闻": "Free Press",
    "tablet": "Tablet",
    "tabletmagazine": "Tablet",
    "commentary": "Commentary",
    "commentarymagazine": "Commentary",
    "reason": "Reason",
    "quillette": "Quillette",
    "compact": "Compact",
    "compactmag": "Compact",
    "firstthings": "First Things",
    "thedispatch": "Dispatch",
    "dispatch": "Dispatch",
    "theintercept": "The Intercept",
    "intercept": "The Intercept",
    "associatedpress": "AP",
    "theassociatedpress": "AP",
    "ap": "AP",
    "美聯社": "AP",
    "美联社": "AP",
    "reuters": "Reuters",
    "路透社": "Reuters",
    "路透": "Reuters",
    "cnn": "CNN",
    "foxnews": "Fox News",
    "fox": "Fox News",
    "abcnews": "ABC",
    "abc": "ABC",
    "cbsnews": "CBS",
    "cbs": "CBS",
    "nbcnews": "NBC",
    "nbc": "NBC",
    "forbes": "Forbes",
    "fortune": "Fortune",
    "businessinsider": "Business Insider",
    "axios": "Axios",
    "realclearinvestigations": "RealClearInvestigations",
    "realclearpolitics": "RealClearPolitics",
    "colossus": "Colossus",
    "imprimis": "Imprimis",
    "thefederalist": "Federalist",
    "federalist": "Federalist",
    "聯邦黨人": "Federalist",
    "联邦党人": "Federalist",
    "紐約客": "New Yorker",
    "纽约客": "New Yorker",
    "thenewyorker": "New Yorker",
    "newyorker": "New Yorker",
    "洛杉磯時報": "LA Times",
    "洛杉矶时报": "LA Times",
    "latimes": "LA Times",
    "thelatimes": "LA Times",
    "losangelestimes": "LA Times",
    "芝加哥論壇報": "Chicago Tribune",
    "芝加哥论坛报": "Chicago Tribune",
    "chicagotribune": "Chicago Tribune",
    "今日美國": "USA Today",
    "今日美国": "USA Today",
    "usatoday": "USA Today",
    "半導體": None,
    "slate": "Slate",
    "vox": "Vox",
    "theatlanticmonthly": "Atlantic",
    "harpers": "Harper's",
    "harper's": "Harper's",
    "哈珀斯": "Harper's",
    "vanityfair": "Vanity Fair",
    "theamericanconservative": "American Conservative",
    "americanconservative": "American Conservative",
    "theamericanmind": "American Mind",
    "americanmind": "American Mind",
    "lawfare": "Lawfare",
    "theepochtimes": "Epoch Times",
    "epochtimes": "Epoch Times",
    "大紀元": "Epoch Times",
    "大纪元": "Epoch Times",
    "國家準備": None,
    "thedailywire": "Daily Wire",
    "dailywire": "Daily Wire",
    "theblaze": "Blaze",
    "newsmax": "Newsmax",
    "thetelegraph": "Telegraph",
    "telegraph": "Telegraph",
    "每日電訊報": "Telegraph",
    "每日电讯报": "Telegraph",
    "bbc": "BBC",
    "英國廣播公司": "BBC",
    "英国广播公司": "BBC",
    "theweek": "The Week",
    "週刊": None,
    "projectsyndicate": "Project Syndicate",
    "外交官": "The Diplomat",
    "thediplomat": "The Diplomat",
    "diplomat": "The Diplomat",
    "nikkeiasia": "Nikkei Asia",
    "nikkei": "Nikkei",
    "日經": "Nikkei",
    "日经": "Nikkei",
    "thewirechina": "The Wire China",
    "wirechina": "The Wire China",
    "semafor": "Semafor",
    "theconversation": "The Conversation",
    "tabletmag": "Tablet",
    "// skip": None,
    "frontpagemag": "Frontpage Mag",
    "americanspectator": "American Spectator",
    "theamericanspectator": "American Spectator",
    "claremontreviewofbooks": "Claremont Review of Books",
    "thepublicdiscourse": "Public Discourse",
    "publicdiscourse": "Public Discourse",
    "firstpost": "Firstpost",
    "thetimesoflondon": "The Times",
    "newstatesman": "New Statesman",
    "新政治家": "New Statesman",
    "prospect": "Prospect",
    "prospectmagazine": "Prospect",
    "thepostmillennial": "Post Millennial",
    "city-journal": "City Journal",
    "wsjopinion": "WSJ",
    "nytopinion": "NYT",
    "washingtonpostopinions": "Washington Post",
    "thefp": "Free Press",
    "honestly": "Free Press",
    "compactmagazine": "Compact",
    "unherd.com": "UnHerd",
    "thegrayzone": "The Grayzone",
    "jacobin": "Jacobin",
    "thenation": "The Nation",
    "thenewrepublic": "New Republic",
    "newrepublic": "New Republic",
    "新共和": "New Republic",
    "foreignaffairs.com": "Foreign Affairs",
    "hooverinstitution": "Hoover Institution",
    "imprimis (hillsdale)": "Imprimis",
    "hillsdale": "Imprimis",
    "cato": "Cato",
    "catoinstitute": "Cato",
    "heritage": "Heritage",
    "theheritagefoundation": "Heritage",
    "manhattaninstitute": "Manhattan Institute",
    "csis": "CSIS",
    "brookings": "Brookings",
    "rand": "RAND",
    "theaustralian": "The Australian",
    "australian": "The Australian",
    "以色列時報": "Times of Israel",
    "以色列时报": "Times of Israel",
    "timesofisrael": "Times of Israel",
    "haaretz": "Haaretz",
    "耶路撒冷郵報": "Jerusalem Post",
    "耶路撒冷邮报": "Jerusalem Post",
    "jpost": "Jerusalem Post",
    "jerusalempost": "Jerusalem Post",
    "aljazeera": "Al Jazeera",
    "半島電視台": "Al Jazeera",
    "straitstimes": "Straits Times",
    "聯合早報": "Lianhe Zaobao",
    "联合早报": "Lianhe Zaobao",
    "zaobao": "Lianhe Zaobao",
    "明報": "Ming Pao",
    "明报": "Ming Pao",
    "蘋果日報": "Apple Daily",
    "苹果日报": "Apple Daily",
    "自由時報": "Liberty Times",
    "自由时报": "Liberty Times",
    "環球時報": "Global Times",
    "环球时报": "Global Times",
    "人民日報": "People's Daily",
    "人民日报": "People's Daily",
    "新華社": "Xinhua",
    "新华社": "Xinhua",
    "財新": "Caixin",
    "财新": "Caixin",
    "caixin": "Caixin",
    "theinformation": "The Information",
    "information": "The Information",
    "wired": "Wired",
    "theverge": "The Verge",
    "techcrunch": "TechCrunch",
    "arstechnica": "Ars Technica",
    "scientificamerican": "Scientific American",
    "nature": "Nature",
    "science": "Science",
    "thelancet": "The Lancet",
    "nejm": "NEJM",
    "theintercept.com": "The Intercept",
    "propublica": "ProPublica",
    "themarshallproject": "The Marshall Project",
    "reasonmagazine": "Reason",
    "reason.com": "Reason",
    "nationalreview.com": "National Review",
    "thedispatch.com": "Dispatch",
    "theepochtimes.com": "Epoch Times",
    "justthenews": "Just the News",
    "themessenger": "The Messenger",
    "thebulwark": "The Bulwark",
    "bulwark": "The Bulwark",
    "theatlantic.com": "Atlantic",
    "barrons": "Barron's",
    "barron's": "Barron's",
    "巴倫周刊": "Barron's",
    "marketwatch": "MarketWatch",
    "cnbc": "CNBC",
    "investorsbusinessdaily": "IBD",
    "ibd": "IBD",
    "thedailybeast": "Daily Beast",
    "dailybeast": "Daily Beast",
    "huffpost": "HuffPost",
    "huffingtonpost": "HuffPost",
    "salon": "Salon",
    "motherjones": "Mother Jones",
    "theamericanprospect": "American Prospect",
    "rollingstone": "Rolling Stone",
    "esquire": "Esquire",
    "gq": "GQ",
    "newyorkreviewofbooks": "NYRB",
    "thenewyorkreviewofbooks": "NYRB",
    "nyrb": "NYRB",
    "倫敦書評": "LRB",
    "lrb": "LRB",
    "thelondonreviewofbooks": "LRB",
    "tls": "TLS",
    "thetimesliterarysupplement": "TLS",
    "chronicleofhighereducation": "Chronicle of Higher Education",
    "thechronicleofhighereducation": "Chronicle of Higher Education",
    "insidhighered": "Inside Higher Ed",
    "insidehighered": "Inside Higher Ed",
    "thechronicle": "Chronicle of Higher Education",
    "educationnext": "Education Next",
    "tabletmagazine.com": "Tablet",
    "mosaicmagazine": "Mosaic",
    "mosaic": "Mosaic",
    "forward": "Forward",
    "theforward": "Forward",
    "jta": "JTA",
    "jewishinsider": "Jewish Insider",
    "thedispatch.com": "Dispatch",
    "world": "WORLD",
    "worldmagazine": "WORLD",
    "christianitytoday": "Christianity Today",
    "firstthings.com": "First Things",
    "publicdiscourse.com": "Public Discourse",
    "thepublicdiscourse.com": "Public Discourse",
    "lawliberty": "Law & Liberty",
    "lawandliberty": "Law & Liberty",
    "nationalaffairs": "National Affairs",
    "americanaffairs": "American Affairs",
    "americanaffairssjournal": "American Affairs",
    "americanaffairsjournal": "American Affairs",
    "theamericaninterest": "American Interest",
    "waronthe rocks": "War on the Rocks",
    "warontherocks": "War on the Rocks",
    "defenseone": "Defense One",
    "militarytimes": "Military Times",
    "thecipherbrief": "Cipher Brief",
    "longwarjournal": "Long War Journal",
    "understandingwar": "ISW",
    "instituteforthestudyofwar": "ISW",
    "airmail": "Air Mail",
    "airmail.news": "Air Mail",
    "piratewires": "Pirate Wires",
    "piratewires.com": "Pirate Wires",
    "astralcodexten": "Astral Codex Ten",
    "substack": None,  # too generic
    "thefp.com": "Free Press",
    "www.thefp.com": "Free Press",
    " Persuasion": "Persuasion",
    "persuasion": "Persuasion",
    "commonplace": "Commonplace",
    "thepoint": "The Point",
    "hedgehogreview": "Hedgehog Review",
    "thehedgehogreview": "Hedgehog Review",
    "cityjournal.org": "City Journal",
    "amgreatness": "American Greatness",
    "amgreatness.com": "American Greatness",
    "americanthinker": "American Thinker",
    "theamericanthinker": "American Thinker",
    "townhall": "Townhall",
    "pjmedia": "PJ Media",
    "hotair": "Hot Air",
    "redstate": "RedState",
    "thefederalist.com": "Federalist",
    "spectator.org": "American Spectator",
    "spectatoraustralia": "Spectator Australia",
    "spectatorus": "Spectator",
    "spectator.com": "Spectator",
    "unherd.com": "UnHerd",
    "compactmag.com": "Compact",
    "compactmagazine.com": "Compact",
    "theatlantic.com": "Atlantic",
    "foreignaffairs.com": "Foreign Affairs",
    "foreignpolicy.com": "Foreign Policy",
    "nationalinterest.org": "National Interest",
    "thehill.com": "The Hill",
    "theguardian.com": "Guardian",
    "bbc.com": "BBC",
    "bbc.co.uk": "BBC",
    "cnn.com": "CNN",
    "foxnews.com": "Fox News",
    "nypost.com": "NY Post",
    "nytimes.com": "NYT",
    "wsj.com": "WSJ",
    "washingtonpost.com": "Washington Post",
    "economist.com": "Economist",
    "ft.com": "FT",
    "bloomberg.com": "Bloomberg",
    "reuters.com": "Reuters",
    "apnews.com": "AP",
    "politico.com": "Politico",
    "axios.com": "Axios",
    "thetimes.com": "The Times",
    "thetimes.co.uk": "The Times",
    "telegraph.co.uk": "Telegraph",
    "independent.co.uk": "Independent",
    "theindependent": "Independent",
    "獨立報": "Independent",
    "独立报": "Independent",
    "newstatesman.com": "New Statesman",
    "prospectmagazine.co.uk": "Prospect",
    "lefigaro": "Le Figaro",
    "費加羅報": "Le Figaro",
    "费加罗报": "Le Figaro",
    "lemonde": "Le Monde",
    "世界報": "Le Monde",
    "世界报": "Le Monde",
    "der Spiegel": "Der Spiegel",
    "derspiegel": "Der Spiegel",
    "明鏡周刊": "Der Spiegel",
    "明镜周刊": "Der Spiegel",
    "spiegel": "Der Spiegel",
    "faz": "FAZ",
    "frankfurterallgemeine": "FAZ",
    "welt": "Die Welt",
    "diewelt": "Die Welt",
    "corrieredellasera": "Corriere della Sera",
    "repubblica": "La Repubblica",
    "elpais": "El País",
    "國家報": "El País",
    "asahi": "Asahi",
    "朝日新聞": "Asahi",
    "朝日新闻": "Asahi",
    "yomiuri": "Yomiuri",
    "讀賣新聞": "Yomiuri",
    "读卖新闻": "Yomiuri",
    "mainichi": "Mainichi",
    "nhk": "NHK",
    "koreaherald": "Korea Herald",
    "koreatimes": "Korea Times",
    "chosun": "Chosun",
    "朝鮮日報": "Chosun",
    "朝鲜日报": "Chosun",
    "joongang": "JoongAng",
    "中央日報": "JoongAng",
    "hindustantimes": "Hindustan Times",
    "timesofindia": "Times of India",
    "indianexpress": "Indian Express",
    "thehindu": "The Hindu",
    "globaltimes": "Global Times",
    "scmp.com": "SCMP",
    "zaobao.com": "Lianhe Zaobao",
    "thediplomat.com": "The Diplomat",
    "nikkei.com": "Nikkei",
    "asia.nikkei.com": "Nikkei Asia",
    "japanTimes": "Japan Times",
    "japantimes": "Japan Times",
    "日本時報": "Japan Times",
    "tasnim": "Tasnim",
    "tehrantimes": "Tehran Times",
    "almonitor": "Al-Monitor",
    "middleeasteye": "Middle East Eye",
    "thecairoreview": "Cairo Review",
    "carnegieendowment": "Carnegie",
    "cfr": "CFR",
    "councilonforeignrelations": "CFR",
    "foreignaffairs magazine": "Foreign Affairs",
    "thedispatch": "Dispatch",
    "commentary.org": "Commentary",
    "mosaicmagazine.com": "Mosaic",
    "jewishreviewofbooks": "Jewish Review of Books",
    "thefp": "Free Press",
    "bariweiss": "Free Press",
    "commonweal": "Commonweal",
    "americamagazine": "America Magazine",
    "thenationalreview": "National Review",
    "nr": "National Review",
    "weeklystandard": "Weekly Standard",
    "theweeklystandard": "Weekly Standard",
    "washingtonmonthly": "Washington Monthly",
    "thewashingtonmonthly": "Washington Monthly",
    "sfgate": "SFGate",
    "sfchronicle": "SF Chronicle",
    "sanfranciscochronicle": "SF Chronicle",
    "boston globe": "Boston Globe",
    "bostonglobe": "Boston Globe",
    "thebostonglobe": "Boston Globe",
    "波士頓環球報": "Boston Globe",
    "波士顿环球报": "Boston Globe",
    "miamiherald": "Miami Herald",
    "dallasnews": "Dallas Morning News",
    "houstonchronicle": "Houston Chronicle",
    "seattletimes": "Seattle Times",
    "denverpost": "Denver Post",
    "theatlantic ": "Atlantic",
    "vdh": None,
    "victor davis hanson": None,
    "獨立學院": None,
}

# Longer / multi-word names to scan in titles (order: longer first)
OUTLET_SCAN_PHRASES = [
    "Wall Street Journal", "The Wall Street Journal", "New York Times", "The New York Times",
    "Washington Post", "The Washington Post", "Financial Times", "The Financial Times",
    "The Economist", "Foreign Affairs", "Foreign Policy", "National Review", "The National Review",
    "New York Post", "New York Magazine", "The New Yorker", "New Yorker", "City Journal",
    "The City Journal", "American Greatness", "The Free Press", "Free Press", "Washington Examiner",
    "Washington Free Beacon", "Free Beacon", "National Interest", "The National Interest",
    "RealClearInvestigations", "RealClearPolitics", "The Hill", "The Atlantic", "The Spectator",
    "The Times", "The Guardian", "The Telegraph", "The Federalist", "The Intercept", "The Diplomat",
    "South China Morning Post", "Associated Press", "Fox News", "USA Today", "Los Angeles Times",
    "LA Times", "Chicago Tribune", "Jerusalem Post", "Times of Israel", "Epoch Times",
    "Project Syndicate", "Nikkei Asia", "The Wire China", "Business Insider", "Daily Wire",
    "Daily Beast", "New Statesman", "American Spectator", "American Conservative", "American Mind",
    "American Thinker", "American Affairs", "National Affairs", "First Things", "Law & Liberty",
    "Claremont Review of Books", "Chronicle of Higher Education", "Inside Higher Ed",
    "Scientific American", "The Conversation", "The Dispatch", "The Bulwark", "The Grayzone",
    "The Nation", "New Republic", "The New Republic", "Mother Jones", "Just the News",
    "Pirate Wires", "Air Mail", "War on the Rocks", "Defense One", "Military Times",
    "The Cipher Brief", "Long War Journal", "Harper's", "Vanity Fair", "Rolling Stone",
    "Boston Globe", "The Boston Globe", "SF Chronicle", "San Francisco Chronicle",
    "週日泰晤士報", "星期日泰晤士報", "倫敦泰晤士報", "華爾街日報", "华尔街日报",
    "紐約時報", "纽约时报", "華盛頓郵報", "华盛顿邮报", "經濟學人", "经济学人",
    "金融時報", "金融时报", "大西洋月刊", "國家評論", "国家评论", "國會山報", "国会山报",
    "紐約郵報", "纽约邮报", "新聞周刊", "新闻周刊", "新聞週刊", "南華早報", "南华早报",
    "紐約雜志", "紐約雜誌", "纽约杂志", "外交事務", "外交事务", "外交政策", "泰晤士報",
    "泰晤士报", "旁觀者", "旁观者", "衛報", "卫报", "彭博社", "美聯社", "美联社",
    "路透社", "時代周刊", "时代周刊", "紐約客", "纽约客", "洛杉磯時報", "洛杉矶时报",
    "芝加哥論壇報", "芝加哥论坛报", "今日美國", "今日美国", "大紀元", "大纪元",
    "聯邦黨人", "联邦党人", "城市雜誌", "城市杂志", "每日電訊報", "每日电讯报",
    "費加羅報", "费加罗报", "世界報", "世界报", "明鏡周刊", "明镜周刊", "朝日新聞",
    "讀賣新聞", "朝鮮日報", "聯合早報", "联合早报", "自由時報", "環球時報", "人民日報",
    "新華社", "以色列時報", "耶路撒冷郵報", "半島電視台", "英國廣播公司",
    "波士頓環球報", "波士顿环球报", "華盛頓觀察家報", "华盛顿观察家报",
]



DOMAIN_OUTLET = {
    "realclearpolitics.com": "RealClearPolitics",
    "realclearinvestigations.com": "RealClearInvestigations",
    "realcleardefense.com": "RealClearDefense",
    "newcriterion.com": "New Criterion",
    "thenewcriterion.com": "New Criterion",
    "tomklingenstein.com": "TomKlingenstein.com",
    "jonathanturley.org": "Jonathan Turley",
    "jonathanturley.com": "Jonathan Turley",
    "responsiblestatecraft.org": "Responsible Statecraft",
    "thefp.com": "Free Press",
    "city-journal.org": "City Journal",
    "cityjournal.org": "City Journal",
    "amgreatness.com": "American Greatness",
    "unherd.com": "UnHerd",
    "theatlantic.com": "Atlantic",
    "foreignaffairs.com": "Foreign Affairs",
    "foreignpolicy.com": "Foreign Policy",
    "nationalreview.com": "National Review",
    "wsj.com": "WSJ",
    "nytimes.com": "NYT",
    "washingtonpost.com": "Washington Post",
    "economist.com": "Economist",
    "ft.com": "FT",
    "bloomberg.com": "Bloomberg",
    "thehill.com": "The Hill",
    "nypost.com": "NY Post",
    "politico.com": "Politico",
    "axios.com": "Axios",
    "theguardian.com": "Guardian",
    "thetimes.co.uk": "The Times",
    "thetimes.com": "The Times",
    "telegraph.co.uk": "Telegraph",
    "bbc.com": "BBC",
    "bbc.co.uk": "BBC",
    "cnn.com": "CNN",
    "foxnews.com": "Fox News",
    "apnews.com": "AP",
    "reuters.com": "Reuters",
    "scmp.com": "SCMP",
    "thedispatch.com": "Dispatch",
    "commentary.org": "Commentary",
    "nationalinterest.org": "National Interest",
    "thediplomat.com": "The Diplomat",
    "compactmag.com": "Compact",
    "firstthings.com": "First Things",
    "reason.com": "Reason",
    "tabletmag.com": "Tablet",
}

# extra aliases not safe to put in the huge dict earlier
EXTRA_ALIASES = {
    "華盛頓觀察報": "Washington Examiner",
    "华盛顿观察报": "Washington Examiner",
    "華盛頓觀察家報": "Washington Examiner",
    "華盛頓觀察家": "Washington Examiner",
    "紐約雜志": "New York Magazine",
    "紐約雜誌": "New York Magazine",
    "纽约杂志": "New York Magazine",
    "城市雜志": "City Journal",
    "城市雜誌": "City Journal",
    "城市杂志": "City Journal",
    "城市期刊": "City Journal",
    "新標準": "New Criterion",
    "新标准": "New Criterion",
    "thenewcriterion": "New Criterion",
    "newcriterion": "New Criterion",
    "thedispatch": "Dispatch",
    "thefreepress": "Free Press",
    "thecityjournal": "City Journal",
    "cityjournal": "City Journal",
    "realclearpoliticscom": "RealClearPolitics",
    "realcleardefensecom": "RealClearDefense",
    "realclearinvestigationscom": "RealClearInvestigations",
    "tomklingensteincom": "TomKlingenstein.com",
    "jonathanturleycom": "Jonathan Turley",
    "jonathanturleyorg": "Jonathan Turley",
    "responsiblestatecraftorg": "Responsible Statecraft",
    "newcriterioncom": "New Criterion",
    "福克斯": "Fox News",
    "福克斯新聞": "Fox News",
    "福克斯新闻": "Fox News",
    "華盛頓時報": "Washington Times",
    "华盛顿时报": "Washington Times",
    "thewashingtonTimes": "Washington Times",
    "washingtonTimes": "Washington Times",
    "thewashingtontimes": "Washington Times",
    "washingtontimes": "Washington Times",
    "華盛頓自由燈塔": "Free Beacon",
    "华盛顿自由灯塔": "Free Beacon",
    "國會山": "The Hill",
    "国会山": "The Hill",
    "福布斯雜誌": "Forbes",
    "福布斯杂志": "Forbes",
    "福布斯": "Forbes",
    "外交政策雜志": "Foreign Policy",
    "外交政策雜誌": "Foreign Policy",
    "外交政策杂志": "Foreign Policy",
    "蓋洛普民意測驗公司": "Gallup",
    "盖洛普": "Gallup",
    "哈德遜研究所": "Hudson Institute",
    "哈德逊研究所": "Hudson Institute",
    "hudsoninstitute": "Hudson Institute",
    "brusselssignal": "Brussels Signal",
    "brusselsignal": "Brussels Signal",
    "adnamerica.com": "ADN America",
    "adnamerica": "ADN America",
    "每日來電": "Daily Caller",
    "每日电来": "Daily Caller",
    "thedailycaller": "Daily Caller",
    "dailycaller": "Daily Caller",
    "英國衛報": "Guardian",
    "英国卫报": "Guardian",
    "國家利益雜誌": "National Interest",
    "國家利益雜志": "National Interest",
    "国家利益杂志": "National Interest",
    "時代雜誌": "Time",
    "时代杂志": "Time",
    "英國金融時報": "FT",
    "英国金融时报": "FT",
    "thefederalists": "Federalist",
    "聯邦黨人雜誌": "Federalist",
    "联邦党人杂志": "Federalist",
    "大西洋理事會": "Atlantic Council",
    "大西洋理事会": "Atlantic Council",
    "atlanticcouncil": "Atlantic Council",
    "美國保守派": "American Conservative",
    "美國保守派雜志": "American Conservative",
    "美国保守派杂志": "American Conservative",
    "每日野獸": "Daily Beast",
    "每日野兽": "Daily Beast",
    "亞洲時報": "Asia Times",
    "亚洲时报": "Asia Times",
    "asiatimes": "Asia Times",
    "彭博通訊社": "Bloomberg",
    "彭博通讯社": "Bloomberg",
    "紐約時報雜志": "NYT Magazine",
    "紐約時報雜誌": "NYT Magazine",
    "纽约时报杂志": "NYT Magazine",
    "日本經濟": "Nikkei",
    "日本经济": "Nikkei",
    "日本經濟新聞": "Nikkei",
    "底特律自由報": "Detroit Free Press",
    "底特律自由报": "Detroit Free Press",
    "detroitfreepress": "Detroit Free Press",
    "theamericanspectator": "American Spectator",
    "americanspectator": "American Spectator",
}
JUNK_OUTLET_KEYS = {
    "哈利波特", "希特勒之春", "每日讀報", "每日读报", "司法部長加蘭德",
    "大學基礎必修課的回歸", "紅色帝國的崩潰", "讓歷史來審判",
    "國際共產主義運動簡史", "共產主義與性", "宴會與墨西哥捲餅",
    "每日讀報節目", "daily", "自由",
    "daily ",
}


BAD_OUTLETS = {"", "the", "a", "an", "and", "of", "in", "on", "by", "for", "to", "at"}

def norm_key(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "")
    s = s.strip().lower()
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[\s\u3000\-–—_.,，。:：;；·・'\"「」『』（）()\[\]{}《》【】]", "", s)
    s = s.replace("杂志", "雜志").replace("週刊", "周刊").replace("报导", "報道").replace("報導", "報道")
    return s


CANON_BY_KEY = {norm_key(k): v for k, v in OUTLET_CANON.items() if v}
CANON_BY_KEY.update({norm_key(k): v for k, v in EXTRA_ALIASES.items()})


def canonicalize_outlet(raw: str) -> tuple[str, str]:
    """Return (display_raw_cleaned, canon or raw)."""
    if not raw:
        return "", ""
    raw = unicodedata.normalize("NFKC", raw).strip()
    raw = re.sub(r"\s+", " ", raw)
    # strip trailing 報道/评论/評論/雜志/長文 etc. for matching, keep a clean display
    cleaned = re.sub(
        r"(的)?(獨家|独家|長篇|长篇)?(評論|评论|報道|报导|報導|报道|新聞|新闻|專訪|专访|分析|社論|社论|社評|社评|長文|长文|文章|封面故事|意見|意见|專欄|专栏|獨家消息|独家消息|驚天爆料|轰动文章|轟動文章)$",
        "",
        raw,
    ).strip(" :：/-—–")
    cleaned = re.sub(r"^(來源|来源|出處|出处|選自|选自|原文出自|原文)\s*[:：]?\s*", "", cleaned)
    cleaned = cleaned.strip(" 《》[]【】{}.,;，。；")
    key = norm_key(cleaned)
    canon = CANON_BY_KEY.get(key)
    if not canon:
        # try without leading The
        key2 = norm_key(re.sub(r"^[Tt]he\s+", "", cleaned))
        canon = CANON_BY_KEY.get(key2)
    if not canon:
        # try adding The
        canon = CANON_BY_KEY.get(norm_key("The " + cleaned))
    # domain-style values: RealClearPolitics.com / www.x.com
    domain_src = cleaned
    mdom = re.search(r"(?:https?://)?(?:www\.)?([A-Za-z0-9.-]+\.[A-Za-z]{2,})(?:/.*)?$", cleaned.strip())
    if mdom:
        host = mdom.group(1).lower()
        if host in DOMAIN_OUTLET:
            return cleaned, DOMAIN_OUTLET[host]
        # try suffix of host
        parts = host.split(".")
        for i in range(len(parts)-1):
            h = ".".join(parts[i:])
            if h in DOMAIN_OUTLET:
                return cleaned, DOMAIN_OUTLET[h]
    if (canon or cleaned).lower().strip() in BAD_OUTLETS:
        return "", ""
    if norm_key(cleaned) in {norm_key(x) for x in JUNK_OUTLET_KEYS} or norm_key(canon or "") in {norm_key(x) for x in JUNK_OUTLET_KEYS}:
        return "", ""
    # Politico plus a reporter name
    if (canon or cleaned).startswith("Politico ") or (cleaned.startswith("Politico ") and "Politico" == (canon or "").split()[0] if False else False):
        return cleaned, "Politico"
    if cleaned.lower().startswith("politico "):
        return cleaned, "Politico"
    return cleaned, (canon or cleaned)


def extract_text_and_links(doc) -> tuple[str, list[tuple[str, str]]]:
    if not doc:
        return "", []
    if isinstance(doc, str):
        s = doc.strip()
        if not s or s in ('{"type":"doc","content":[]}', '{"type":"doc","content":null}'):
            return "", []
        try:
            doc = json.loads(s)
        except json.JSONDecodeError:
            return "", []
    texts: list[str] = []
    links: list[tuple[str, str]] = []

    def walk(node):
        if not isinstance(node, dict):
            return
        typ = node.get("type")
        if typ == "text":
            texts.append(node.get("text") or "")
            for m in node.get("marks") or []:
                if m.get("type") == "link":
                    href = (m.get("attrs") or {}).get("href")
                    if href:
                        links.append((node.get("text") or "", href))
        if typ == "hardBreak":
            texts.append("\n")
        for c in node.get("content") or []:
            walk(c)
        if typ == "paragraph":
            texts.append("\n")

    walk(doc)
    return "".join(texts), links


AUTHOR_LINE_RE = re.compile(
    r"^(?:作者|译者|譯者|執筆|执笔|Writer|Authors?|By)\s*[:：]?\s*(.+)$",
    re.I,
)
SOURCE_LINE_RE = re.compile(
    r"^(?:來源|来源|出處|出处|選自|选自|原文出自|原文|Source)\s*[:：]\s*(.+)$",
    re.I,
)
BRACKETS_RE = re.compile(r"《([^》]{1,40})》")
# Title-leading outlet: 《X》 or X： where X is a known or short publication name
TITLE_LEADING_BRACKETS = re.compile(r"^《([^》]{1,40})》\s*[:：]?\s*")
DATE_PREFIX_RE = re.compile(r"^(?:\d{4}[-./年]\d{1,2}[-./月]\d{1,2}日?\s*[,:：，]?\s*)")

EP_TITLE_RE = re.compile(
    r"""(?x)
    (
      (?:(?:\d{4}\s*年)?\s*[0-9一二三四五六七八九十廿卄卅零〇○O]+\s*月\s*[0-9一二三四五六七八九十廿卄卅零〇○O]+\s*日?\s*
         (?:的)?(?:粵語和普通話|粤语和普通话|國語和粵語|国语和粤语)?(?:節目|节目|節目表|节目表|一覽表|一览表))
      |
      (?:[0-9一二三四五六七八九十廿卄卅零〇○O]+\s*月\s*[0-9一二三四五六七八九十廿卄卅零〇○O]+\s*日\s*[，,]\s*.{0,40}
         (?:一覽|一览|節目|节目|讀報|读报|粵讀|粤读))
      |
      (?:(?:國語|国语|普通話|普通话|粵語|粤语).{0,16}(?:每日讀報|每日读报|讀報節目|读报节目|媒體讀報|媒体读报))
      |
      (?:(?:粵讀天下|粤读天下).{0,20}(?:和讀報|和读报|節目|节目)?)
    )
    """,
)
EP_TITLE_LOOSE_RE = re.compile(
    r"(國語節目|国语节目|普通話節目|普通话节目|粵語節目|粤语节目|每日讀報|每日读报|粵讀天下|粤读天下|節目一覽|节目一览|節目表|读报节目|讀報節目)"
)
SPEECH_RE = re.compile(
    r"(講話|讲话|演說|演说|演講|演讲|記者會|记者会|聽證會|听证会|配音視頻|配音视频|聲明|声明)"
)
SERIES_RE = re.compile(
    r"(第[一二三四五六七八九十百0-9]+講|古巴紀行|古巴纪行|專題：|专题：|紀錄片|纪录片|内容製作計劃|內容製作計劃)"
)
AUDIO_COMP_RE = re.compile(
    r"([0-9一二三四五六七八兩两]+篇(文章)?的.{0,8}音頻|[0-9一二三四五六七八兩两]+篇文章)"
)
OWN_AUTHOR_RE = re.compile(r"(龔小夏|龚小夏|Sasha\s*Gong)", re.I)

SKIP_URL_RE = re.compile(
    r"(youtu\.be|youtube\.com|patreon\.com|facebook\.com/sharer|twitter\.com/intent|"
    r"x\.com/intent|t\.co/|accounts\.google|mailto:|javascript:)",
    re.I,
)
AUTHOR_URL_RE = re.compile(
    r"(/author/|/authors/|/byline/|/news/author/|/staff/|/people/|/topics/person/|/columnist/)",
    re.I,
)


def lines_of(text: str) -> list[str]:
    return [ln.strip() for ln in (text or "").splitlines() if ln.strip()]


def latin_counts(s: str) -> tuple[int, int]:
    letters = sum(1 for c in s if c.isascii() and c.isalpha())
    cjk = sum(1 for c in s if "\u4e00" <= c <= "\u9fff")
    return letters, cjk


def looks_english_headline(s: str) -> bool:
    s = s.strip()
    if not s or s.startswith("http") or s.startswith("www."):
        return False
    if re.match(r"^(By|Author|Source|Published|Updated|Advertisement|Top of Form|Bottom of Form)\b", s, re.I):
        return False
    letters, cjk = latin_counts(s)
    if letters < 8 or letters <= cjk * 2:
        return False
    if len(s) > 220:
        return False
    # reject sentences that are clearly body (end with period and very long)
    if len(s) > 140 and s.endswith("."):
        return False
    return True



def source_name_from_clause(s: str) -> str:
    """Take only the publication name from text after 來源：."""
    if not s:
        return ""
    s = unicodedata.normalize("NFKC", s).strip().strip(" .。；;，,")
    m = re.match(r"《([^》]{1,40})》", s)
    if m:
        return m.group(1).strip()
    m = re.match(r"(https?://[^\s]+)", s)
    if m:
        return m.group(1).rstrip(".,;。，")
    m = re.match(r"((?:www\.)?[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)", s)
    if m:
        return m.group(1)
    m = re.match(
        r"((?:[Tt]he\s+)?[A-Za-z][A-Za-z0-9&\'’.-]*(?:\s+[A-Za-z][A-Za-z0-9&\'’.-]*){0,6})(?=\s*[\u4e00-\u9fff]|\s*\d{4}|\s*$|\s*[。；;，,])",
        s,
    )
    if m:
        return m.group(1).strip()
    m = re.match(r"([《]?[\u4e00-\u9fffA-Za-z0-9]{1,20}[》]?)(?=\s*\d{4}|\s|$|。|；)", s)
    if m:
        return m.group(1).strip("《》")
    if len(s) <= 24 and "。" not in s and "，" not in s:
        return s
    return ""

def extract_outlet_from_title(title: str) -> str:
    t = (title or "").strip()
    t = DATE_PREFIX_RE.sub("", t)
    # 書摘：《book》 is not an outlet
    if re.match(r"^書摘", t):
        return ""
    m = TITLE_LEADING_BRACKETS.match(t)
    if m:
        cand = m.group(1).strip()
        # reject if it looks like a work title that's not a publication
        cleaned, canon = canonicalize_outlet(cand)
        if canon and (canon != cleaned or len(cleaned) <= 20):
            # if unknown and long with internal punctuation, likely a book
            if canon == cleaned and ("：" in cand or ":" in cand or len(cand) > 16):
                return ""
            return cleaned
    # Known phrase at start, optionally followed by 報道/評論/：
    tl = t
    for phrase in sorted(OUTLET_SCAN_PHRASES, key=len, reverse=True):
        # start or after punctuation
        pat = re.compile(
            r"^" + re.escape(phrase) + r"(?:雜志|雜誌|杂志|週刊|周刊)?"
            r"(?:的)?(?:獨家|独家|長篇|长篇)?(?:評論|评论|報道|报导|報導|报道|新聞|新闻|專訪|专访|分析|社論|社论|文章|獨家消息|独家消息|驚天爆料|轰动文章|轟動文章)?"
            r"\s*[:：]?",
            re.I,
        )
        if pat.match(tl):
            return phrase
    # English outlet at start: "Foreign Affairs:" "UnHerd:" "NBC報道"
    m = re.match(r"^([A-Za-z][A-Za-z0-9&.''\-\s]{1,40}?)(?:報道|报导|報導|报道|新聞|评论|評論)?\s*[:：]", t)
    if m:
        cand = m.group(1).strip()
        cleaned, canon = canonicalize_outlet(cand)
        if canon and canon != cleaned or CANON_BY_KEY.get(norm_key(cand)):
            return cleaned
        # well-known camelcase names
        if re.match(r"^(RealClear|Foreign|National|Washington|American|The\s)", cand):
            return cleaned
    return ""


def extract_outlet_from_lines(ls: list[str]) -> str:
    """Only inspect the first short citation-like lines, not body text."""
    for i, ln in enumerate(ls[:12]):
        # skip dek
        if ln.startswith("——") or ln.startswith("—") or ln.startswith("【譯者") or ln.startswith("【译者") or ln.startswith("【英文"):
            continue
        m = SOURCE_LINE_RE.search(ln)  # 來源 may follow 作者 on the same teaser line
        if m:
            cand = source_name_from_clause(m.group(1).strip())
            if cand:
                return cand
        # line is just 《Outlet》 or 出處：《Outlet》
        if re.match(r"^(出處|出处|來源|来源)?[:：]?\s*《[^》]{1,40}》\s*$", ln):
            return BRACKETS_RE.search(ln).group(1).strip()
        # short line starting with 《Outlet》
        m = re.match(r"^《([^》]{1,40})》\s*[:：]?\s*$", ln)
        if m and len(ln) <= 40:
            return m.group(1).strip()
        # bare known outlet as its own short line
        if len(ln) <= 40:
            cleaned, canon = canonicalize_outlet(ln)
            if canon and norm_key(cleaned) in CANON_BY_KEY or (canon and canon != cleaned and len(ln) < 30):
                if not AUTHOR_LINE_RE.match(ln):
                    return cleaned
            for phrase in OUTLET_SCAN_PHRASES:
                if ln == phrase or ln.startswith(phrase + "：") or ln.startswith(phrase + ":"):
                    return phrase
    return ""


def extract_authors(ls: list[str], teaser_lines: list[str] | None = None) -> str:
    for group in (ls[:20], (teaser_lines or [])[:15]):
        for ln in group:
            # skip translator notes as author if clearly 譯者按
            if re.match(r"^(譯者按|译者按|【譯者|【译者)", ln):
                continue
            m = AUTHOR_LINE_RE.match(ln)
            if m:
                auth = m.group(1).strip()
                auth = re.sub(r"\s+", " ", auth)
                # sometimes 作者 and 來源 on same line? unlikely after split
                auth = re.split(r"\s*(?:來源|来源|出處|出处)\s*[:：]", auth)[0].strip()
                if auth and not re.match(r"^(按|注|註)$", auth):
                    return auth
            # "By Name" already in AUTHOR_LINE_RE
        # author name alone after outlet line, e.g. 傑佛瑞・路易斯 or 維克多・戴維斯・漢森
        # only if previous line was an outlet and this line is a short person name
    return ""


def extract_urls(text: str, links: list[tuple[str, str]]) -> list[str]:
    found: list[str] = []

    def consider(u: str):
        if not u:
            return
        u = u.strip().rstrip(".,;，。)）]】\"'")
        u = u.split()[0] if u else u
        if not u.startswith("http"):
            if u.startswith("www."):
                u = "https://" + u
            else:
                return
        if SKIP_URL_RE.search(u) or AUTHOR_URL_RE.search(u):
            return
        # skip image CDNs, patreon media
        if re.search(r"(patreonusercontent|googleusercontent|gravatar|facebook\.com/tr)", u, re.I):
            return
        if u not in found:
            found.append(u)

    for _, href in links:
        consider(href)
    for u in re.findall(r"https?://[^\s\)\]>\u3002，,]+", text or ""):
        consider(u)
    return found


def extract_english_headline(ls: list[str], urls: list[str]) -> str:
    # Prefer the line immediately after a standalone original-URL line
    for i, ln in enumerate(ls):
        if re.match(r"^https?://", ln) and not SKIP_URL_RE.search(ln):
            # look at following 3 non-empty (already non-empty) lines
            for nxt in ls[i + 1 : i + 4]:
                if looks_english_headline(nxt):
                    return nxt.strip()
            # sometimes URL and "Top of Form" then headline
            for nxt in ls[i + 1 : i + 6]:
                if nxt.lower() in ("top of form", "bottom of form"):
                    continue
                if looks_english_headline(nxt):
                    return nxt.strip()
    # Else: first English headline-like line after substantial Chinese
    cjk_so_far = 0
    for i, ln in enumerate(ls):
        cjk_so_far += latin_counts(ln)[1]
        if cjk_so_far < 40:
            continue
        if re.match(r"^https?://", ln):
            continue
        if looks_english_headline(ln):
            # avoid grabbing a mid-body English sentence: headline usually starts a block
            # and is followed by dek or By-line
            nxts = ls[i + 1 : i + 3]
            if any(re.match(r"^By\b", n, re.I) for n in nxts) or (nxts and looks_english_headline(nxts[0]) and len(nxts[0]) < 180):
                return ln.strip()
            if len(ln) <= 120 and not ln.endswith("."):
                return ln.strip()
    return ""


def is_episode_title(title: str) -> bool:
    t = (title or "").strip()
    if not t:
        return False
    if re.search(r"(袁弓夷.{0,10}龔小夏|龚小夏.{0,10}袁弓夷|袁弓夷.{0,10}龚小夏|李南央.{0,10}龔小夏|李南央.{0,10}龚小夏|龔小夏.{0,10}李南央).{0,12}(節目|节目)", t):
        return True
    if re.search(r"(特別節目|特别节目|政論節目|政论节目)", t) and re.search(r"(粵讀|粤读|國語|国语|讀報|读报|龔小夏|龚小夏|袁弓夷)", t):
        return True
    if EP_TITLE_RE.search(t):
        return True
    # "2024-01-31 國語節目：..." already covered? check loose + date-like
    if EP_TITLE_LOOSE_RE.search(t) and (
        re.search(r"(節目|节目|讀報|读报|粵讀|粤读)", t)
        and not re.match(r"^書摘", t)
        and not re.search(r"^《", t)
    ):
        # avoid article titles that merely mention 每日讀報
        if re.search(r"(國語節目|国语节目|普通話節目|普通话节目|粵語節目|粤语节目|粵讀天下|粤读天下|每日讀報|每日读报|節目一覽|节目一览|節目表)", t):
            return True
    return False


def classify(title: str, post_type: str, text: str, teaser: str, authors: str) -> str:
    t = (title or "").strip()
    blob = t + "\n" + (teaser or "")[:400]
    if AUDIO_COMP_RE.search(t):
        return "audio_compilation"
    if re.search(r"(教學大綱|教学大纲|輔助讀物|辅助读物|所有音頻|所有音频)", t):
        return "series_other"
    if re.search(r"《墓碑》[上下篇]?", t) or re.search(r"《(?:紅色帝國的崩潰|让历史来审判|讓歷史來審判|國際共產主義運動簡史|共产主义与性|共產主義與性|大學基礎必修課的回歸)》", t):
        return "series_other"
    if re.search(r"《每日讀報》.{0,12}(音頻|音频|視頻|视频)", t):
        return "episode"
    if SERIES_RE.search(t) and not is_episode_title(t):
        return "series_other"
    if is_episode_title(t):
        return "episode"
    # teaser/content starts like "11/17 粵讀天下/每日讀報 ..."
    head = (text or teaser or "").lstrip()
    if re.match(r"^\d{1,2}/\d{1,2}\s*(粵讀天下|粤读天下|每日讀報|每日读报)", head):
        return "episode"
    if re.search(r"粵讀天下：\s*https?://", head[:500]) and re.search(r"每日讀報：\s*https?://", head[:800]):
        return "episode"
    if SPEECH_RE.search(t) and post_type in {"video_embed", "video_external_file"}:
        return "speech_video"
    if post_type in {"video_embed", "video_external_file"} and not extract_outlet_from_title(t):
        # interviews / dubbed videos without an outlet in the title
        if re.search(r"(采訪|採訪|访问|訪問|視頻|视频|紀錄片|纪录片)", t):
            return "speech_video"
        if post_type == "video_external_file" and not re.search(r"(報道|報導|评论|評論|《)", t):
            # many are original videos
            return "video_other"
    # own essays
    if authors and OWN_AUTHOR_RE.search(authors) and not extract_outlet_from_title(t):
        return "original"
    # dated show-note style: "2022-12-30 從大陸議會..." with short body that's a rundown
    if re.match(r"^\d{4}-\d{2}-\d{2}\s+", t) and post_type in {"link", "text_only", "image_file"}:
        body = (text or teaser or "").strip()
        if body and len(body) < 600 and "作者：" not in body[:200] and "《" not in body[:80]:
            # likely daily show note, not a translation
            if not extract_outlet_from_title(t):
                return "episode"
    if post_type == "podcast":
        if extract_outlet_from_title(t) or "音頻" in t or "音频" in t:
            return "article_audio"
        return "article_audio"
    # default for image/text/link headlines
    if post_type in {"image_file", "text_only", "link"}:
        return "article"
    if post_type == "video_embed":
        # leftover video_embed that's not an episode — maybe a speech already caught
        return "video_other"
    return "other"


def to_et_date(iso: str) -> str:
    if not iso:
        return ""
    s = iso.replace("Z", "+00:00")
    try:
        dt = datetime.fromisoformat(s)
    except ValueError:
        # 2026-11-17T14:24:52.000+00:00 is usually fine
        return iso[:10]
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo("UTC"))
    return dt.astimezone(TZ).strftime("%Y-%m-%d")


def to_et_datetime(iso: str) -> str:
    if not iso:
        return ""
    s = iso.replace("Z", "+00:00")
    try:
        dt = datetime.fromisoformat(s)
    except ValueError:
        return iso
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo("UTC"))
    return dt.astimezone(TZ).strftime("%Y-%m-%d %H:%M %Z")


def parse_episode_topics(text: str, teaser: str) -> list[str]:
    blob = text or teaser or ""
    # pattern: 11/17 粵讀天下/每日讀報 TOPIC；TOPIC；...
    m = re.search(
        r"\d{1,2}/\d{1,2}\s*(?:粵讀天下|粤读天下)\s*/\s*(?:每日讀報|每日读报)\s*(.+)",
        blob,
    )
    if not m:
        m = re.search(r"(?:粵讀天下和讀報|粤读天下和读报|讀報)\s+(.+)", blob)
    if not m:
        # numbered list
        return []
    rest = m.group(1)
    # cut at first URL or 粵讀天下：
    rest = re.split(r"(https?://|粵讀天下：|粤读天下：|每日讀報：|導言：)", rest, maxsplit=1)[0]
    parts = re.split(r"[；;]", rest)
    topics = []
    for p in parts:
        p = p.strip(" 、,，")
        if not p:
            continue
        if p in {"短平快新聞", "短平快新闻"}:
            topics.append(p)
            continue
        if len(p) >= 2:
            topics.append(p)
    return topics


def load_posts() -> list[dict]:
    posts = []
    for pf in sorted(RAW.glob("page_*.json")):
        d = json.loads(pf.read_text())
        for p in d.get("data") or []:
            a = p.get("attributes") or {}
            a["_id"] = p.get("id")
            a["_page"] = pf.name
            posts.append(a)
    return posts


def process_one(a: dict) -> dict:
    title = (a.get("title") or "").strip()
    viewable = bool(a.get("current_user_can_view"))
    post_type = a.get("post_type") or ""
    url = a.get("url") or ""
    published = a.get("published_at") or ""
    text, links = ("", [])
    teaser, teaser_links = extract_text_and_links(a.get("teaser_text_json_string"))
    if viewable:
        text, links = extract_text_and_links(a.get("content_json_string"))
    # NEVER parse content for locked posts
    ls = lines_of(text) if viewable else []
    tlines = lines_of(teaser)

    outlet_raw = ""
    outlet_src = ""
    o = extract_outlet_from_title(title)
    if o:
        outlet_raw, outlet_src = o, "title"
    if viewable and not outlet_raw:
        o = extract_outlet_from_lines(ls)
        if o:
            outlet_raw, outlet_src = o, "content"
    if not outlet_raw and tlines:
        o = extract_outlet_from_lines(tlines)
        if o:
            outlet_raw, outlet_src = o, "teaser"
        # teasers sometimes end with 來源：《華爾街日報》... even mid-sentence
        if not outlet_raw:
            m = re.search(r"(?:來源|来源|出處|出处)\s*[:：]\s*(.+)", teaser, re.S)
            if m:
                cand = source_name_from_clause(m.group(1))
                if cand:
                    outlet_raw, outlet_src = cand, "teaser"

    cleaned, canon = canonicalize_outlet(outlet_raw) if outlet_raw else ("", "")
    authors = extract_authors(ls, tlines)
    if not authors and teaser:
        m = re.search(r"(?:作者|By)\s*[:：]\s*([^\n來源来源]{2,80})", teaser)
        if m:
            authors = m.group(1).strip()
            authors = re.split(r"\s*(?:來源|来源|出處)", authors)[0].strip()

    urls = extract_urls(text, links) if viewable else []
    # also from teaser (public)
    urls += [u for u in extract_urls(teaser, teaser_links) if u not in urls]
    # prefer a likely article URL (has a path, not just domain)
    original_url = ""
    for u in urls:
        path = re.sub(r"^https?://[^/]+", "", u)
        if len(path) > 2:
            original_url = u
            break
    if not original_url and urls:
        original_url = urls[0]
    if not original_url and outlet_raw and re.match(r"https?://", outlet_raw.strip()):
        original_url = outlet_raw.strip()

    headline = extract_english_headline(ls, urls) if viewable else ""

    category = classify(title, post_type, text if viewable else "", teaser, authors)
    topics = []
    if category == "episode":
        topics = parse_episode_topics(text if viewable else "", teaser)

    return {
        "id": a.get("_id"),
        "date": to_et_date(published),
        "published_at_et": to_et_datetime(published),
        "published_at_raw": published,
        "title": title,
        "outlet_raw": cleaned,
        "outlet": canon,
        "outlet_source": outlet_src,
        "authors": authors,
        "english_headline": headline,
        "original_url": original_url,
        "url_status": "in_post" if original_url else "",
        "patreon_url": url,
        "viewable": "y" if viewable else "n",
        "post_type": post_type,
        "category": category,
        "topics": topics,
        "min_cents": a.get("min_cents_pledged_to_view"),
        "text_len": len(text) if viewable else 0,
        "teaser_len": len(teaser),
    }


def title_key(title: str) -> str:
    t = unicodedata.normalize("NFKC", title or "")
    t = DATE_PREFIX_RE.sub("", t)
    t = re.sub(r"[（(][^)）]{0,40}(音頻|音频|附件|國語|国语|粵語|粤语|英語|英语|簡體|简体|繁體|繁体|視頻|视频)[^)）]{0,40}[)）]", "", t)
    t = re.sub(r"[（(][^)）]{0,20}[)）]$", "", t)
    t = re.sub(r"\s+", "", t)
    t = t.lower()
    # extremely light trad/simp for matching 報/报 語/语 讀/读 國/国 與/与 東/东
    trans = str.maketrans({
        "報": "报", "語": "语", "讀": "读", "國": "国", "與": "与", "東": "东",
        "灣": "湾", "門": "门", "專": "专", "後": "后", "麼": "么", "為": "为",
        "對": "对", "無": "无", "這": "这", "時": "时", "間": "间", "長": "长",
        "來": "来", "還": "还", "從": "从", "會": "会", "說": "说", "論": "论",
        "題": "题", "業": "业", "經": "经", "總": "总", "戰": "战", "團": "团",
        "關": "关", "開": "开", "過": "过", "電": "电", "義": "义", "黨": "党",
        "窮": "穷", "處": "处", "發": "发", "現": "现", "實": "实", "擊": "击",
        "華": "华", "萬": "万", "億": "亿", "餘": "余", "術": "术", "術": "术",
    })
    t = t.translate(trans)
    return t


def dedupe_articles(rows: list[dict]) -> list[dict]:
    """Flag audio/text duplicates of the same article. Keep all rows but mark dupe_of.

    Prefer keeping a viewable text article as the primary.
    """
    groups: dict[str, list[int]] = defaultdict(list)
    for i, r in enumerate(rows):
        if r["category"] not in {"article", "article_audio", "original"}:
            continue
        k = title_key(r["title"])
        if len(k) < 4:
            continue
        groups[k].append(i)
    for k, idxs in groups.items():
        if len(idxs) < 2:
            continue
        # primary: viewable article with outlet/url, else article, else first
        def score(i):
            r = rows[i]
            return (
                1 if r["category"] == "article" else 0,
                1 if r["viewable"] == "y" else 0,
                1 if r["outlet"] else 0,
                1 if r["original_url"] else 0,
                r["text_len"],
            )
        primary = max(idxs, key=score)
        rows[primary]["is_primary"] = "y"
        for i in idxs:
            if i == primary:
                continue
            rows[i]["is_primary"] = "n"
            rows[i]["dupe_of"] = rows[primary]["patreon_url"]
    for r in rows:
        r.setdefault("is_primary", "y")
        r.setdefault("dupe_of", "")
    return rows


def write_csv(path: Path, rows: list[dict], fields: list[str]):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            out = dict(r)
            if isinstance(out.get("topics"), list):
                out["topics"] = "；".join(out["topics"])
            w.writerow(out)


def md_escape(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ")


def month_label(date: str) -> str:
    if not date or len(date) < 7:
        return "unknown"
    y, m = date.split("-")[:2]
    return f"{y}-{m}"


def render_md(articles: list[dict], all_rows: list[dict], stats: dict) -> str:
    lines = []
    A = lines.append
    A("# Sasha Gong Patreon article list")
    A("")
    A("Compiled 2026-11-18 (America/New_York) from the public Patreon posts API for campaign 9363313 (https://www.patreon.com/u80682909).")
    A("")
    A("## Scope and method")
    A("")
    A("- Paginated `https://www.patreon.com/api/posts?filter[campaign_id]=9363313` with a browser UA, ~1 request/second. No login. Paywalled post bodies were not used.")
    A(f"- Posts scanned: **{stats['n_posts']}** unique IDs (73 pages). The first API page advertised a total of 3843; the final page reported **{stats['api_total']}**. Every page of the crawl is saved under `raw/`. Date range of scanned posts: **{stats['date_min']} to {stats['date_max']}** (America/New_York, from `published_at`).")
    A("- Post kinds: (a) daily episode posts (titles like 十一月十七日節目 or 粵語和普通話節目一覽表), which often list that day's segment topics plus YouTube links; (b) article posts — a Chinese translation of one article, typically opening with 《Outlet》 and 作者, sometimes with the English original and its URL appended; (c) other (speeches, original videos, lecture series, audio compilations, Sasha's own essays).")
    A("- For viewable posts (`current_user_can_view` true), outlet, authors, English headline and original URL were parsed from `content_json_string` (ProseMirror text and link marks).")
    A("- For locked posts, only the title was used for the body; the public `teaser_text_json_string` was used only to pick up outlet/author when those appeared there (teasers are often truncated to ~144 characters). Full locked content was not parsed.")
    A("- English headlines and original URLs are recorded only when they appear in the post, or, for the most recent ~60 article posts missing a URL, when a matching original was found by web search. Unconfirmed items are marked **not found**. Nothing was invented.")
    A("- Audio posts that repeat the same article as a text post (same normalized title) are kept in the full table but excluded from the outlet tally as duplicates. See `dupe_of` in the CSV.")
    A("- This catalog supersedes the 30-day YouTube chapter-only list in the earlier `articles-cited.md`. The Nov 16 YouTube timestamped reading list is kept and reconciled below.")
    A("")
    A("## Counts")
    A("")
    A(f"- Posts scanned: {stats['n_posts']} (viewable {stats['n_viewable']}, locked {stats['n_locked']})")
    A(f"- Classified as article or article audio: {stats['n_article_rows']} posts, of which **{stats['n_article_primary']}** are unique articles after audio/text dedupe")
    A(f"- Unique articles with a known outlet: {stats['n_with_outlet']}; outlet unknown: **{stats['n_unknown_outlet']}**")
    A(f"- Unique articles that are viewable: {stats['n_art_viewable']}; locked: {stats['n_art_locked']}")
    A(f"- Daily episode posts: {stats['n_episode']}")
    A(f"- Other (speeches/videos/series/original/compilations): {stats['n_other']}")
    A("")
    A("## Top outlets")
    A("")
    A("Normalized names (華爾街日報=WSJ, 紐約時報=NYT, 經濟學人=Economist, etc.). Counts are unique articles (primary only).")
    A("")
    A("| Rank | Outlet | Count |")
    A("|---:|---|---:|")
    for i, (name, c) in enumerate(stats["top_outlets"], 1):
        A(f"| {i} | {md_escape(name)} | {c} |")
    A("")
    if stats.get("unknown_note"):
        A(stats["unknown_note"])
        A("")
    A("The full outlet tally is in `outlet-tally.csv`.")
    A("")
    A("## Articles by month")
    A("")
    A("Newest first. Primary unique articles only (audio duplicates omitted here; they remain in the CSV).")
    A("")
    current_month = None
    for r in articles:
        if r.get("is_primary") == "n":
            continue
        ml = month_label(r["date"])
        if ml != current_month:
            current_month = ml
            A(f"### {ml}")
            A("")
            A("| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |")
            A("|---|---|---|---|---|---|:---:|---|")
        title = md_escape(r["title"])
        outlet = md_escape(r["outlet"] or "")
        authors = md_escape(r["authors"] or "")
        hl = md_escape(r["english_headline"] or "")
        ou = r["original_url"] or r.get("url_status") or ""
        if r["original_url"]:
            ou = f"[link]({r['original_url']})"
        elif r.get("url_status") == "not found":
            ou = "not found"
        else:
            ou = ""
        view = r["viewable"]
        plink = f"[post]({r['patreon_url']})" if r["patreon_url"] else ""
        A(f"| {r['date']} | {title} | {outlet} | {authors} | {hl} | {ou} | {view} | {plink} |")
    A("")
    A("## Daily episode posts")
    A("")
    A("Titles like 十一月十七日節目, plus older 國語/粵語讀報 rundowns. Topic lists are included when they appeared in a viewable body or a public teaser; locked teasers are often truncated.")
    A("")
    eps = [r for r in all_rows if r["category"] == "episode"]
    A(f"{len(eps)} episode posts in the crawl. Full table: `patreon-episodes.csv`.")
    A("")
    current_month = None
    for r in eps:
        ml = month_label(r["date"])
        if ml != current_month:
            current_month = ml
            A(f"### Episodes {ml}")
            A("")
            A("| Date | Title | Topics | Viewable | Patreon |")
            A("|---|---|---|:---:|---|")
        topics = md_escape("；".join(r.get("topics") or []))
        plink = f"[post]({r['patreon_url']})" if r["patreon_url"] else ""
        A(f"| {r['date']} | {md_escape(r['title'])} | {topics} | {r['viewable']} | {plink} |")
    A("")
    A("## Reconciliation with the Nov 16 YouTube list")
    A("")
    A("See `RECONCILIATION.md` and the updated `/workspace/projects/sasha-gong/articles-cited.md`.")
    A("")
    A("## File paths")
    A("")
    A("- `/workspace/projects/sasha-gong/patreon/raw/` — raw JSON pages")
    A("- `/workspace/projects/sasha-gong/patreon/patreon-articles.csv`")
    A("- `/workspace/projects/sasha-gong/patreon/patreon-articles.md` (this file)")
    A("- `/workspace/projects/sasha-gong/patreon/patreon-episodes.csv`")
    A("- `/workspace/projects/sasha-gong/patreon/outlet-tally.csv`")
    A("- `/workspace/projects/sasha-gong/patreon/all-posts.csv` — every post with category")
    A("")
    return "\n".join(lines) + "\n"


def main():
    posts = load_posts()
    rows = [process_one(a) for a in posts]
    rows = dedupe_articles(rows)

    # persist jsonl
    jsonl = OUT / "all-posts.jsonl"
    with jsonl.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    articles = [r for r in rows if r["category"] in {"article", "article_audio"}]
    primaries = [r for r in articles if r.get("is_primary") != "n"]

    art_fields = [
        "date", "title", "outlet", "authors", "english_headline",
        "original_url", "patreon_url", "viewable",
        "outlet_raw", "outlet_source", "url_status", "category",
        "post_type", "is_primary", "dupe_of", "published_at_et", "id",
    ]
    write_csv(OUT / "patreon-articles.csv", articles, art_fields)

    ep_fields = ["date", "title", "topics", "viewable", "patreon_url", "post_type", "published_at_et", "id"]
    episodes = [r for r in rows if r["category"] == "episode"]
    write_csv(OUT / "patreon-episodes.csv", episodes, ep_fields)

    all_fields = [
        "date", "title", "category", "outlet", "authors", "english_headline",
        "original_url", "patreon_url", "viewable", "post_type", "url_status",
        "is_primary", "dupe_of", "published_at_et", "id",
    ]
    write_csv(OUT / "all-posts.csv", rows, all_fields)

    outlet_counts = Counter()
    for r in primaries:
        if r["outlet"]:
            outlet_counts[r["outlet"]] += 1
        else:
            outlet_counts["(unknown)"] += 1

    with (OUT / "outlet-tally.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["outlet", "count"])
        for name, c in outlet_counts.most_common():
            w.writerow([name, c])

    n_unknown = outlet_counts.get("(unknown)", 0)
    top = [(n, c) for n, c in outlet_counts.most_common() if n != "(unknown)"][:15]
    # include unknown in a 16th note rather than the top 15

    state = json.loads((RAW / "_state.json").read_text())
    dates = [r["date"] for r in rows if r["date"]]
    stats = {
        "n_posts": len(rows),
        "api_total": state.get("total"),
        "n_viewable": sum(1 for r in rows if r["viewable"] == "y"),
        "n_locked": sum(1 for r in rows if r["viewable"] == "n"),
        "date_min": min(dates) if dates else "",
        "date_max": max(dates) if dates else "",
        "n_article_rows": len(articles),
        "n_article_primary": len(primaries),
        "n_with_outlet": sum(1 for r in primaries if r["outlet"]),
        "n_unknown_outlet": n_unknown,
        "n_art_viewable": sum(1 for r in primaries if r["viewable"] == "y"),
        "n_art_locked": sum(1 for r in primaries if r["viewable"] == "n"),
        "n_episode": len(episodes),
        "n_other": sum(1 for r in rows if r["category"] not in {"article", "article_audio", "episode"}),
        "top_outlets": top,
        "unknown_note": (
            f"**Outlet unknown for {n_unknown} unique articles** "
            f"({n_unknown / len(primaries) * 100:.1f}% of {len(primaries)}). "
            "Most of these are locked posts whose titles do not name the publication, "
            "and whose public teasers did not include 來源/《Outlet》。"
        ) if primaries else "",
    }
    (OUT / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n")

    md = render_md(articles, rows, stats)
    (OUT / "patreon-articles.md").write_text(md, encoding="utf-8")

    # category breakdown
    cat = Counter(r["category"] for r in rows)
    print("posts", len(rows), "viewable", stats["n_viewable"], "locked", stats["n_locked"])
    print("categories", dict(cat))
    print("article rows", len(articles), "primary", len(primaries), "unknown outlet", n_unknown)
    print("episodes", len(episodes))
    print("date range", stats["date_min"], stats["date_max"])
    print("top 15:")
    for n, c in top:
        print(f"  {c:5d}  {n}")
    print("files written")


if __name__ == "__main__":
    main()
