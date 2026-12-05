# Sasha Gong Patreon article list

Compiled 2026-11-18 (America/New_York) from the public Patreon posts API for campaign 9363313 (https://www.patreon.com/u80682909).

## Scope and method

- Paginated `https://www.patreon.com/api/posts?filter[campaign_id]=9363313` with a browser UA, ~1 request/second. No login. Paywalled post bodies were not used.
- Posts scanned: **3613** unique IDs (73 pages). The first API page advertised a total of 3843; the final page reported **3613**. Every page of the crawl is saved under `raw/`. Date range of scanned posts: **2022-10-04 to 2026-11-17** (America/New_York, from `published_at`).
- Post kinds: (a) daily episode posts (titles like 十一月十七日節目 or 粵語和普通話節目一覽表), which often list that day's segment topics plus YouTube links; (b) article posts — a Chinese translation of one article, typically opening with 《Outlet》 and 作者, sometimes with the English original and its URL appended; (c) other (speeches, original videos, lecture series, audio compilations, Sasha's own essays).
- For viewable posts (`current_user_can_view` true), outlet, authors, English headline and original URL were parsed from `content_json_string` (ProseMirror text and link marks).
- For locked posts, only the title was used for the body; the public `teaser_text_json_string` was used only to pick up outlet/author when those appeared there (teasers are often truncated to ~144 characters). Full locked content was not parsed.
- English headlines and original URLs are recorded only when they appear in the post, or, for the most recent ~60 article posts missing a URL, when a matching original was found by web search. Unconfirmed items are marked **not found**. Nothing was invented.
- Audio posts that repeat the same article as a text post (same normalized title) are kept in the full table but excluded from the outlet tally as duplicates. See `dupe_of` in the CSV.
- This catalog supersedes the 30-day YouTube chapter-only list in the earlier `articles-cited.md`. The Nov 16 YouTube timestamped reading list is kept and reconciled below.
- Of the most recent 60 unique article posts, 37 already had an original URL in the (viewable) post. Of the remaining 23, web search identified **17** English originals; **6** are marked not found (title too generic, or several plausible originals). Those search-derived URLs are labeled `websearch` in the CSV and were not invented.

## Counts

- Posts scanned: 3613 (viewable 744, locked 2869)
- Classified as article or article audio: 2409 posts, of which **2352** are unique articles after audio/text dedupe
- Unique articles with a known outlet: 479; outlet unknown: **1873**
- Unique articles that are viewable: 464; locked: 1888
- Daily episode posts: 747
- Other (speeches/videos/series/original/compilations): 457

## Top outlets

Normalized names (華爾街日報=WSJ, 紐約時報=NYT, 經濟學人=Economist, etc.). Counts are unique articles (primary only).

| Rank | Outlet | Count |
|---:|---|---:|
| 1 | WSJ | 110 |
| 2 | NYT | 30 |
| 3 | NY Post | 24 |
| 4 | Foreign Affairs | 22 |
| 5 | RealClearPolitics | 17 |
| 6 | Politico | 17 |
| 7 | Washington Post | 17 |
| 8 | The Hill | 16 |
| 9 | CNN | 15 |
| 10 | City Journal | 14 |
| 11 | Economist | 14 |
| 12 | Newsweek | 12 |
| 13 | Time | 8 |
| 14 | Federalist | 8 |
| 15 | Washington Examiner | 8 |

**Outlet unknown for 1873 unique articles** (79.6% of 2352). Most of these are locked posts whose titles do not name the publication, and whose public teasers did not include 來源/《Outlet》。

The full outlet tally is in `outlet-tally.csv`.

## Articles by month

Newest first. Primary unique articles only (audio duplicates omitted here; they remain in the CSV).

### 2026-11

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2026-11-17 | 昔日死對頭斯蒂芬·米勒與馬可·盧比奧結成意外聯盟 | WSJ | 亞歷克斯·利里、薇拉·貝爾根格魯恩、羅比·格拉默 | Once Bitter Rivals, Stephen Miller and Marco Rubio Form Unlikely Alliance | [link](https://www.wsj.com/politics/once-bitter-rivals-stephen-miller-and-marco-rubio-form-unlikely-alliance-3aaa17c6?mod=e2tw) | y | [post](https://www.patreon.com/u80682909/posts/xi-ri-si-dui-tou-175603930) |
| 2026-11-10 | 黃仁勳的婚外情如何演變成一場國家安全噩夢 | WSJ | Robbie Whelan、Amrith Ramkumar | How Jensen Huang's Affair Spiraled Into a National Security Nightmare | [link](https://www.wsj.com/tech/ai/how-jensen-huangs-affair-spiraled-into-a-national-security-nightmare-d9b43304) | n | [post](https://www.patreon.com/u80682909/posts/huang-ren-xun-de-174932896) |
| 2026-11-05 | 藍色海嘯 |  |  |  | not found | n | [post](https://www.patreon.com/u80682909/posts/lan-se-hai-xiao-174436215) |
| 2026-11-03 | 中期選舉：藍色浪潮、參議院爭奪戰與不擇手段的競選 | RealClearPolitics |  | The Midterms: A Blue Wave, a Senate Fight and a Campaign Without Rules | [link](https://www.realclearpolitics.com/articles/2026/11/03/the_midterms_a_blue_wave_a_senate_fight_and_a_campaign_without_rules_154646.html) | n | [post](https://www.patreon.com/u80682909/posts/zhong-qi-xuan-ju-174265504) |
### 2026-10

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2026-10-29 | 《華爾街日報》：博索納羅如何逃離巴西：誘餌車隊、私人飛機與白宮盟友 | WSJ | Vera Bergengruen, Samantha Pearson, Ryan Dubé and Philip Wegmann | How Bolsonaro Fled Brazil: Decoys, a Private Jet and a Friend in the White House | [link](https://www.wsj.com/world/americas/how-bolsonaro-fled-brazil-decoys-a-private-jet-and-a-friend-in-the-white-house-a752b829) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-bo-173799711) |
| 2026-10-28 | 《紐約時報》驚天爆料：民主黨秘密操縱阿拉斯加州選舉候選人名單的內幕 | NYT |  | Inside Democrats' Secret Effort to Stack Alaska's Ballot | [link](https://www.nytimes.com/2026/10/28/us/politics/alaska-dan-sullivan-conspiracy-peltola.html) | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-173718403) |
| 2026-10-27 | 大衛·薩巴蒂尼遭性騷擾指控後失去一切，如今獲判600萬美元賠償 | Free Press |  | David Sabatini Lost Everything After Being Accused of Sexual Harassment. He Just Won $6 Million. | [link](https://www.thefp.com/p/david-sabatini-lost-everything-then-he-won) | n | [post](https://www.patreon.com/u80682909/posts/da-wei-sa-ba-di-173523130) |
| 2026-10-25 | 加州擬議中的億萬富豪稅如何成為民主黨的一場「混亂鬧劇」 | WSJ |  | How the Proposed California Billionaire Tax Became a ‘Hot Mess’ for Democrats | [link](https://www.wsj.com/politics/california-billionaire-tax-democratic-party-f4729c1d) | n | [post](https://www.patreon.com/u80682909/posts/jia-zhou-ni-yi-173416730) |
| 2026-10-25 | 革命來到阿爾巴尼亞 | UnHerd |  | The revolution arrives in Albania | [link](https://unherd.com/2026/10/the-revolution-arrives-in-albania/) | n | [post](https://www.patreon.com/u80682909/posts/ge-ming-lai-dao-173331598) |
| 2026-10-25 | 司法部要求隔離「非公民」選票 加州選務官員感到困惑與不安 | AP |  | California election officials rattled by DOJ demand to sequester ballots within 48 hours | [link](https://apnews.com/article/california-elections-voter-fraud-noncitizen-voting-trump-c0d91dbb27593bbc29b65cda1a80ee5e) | n | [post](https://www.patreon.com/u80682909/posts/si-fa-bu-yao-qiu-173331294) |
| 2026-10-20 | 深層次的中期選舉 | American Greatness | Victor Davis Hanson | The Deep Midterms | [link](https://amgreatness.com/2026/10/20/the-deep-midterms/) | n | [post](https://www.patreon.com/u80682909/posts/shen-ceng-ci-de-172917625) |
| 2026-10-20 | 史密森尼學會參觀人數持續下降 | City Journal | Jeffrey H. Anderson | The Smithsonian’s Dwindling Attendance | [link](https://www.city-journal.org/article/smithsonian-museums-national-museum-of-american-history-attendance) | n | [post](https://www.patreon.com/u80682909/posts/shi-mi-sen-ni-xu-172873252) |
| 2026-10-17 | 《華爾街日報》：福利國家正在壓垮英國 | WSJ | Max Colchester and David Luhnow | The Welfare State Is Crushing Britain | [link](https://www.wsj.com/world/uk/united-kingdom-welfare-disability-payouts-737d77a0) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-fu-172602275) |
| 2026-10-13 | 華爾街日報：中國經濟走弱 正在造就失落的一代 | WSJ | Hannah Miao | China’s Weakening Economy Is Creating a Lost Generation | [link](https://www.wsj.com/world/china-economy-gen-z-f9058941) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ji-172215046) |
| 2026-10-11 | 《經濟學人》：啟發馬斯克奔向火星的人 | Economist | Jacob Mikanowski | The man who inspired Elon Musk to shoot for Mars | [link](https://www.economist.com/interactive/1843/2026/10/09/the-man-who-inspired-elon-musk-to-shoot-for-mars) | n | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-172030048) |
| 2026-10-04 | 校園強姦迷思 |  |  |  | not found | n | [post](https://www.patreon.com/u80682909/posts/xiao-yuan-qiang-171393898) |
| 2026-10-04 | 康奈爾大學前學生指控遭兄弟會成員輪姦案披露更多細節 |  |  |  | not found | n | [post](https://www.patreon.com/u80682909/posts/kang-nai-er-da-171393020) |
### 2026-09

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2026-09-27 | 白宮從習近平訪問中得到了什麼 |  |  |  | not found | n | [post](https://www.patreon.com/u80682909/posts/bai-gong-cong-xi-170701502) |
| 2026-09-21 | 《紐約時報》轟動文章：為每一個黑人孩子而戰，我是否背叛了自己的孩子？ | NYT | Nikole Hannah-Jones | In Fighting for Every Black Child, Did I Betray My Own? | [link](https://www.nytimes.com/2026/09/20/magazine/ny-public-schools-black-students-segregation.html) | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-170216263) |
| 2026-09-18 | 關於伊斯蘭、歐洲以及我們所面臨危險的謊言 | Free Press | Ayaan Hirsi Ali | The Lie About Islam, Europe, and the Dangers We Face | [link](https://www.thefp.com/p/ayaan-hirsi-ali-the-lie-about-islam) | n | [post](https://www.patreon.com/u80682909/posts/guan-yu-yi-si-ou-169898283) |
| 2026-09-17 | 中國駭客公司如何利用AI大幅提升網路間諜能力 | WSJ | Josh Chin、Gabriele Steinhauser、Tripti Lahiri | How a Chinese Hacking Firm Tapped AI to Supercharge Cyber-Spying | [link](https://www.wsj.com/tech/how-a-chinese-hacking-firm-tapped-ai-to-supercharge-cyber-spying-b577c846) | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-hai-ke-169793590) |
| 2026-09-15 | 扎克伯格的帝國：深入歷史上最大非領土帝國的核心 |  | 傑里米·斯特恩 | A journey to the heart of history’s largest nonterritorial empire | [link](https://colossus.com/article/mark-zuckerberg-profile/) | y | [post](https://www.patreon.com/u80682909/posts/zha-ke-bo-ge-de-169630469) |
| 2026-09-10 | 穆罕默德·阿塔試圖告訴我們什麼 |  |  | What Mohamed Atta Was Trying to Tell Us | [link](https://www.tabletmag.com/sections/news/articles/mohamed-atta-25-years-911) | y | [post](https://www.patreon.com/u80682909/posts/mu-han-mo-de-ta-169139421) |
| 2026-09-09 | 外交事務雜志：蓋達組織如何走向終結 | Foreign Affairs |  | How al-Qaeda Ended | [link](https://www.foreignaffairs.com/united-states/how-al-qaeda-ended) | y | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-169055695) |
| 2026-09-07 | 自動化我們全部生活的萬億美元競賽 | WSJ | 凱特·克拉克（Kate Clark） | The Trillion Dollar Race to Automate Our Entire Lives | [link](https://www.wsj.com/tech/ai/claude-code-cursor-codex-vibe-coding-52750531?twclid=2tzkdzz17z3wto2de7s9986x1) | y | [post](https://www.patreon.com/u80682909/posts/zi-dong-hua-wo-168863918) |
| 2026-09-02 | 你能花錢擺脫孤獨嗎？ |  | 艾莉·沃爾普（Allie Volpe） | Can you spend your way out of loneliness? | [link](https://www.vox.com/the-highlight/499619/loneliness-big-business-startups-apps-camp) | y | [post](https://www.patreon.com/u80682909/posts/ni-neng-hua-qian-168395873) |
| 2026-09-01 | 進步的倒退與新中世紀主義 |  | 維克多·戴維斯·漢森（Victor Davis Hanson） | Progressive Regression and the New Medievalism | [link](https://amgreatness.com/2026/09/01/progressive-regression-and-the-new-medievalism/) | y | [post](https://www.patreon.com/u80682909/posts/jin-bu-de-dao-yu-168367737) |
| 2026-09-01 | Foreign Affairs: 外太空的火藥桶 | Foreign Affairs |  | The Powder Keg in Outer Space | [link](https://www.foreignaffairs.com/united-states/powder-keg-outer-space) | y | [post](https://www.patreon.com/u80682909/posts/foreign-affairs-168302902) |
### 2026-08

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2026-08-26 | 1945年8月的原子彈是「惡魔的產物」嗎？ |  | 維克托·戴維斯·漢森 | Were the Bombs of August 1945 ‘Demonic’? | [link](https://amgreatness.com/2026/08/25/were-the-bombs-of-august-1945-demonic/) | y | [post](https://www.patreon.com/u80682909/posts/1945nian-8yue-de-167748663) |
| 2026-08-24 | Dr. Guy Millière：歐洲的迅速衰落 |  |  | Europe in Free Fall | [link](https://www.state.gov/releases/office-of-the-spokesperson/2026/02/secretary-of-state-marco-rubio-at-the-munich-security-conference) | y | [post](https://www.patreon.com/u80682909/posts/dr-guy-milliere-167600792) |
| 2026-08-23 | MAGA、DSA與沒有競爭的政治 |  | 凱瑟琳·格爾 | MAGA, the DSA and the Politics of No Competition | [link](https://www.dsausa.org/blog/want_to_elect_socialists_run_them_in_democratic_primaries/) | y | [post](https://www.patreon.com/u80682909/posts/maga-dsayu-mei-167464936) |
| 2026-08-21 | 假新聞，第二篇：以造假為樂 |  |  | Fake News, Part II: Faking for Fun | [link](https://www.realclearpolitics.com/articles/2026/08/19/fake_news_part_ii_faking_for_fun_154424.html) | y | [post](https://www.patreon.com/u80682909/posts/jia-xin-wen-di-167298822) |
| 2026-08-20 | 假新聞，第一部分：悠久的歷史 |  |  | Fake News, Part I: The Long History | [link](https://www.realclearpolitics.com/articles/2026/08/17/fake_news_part_i_the_long_history_154415.html) | y | [post](https://www.patreon.com/u80682909/posts/jia-xin-wen-di-167210591) |
| 2026-08-18 | 傑森·阿戴的悲劇 | Vogue | Raven Smith | The Tragedy of Jason Arday | [link](https://www.vogue.com/article/the-tragedy-of-jason-arday) | n | [post](https://www.patreon.com/u80682909/posts/jie-sen-dai-de-167051852) |
| 2026-08-17 | 《外交事務》：將中國拒之門外的代價 | Foreign Affairs |  | The Cost of Keeping China Out | [link](https://www.foreignaffairs.com/united-states/cost-keeping-china-out) | y | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-166931806) |
| 2026-08-16 | 美國右翼的下一步 |  | 約翰·J·沃特斯 | The Next American Right | [link](https://www.realclearhistory.com/articles/2026/08/14/the_next_american_right_1200110.html) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-you-yi-166846127) |
| 2026-08-15 | 《經濟學人》：餐飲業正變得面目全非 | Economist |  | The restaurant business is changing beyond recognition | [link](https://www.economist.com/international/2026/07/30/the-restaurant-business-is-changing-beyond-recognition) | y | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-166790001) |
| 2026-08-12 | RealClearInvestigations：哈馬斯對以色列的襲擊如何改變美國政治 | RealClearInvestigations |  | How Hamas’ Attack on Israel Is Transforming American Politics | [link](https://www.realclearinvestigations.com/articles/2026/08/11/how_hamas_attack_on_israel_is_transforming_american_politics_1199748.html) | y | [post](https://www.patreon.com/u80682909/posts/realclearinvesti-166511868) |
| 2026-08-11 | 第五權力 ：美國大學究竟怎麼了？ |  |  | The Fifth Estate | [link](https://www.thenation.com/article/society/american-university-crisis-bollinger/) | y | [post](https://www.patreon.com/u80682909/posts/di-wu-quan-li-da-166425956) |
| 2026-08-10 | 虎媽的失敗 |  |  |  | [link](https://amgreatness.com/2026/08/10/the-failure-of-the-tiger-mom/) | y | [post](https://www.patreon.com/u80682909/posts/hu-ma-de-shi-bai-166307895) |
| 2026-08-09 | 川普對華政策：避免根本性災難 |  | Francis P. Sempa | Avoiding the ‘Guns of August’ 2026 | [link](https://www.cfr.org/event/conversation-elbridge-colby) | y | [post](https://www.patreon.com/u80682909/posts/chuan-pu-dui-hua-166243180) |
| 2026-08-09 | Politico：五角大樓政策主管想去北京，卻一直拿不到邀請 | Politico | 費利姆・凱恩、傑克・德奇 | Pentagon policy chief can’t get invited to Beijing | [link](https://www.politico.com/news/2026/08/06/china-pentagon-colby-dissed-01025966?nname=politico-toplines&nid=0000018f-3124-de07-a98f-3be4d1400000&nrid=0533b0bc-7850-4d0f-8cfa-fc284e61dcc8) | y | [post](https://www.patreon.com/u80682909/posts/politico-wu-jiao-166204951) |
| 2026-08-09 | 「共產主義者」已經不再是罵人的稱呼了嗎？ |  |  | Is ‘Communist’ No Longer a Slur? | [link](https://amgreatness.com/2026/08/04/is-communist-no-longer-a-slur/) | y | [post](https://www.patreon.com/u80682909/posts/gong-chan-zhu-yi-166201513) |
| 2026-08-05 | 民調專家：如何看待這次密西根州選舉 |  |  |  | not found | n | [post](https://www.patreon.com/u80682909/posts/min-diao-zhuan-165831150) |
| 2026-08-04 | 《泰晤士報》：劍橋大學年輕黑人教授抄襲與作假風波 | The Times |  |  | not found | n | [post](https://www.patreon.com/u80682909/posts/tai-wu-shi-bao-165781161) |
| 2026-08-04 | 《華盛頓郵報》：民主社會主義者進入白宮？ 行動者正追求更大的目標 | Washington Post |  | A democratic socialist in the White House? Activists are thinking big. | [link](https://www.washingtonpost.com/politics/2026/08/02/democratic-socialists-are-already-eyeing-2028-with-aoc-mind/) | y | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-yi-165735771) |
| 2026-08-04 | Douglas Murray: 歐洲無邊界的夢想演變為噩夢 |  |  | Douglas Murray: Europe’s Borderless Dream Becomes a Nightmare | [link](https://www.thefp.com/p/douglas-murray-europes-borderless?utm_campaign=realclearpolitics) | y | [post](https://www.patreon.com/u80682909/posts/douglas-murray-e-165735502) |
| 2026-08-04 | 《華爾街日報》評論：財富簡史 | WSJ |  | A Brief History of Wealth Creation | [link](https://www.wsj.com/opinion/a-brief-history-of-wealth-creation-32bd917a?st=MCTTT4) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-fu-165735305) |
### 2026-07

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2026-07-31 | 《外交事務》：亞洲如何應對“美國優先” | Foreign Affairs |  | How Asia Learned to Live With “America First” | [link](https://www.foreignaffairs.com/united-states/how-asia-learned-live-america-first) | y | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-165426150) |
| 2026-07-30 | 民主社會主義酒吧女競選威斯康辛州州長，讓民主黨建制派感到不安 |  |  | A Democratic Socialist Bartender Rattles Party Elite in Run for Wisconsin Governor | [link](https://www.wsj.com/politics/elections/a-democratic-socialist-bartender-rattles-party-elite-in-run-for-wisconsin-governor-3fe159c0?mod=hp_lead_pos9) | y | [post](https://www.patreon.com/u80682909/posts/min-zhu-she-hui-165314599) |
| 2026-07-30 | Victor Davis Hanson評福奇: 爬得越高，摔得越重…… |  |  |  | [link](https://x.com/VDHanson/status/2082825371544944867) | y | [post](https://www.patreon.com/u80682909/posts/victor-davis-fu-165314286) |
| 2026-07-27 | Rand Paul 辦公室公佈的福奇日記鏈接 |  |  |  | [link](https://www.paul.senate.gov/wp-content/uploads/2026/07/2026.07.24_Tonys-Diary-Package.pdf) | y | [post](https://www.patreon.com/u80682909/posts/rand-paul-ban-bu-165036373) |
| 2026-07-27 | 《紐約郵報》：福奇日記揭示他是個自戀狂 | NY Post | Miranda Devine | Miranda Devine: Anthony Fauci was the ‘big head’ of COVID response | [link](https://nypost.com/2026/07/26/opinion/miranda-devine-anthony-fauci-was-the-big-head-of-covid-response/) | y | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-165036249) |
| 2026-07-27 | 猶太歷史學家：以色列不需要朋友 |  |  | Israel doesn't need friends. Foreign threats breed self-sufficiency | [link](https://unherd.com/2026/07/israel-doesnt-need-friends/?edition=us) | y | [post](https://www.patreon.com/u80682909/posts/you-tai-li-shi-164983441) |
| 2026-07-26 | 《華盛頓郵報》：拜登的世界越來越小 | Washington Post |  | The shrinking world of former president Joe Biden | [link](https://www.washingtonpost.com/politics/2026/07/26/illness-has-transformed-biden-post-presidential-life/) | y | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-de-164935936) |
| 2026-07-26 | 《紐約時報》：民主黨的財務危機 | NYT |  | Inside the Phone-Throwing Drama at the Troubled, Broke Democratic Party | [link](https://www.nytimes.com/2026/07/26/us/politics/ken-martin-dnc-democrats.html) | y | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-164885533) |
| 2026-07-24 | 經濟學人：你應該害怕伊隆·馬斯克嗎？ | Economist |  | Should you be afraid of Elon Musk? | [link](https://www.economist.com/leaders/2026/07/23/should-you-be-afraid-of-elon-musk) | y | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-164727424) |
| 2026-07-24 | 這真的是我們想要的未來嗎？ |  | Ned Ryun | Is This the Future We Really Want? | [link](https://www.realclearpolitics.com/articles/2026/07/24/dystopian_progressive_future_cloaked_in_bro_tech_speak_154367.html) | y | [post](https://www.patreon.com/u80682909/posts/zhe-zhen-de-shi-164725525) |
| 2026-07-23 | Victor Davis Hanson: 左翼尋找白人工人階級選民的「獨角獸」 |  |  | The Left-Wing Unicorn Hunt for the White Male Working-Class Voter | [link](https://amgreatness.com/2026/07/21/the-left-wing-unicorn-hunt-for-the-white-male-working-class-voter/) | y | [post](https://www.patreon.com/u80682909/posts/victor-davis-zuo-164630938) |
| 2026-07-22 | 《外交事務》雜志：中國人工智能的發展會帶來網絡危機 | Foreign Affairs |  | When China Gets Its Own Mythos | [link](http://foreignaffairs.com/china/when-china-gets-its-own-mythos) | y | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-164596485) |
| 2026-07-21 | 美國華人大麻農場，中共控制？ |  |  | EXCLUSIVE: CCP Intel-Associated Official Converted Taxpayer-Funded Facility By US Military Bases Into Massive Illegal Weed Grow | [link](https://dailycaller.com/2026/07/20/ccp-intel-associated-official-illegal-weed-near-grow-military-bases/?utm_campaign=july21morningnote&utm_medium=email&utm_source=iterable&utm_content=morningnote) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-hua-ren-164491697) |
| 2026-07-20 | 經濟學人報道：中國新一代神秘富豪 | Economist |  | China’s mysterious new billionaires are conquering the world | [link](https://www.economist.com/business/2026/07/19/chinas-mysterious-new-billionaires-are-conquering-the-world) | y | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-164402412) |
| 2026-07-19 | 《新聞周刊》評論：川普是世界杯最大贏家 | Newsweek |  | How Donald Trump Won the World Cup | [link](https://www.newsweek.com/how-donald-trump-won-the-fifa-world-cup-2026-12212707) | y | [post](https://www.patreon.com/u80682909/posts/xin-wen-zhou-kan-164295720) |
| 2026-07-19 | 數據中心之戰，是人工智能關鍵競爭中的一個戰場 |  | Michael M. Rosen | War on data centers a front in vital fight for AI | [link](https://www.washingtonexaminer.com/premium/4648913/unlikely-coalition-campaign-against-data-centers/) | y | [post](https://www.patreon.com/u80682909/posts/shu-ju-zhong-xin-164256312) |
| 2026-07-14 | 世界已經重塑 |  |  | The World Made Anew | [link](https://amgreatness.com/2026/07/14/the-world-made-anew/) | y | [post](https://www.patreon.com/u80682909/posts/shi-jie-yi-jing-163854957) |
| 2026-07-14 | 《纽约时报》独家内幕报道：以色列的伊朗政权更迭计划 | NYT |  |  | [link](https://cn.nytimes.com/world/20260520/iran-israel-us-leader-ahmadinejad/) | y | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-163797909) |
| 2026-07-14 | 川普外交政策的五大支柱 |  |  | Five Pillars of Trump’s Foreign Policy | [link](https://www.realclearworld.com/articles/2026/07/12/five_pillars_of_trumps_foreign_policy_1193917.html) | y | [post](https://www.patreon.com/u80682909/posts/chuan-pu-wai-ce-163787954) |
| 2026-07-12 | 加德·薩阿德談「自殺式同情」與西方的衰落 | WSJ |  | Gad Saad on Suicidal Empathy and Western Decline | [link](https://www.wsj.com/opinion/gad-saad-on-suicidal-empathy-and-western-decline-cdae269f?st=xj8LB1) | y | [post](https://www.patreon.com/u80682909/posts/jia-de-sa-de-tan-163603823) |
| 2026-07-09 | 法蘭西的緩慢崩塌 |  |  | The slow-motion collapse of a great nation. | [link](https://americanmind.org/salvo/frances-long-slide/) | y | [post](https://www.patreon.com/u80682909/posts/fa-lan-xi-de-man-163394122) |
| 2026-07-09 | 我們到底是怎麼得到格雷厄姆·普拉特納的？ 答案本身就是問題。 |  |  | How Did We Get Graham Platner, Anyway? The Answer Is the Problem. | [link](https://www.yahoo.com/news/politics/articles/did-graham-platner-anyway-answer-213149185.html) | y | [post](https://www.patreon.com/u80682909/posts/wo-men-dao-di-mo-163393286) |
| 2026-07-09 | 中國軍力的海市蜃樓——恐慌既誤導，也適得其反 |  |  | The Mirage of China’s Military Edge | [link](https://www.foreignaffairs.com/china/mirage-chinas-military-edge-dennis-blair) | y | [post](https://www.patreon.com/u80682909/posts/zhong-guo-jun-li-163348129) |
### 2026-06

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2026-06-25 | 書評：民族國家之後是什麼？ |  | Graham McAleer | What Comes After the Nation-State? | [link](https://lawliberty.org/book-review/what-comes-after-the-nation-state/) | y | [post](https://www.patreon.com/u80682909/posts/shu-ping-min-zu-162050011) |
| 2026-06-22 | American Greatness: 如今已無英格蘭？ | American Greatness |  | “Is There No England Now?” | [link](https://amgreatness.com/2026/06/22/is-there-no-england-now/) | y | [post](https://www.patreon.com/u80682909/posts/american-ru-jin-161767921) |
| 2026-06-16 | 川普在伊朗政策上要比肩俾斯麥 |  |  | In the Iran War, Trump’s Role Model Should Be Bismarck by Francis P. Sempa | [link](https://spectator.org/in-the-iran-war-trumps-role-model-should-be-bismarck/) | y | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zai-yi-161251223) |
| 2026-06-16 | 《華爾街日報》：美國和伊朗官方如何對民衆解釋協議 | WSJ |  | What Iran and the U.S. Are Saying About Their Deal By Benoit Faucon | [link](https://www.wsj.com/world/middle-east/what-iran-and-the-u-s-are-saying-about-their-deal-f7796213) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-he-161240630) |
| 2026-06-14 | Asia Times: 沒有實現的中國崩潰預言 | Asia Times |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/asia-times-mei-161056237) |
| 2026-06-10 | 加州選舉政治如何葬送了Pratt |  |  | How the Machine Buried Spencer Pratt | [link](https://x.com/AmericanDebunk/status/2061152721751658526) | y | [post](https://www.patreon.com/u80682909/posts/jia-zhou-xuan-ju-160721073) |
| 2026-06-10 | 經濟學人：印度人口出生率暴跌 | Economist |  | India’s surprise baby bust is a warning to the world | [link](https://www.economist.com/leaders/2026/06/04/indias-surprise-baby-bust-is-a-warning-to-the-world?itm_source=parsely-api) | y | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-160713465) |
| 2026-06-08 | 《經濟學人》：中國創造力高與經濟低迷的悖論 | Economist |  | China is innovative. Its economy is a mess. Which will win out? | [link](https://www.economist.com/finance-and-economics/2026/06/08/china-is-innovative-its-economy-is-a-mess-which-will-win-out) | y | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-160582018) |
| 2026-06-08 | 美中冷和平框架 |  | Hilton L. Root | The Framework for a Disciplined U.S.-China Rivalry | [link](https://www.realclearworld.com/articles/2026/06/06/the_framework_for_a_disciplined_us-china_rivalry_1187140.html) | y | [post](https://www.patreon.com/u80682909/posts/mei-zhong-leng-160510424) |
| 2026-06-07 | Spiked: 年輕一代的反叛 |  |  | Gen Z in revolt | [link](https://www.spiked-online.com/2026/06/07/gen-z-in-revolt/) | y | [post](https://www.patreon.com/u80682909/posts/spiked-nian-qing-160416439) |
| 2026-06-05 | Unherd雜志：英國工黨衰落的歷史 |  |  | How Reform ate Labour's lunch Farage has charmed the working man | [link](https://unherd.com/2026/06/how-reform-ate-labours-lunch/?edition=us) | y | [post](https://www.patreon.com/u80682909/posts/unherdza-zhi-guo-160239520) |
| 2026-06-04 | 《經濟學人》：如何對付新生代社會主義者 | Economist |  | How to fight back against Gen-Z socialism | [link](https://www.economist.com/leaders/2026/06/04/how-to-fight-back-against-gen-z-socialism) | y | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-160192604) |
| 2026-06-03 | 中國嘗試利用人工智能預測異見傾向 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-chang-160087430) |
| 2026-06-02 | 美國的雅各賓派 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-ya-ge-159990320) |
### 2026-05

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2026-05-27 | 中國太陽能版產業的危機 |  |  | China’s world-beating solar industry is in turmoil | [link](https://www.economist.com/china/2026/05/26/chinas-world-beating-solar-industry-is-in-turmoil) | y | [post](https://www.patreon.com/u80682909/posts/zhong-guo-tai-ye-159372817) |
| 2026-05-25 | 蠢貨在統治英國，但福利才是問題 |  |  | Yes, Britain today is governed by idiots, but that is not the sole reason it is in trouble | [link](https://brusselssignal.eu/2026/05/yes-britain-today-is-governed-by-idiots-but-that-is-not-the-sole-reason-it-is-in-trouble/) | y | [post](https://www.patreon.com/u80682909/posts/chun-huo-zai-zhi-159240682) |
| 2026-05-25 | 經濟學人：美國人傾向開加盟店致富 | Economist |  | Franchising has quietly made countless Americans rich | [link](https://www.economist.com/business/2026/05/24/franchising-has-quietly-made-countless-americans-rich) | y | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-159202444) |
| 2026-05-24 | 美國試圖更多控制格陵蘭 |  |  | Greenland now: US control or not? | [link](https://brusselssignal.eu/2026/05/greenland-now-us-control-or-not/) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-shi-tu-159149138) |
| 2026-05-22 | 民主黨全國委員會主席肯·馬丁關於民主黨2024年選後檢討報告的聲明 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-guo-158953418) |
| 2026-05-21 | 「修昔底德陷阱」的謬誤 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xiu-xi-di-de-de-158905711) |
| 2026-05-20 | 美國起訴古巴前領導人勞爾·卡斯特羅 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-qi-su-gu-158827255) |
| 2026-05-18 | 英語國家的人最悲傷 |  | Arthur Brooks | Arthur Brooks: The Saddest Countries All Speak English | [link](https://www.thefp.com/p/arthur-brooks-the-saddest-countries-all-speak-english?utm_campaign=realclearpolitics) | y | [post](https://www.patreon.com/u80682909/posts/ying-yu-guo-jia-158640369) |
| 2026-05-18 | 歐盟的洗腦教育 |  |  | the classroom as psychological vaccination site: The EU’s war on ‘wrongthink’ | [link](https://brusselssignal.eu/2026/05/part-ii-what-commission-says-pupils-must-not-question-established-authority/) | y | [post](https://www.patreon.com/u80682909/posts/ou-meng-de-xi-yu-158586274) |
| 2026-05-14 | 英國的法拉奇如何突破反建制派的困境 |  |  | How Farage made it through the danger zone | [link](https://brusselssignal.eu/2026/05/how-farage-made-it-through-the-danger-zone/) | y | [post](https://www.patreon.com/u80682909/posts/ying-guo-de-fa-158254126) |
| 2026-05-12 | 誰更需要誰？ 川普、習近平與中國強大的幻象 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/shui-geng-xu-yao-158061118) |
| 2026-05-08 | 調查報告：俄亥俄州哥倫布市移民社區福利詐騙每年十億美元 |  |  | 2022年12月，Acheampong又註冊成立Little Stars of America Learning Center LLC，其地址同樣登記在上述非洲食品市場。 |  | y | [post](https://www.patreon.com/u80682909/posts/diao-cha-bao-gao-157719178) |
| 2026-05-06 | 隔壁的陌生人 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/ge-bi-de-mo-ren-157540562) |
| 2026-05-05 | 切爾諾貝利並非核災難，而是共產黨的災難 |  |  | Chernobyl Wasn't a Nuclear Disaster—It Was a Communist Disaster | [link](https://reason.com/2026/04/26/chernobyl-was-a-communist-disaster-not-a-nuclear-one/) | y | [post](https://www.patreon.com/u80682909/posts/qie-er-nuo-bei-157441058) |
| 2026-05-05 | 《紐約時報》的拿鐵邏輯與社會崩解 | NYT | Heather Mac Donald | The New York Times’s Latte Logic of Social Collapse | [link](https://www.city-journal.org/person/heather-mac-donald) | y | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-157432459) |
| 2026-05-04 | 從DEI到機會平等——川普政府的政策 |  |  | From DEI to Equal Protection: A New Direction in Civil Rights Policy | [link](https://www.realclearpolitics.com/articles/2026/05/04/from_dei_to_equal_protection_a_new_direction_in_civil_rights_policy.html) | y | [post](https://www.patreon.com/u80682909/posts/cong-deidao-ji-157372098) |
| 2026-05-03 | 在預測市場中，為什麼幾乎所有人都會輸——只有少數「鯊魚」例外 |  | Neil Mehta | Why Almost Everyone Loses—Except a Few Sharks—on Prediction Markets | [link](https://www.wsj.com/finance/investing/polymarket-kalshi-betting-profits-prediction-markets-eb23ac11?mod=hp_lead_pos7) | y | [post](https://www.patreon.com/u80682909/posts/zai-yu-ce-shi-mo-157297866) |
| 2026-05-02 | 宴會與墨西哥捲餅——對美國政治暴力的反思 |  | 本傑明·布拉多克 | The Banquet and the Burrito | [link](https://im1776.com/2026/04/29/the-banquet-and-the-burrito/) | y | [post](https://www.patreon.com/u80682909/posts/yan-hui-yu-mo-xi-157167716) |
### 2026-04

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2026-04-27 | 川普如何發動一代以來最激進的地緣政治戰術（附英文原文） |  | Christopher J. Little | Power Play | [link](https://www.realcleardefense.com/articles/2026/04/27/power_play_1179074.html) | y | [post](https://www.patreon.com/u80682909/posts/chuan-pu-ru-he-156675168) |
| 2026-04-15 | Cato：川普削減合法移民的幅度超過非法移民 | Cato | David J. Bier | Trump Has Cut Legal Immigration More Than Illegal Immigration | [link](https://www.cato.org/blog/trump-has-cut-legal-immigration-more-illegal-immigration) | y | [post](https://www.patreon.com/u80682909/posts/cato-chuan-pu-he-155724048) |
| 2026-04-15 | 華爾街日報：香港如何助推伊朗巨額隱秘資金流轉 | WSJ |  | How Hong Kong Helps the Flow of Iran’s Hidden Billions | [link](https://cn.wsj.com/articles/WP-WSJS-0003429374) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ru-155683710) |
| 2026-04-13 | 幽靈基本盤（强力推薦） |  |  | The Phantom Base | [link](https://www.justice.gov/opa/media/1407001/dl) | y | [post](https://www.patreon.com/u80682909/posts/you-ling-ji-ben-155518305) |
| 2026-04-13 | 伊隆・馬斯克的 Starship Heavy 可能徹底改變戰爭模式 |  | Michael Hochberg | Elon Musk’s Starship Heavy Could Revolutionize Warfare | [link](https://www.wsj.com/opinion/elon-musks-starship-heavy-could-revolutionize-warfare-04930487?st=eX5f58) | y | [post](https://www.patreon.com/u80682909/posts/yi-long-ma-si-ke-155511358) |
| 2026-04-09 | 書摘：《信息國家：全面控制時代的政治》 |  | 雅各·西格爾 | Book Excerpt: The Information State - Politics in the Age of Total Control | [link](https://www.realclearinvestigations.com/articles/2026/03/27/book_excerpt_the_information_state_-_politics_in_the_age_of_total_control_1172464.html) | y | [post](https://www.patreon.com/u80682909/posts/shu-zhai-xin-xi-155176944) |
### 2026-03

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2026-03-31 | 伊朗在中俄協助下對美國和以色列展開信息戰 | NYT |  |  | [link](https://www.nytimes.com/2026/03/28/business/iran-propaganda-war-ai.html) | y | [post](https://www.patreon.com/u80682909/posts/yi-lang-zai-e-he-154403048) |
| 2026-03-16 | 華盛頓時報：萬斯與盧比奧之間 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-si-153212422) |
| 2026-03-05 | 美國國土安全部長被免職詳情 |  |  | Trump Ousts Kristi Noem From DHS | [link](https://www.wsj.com/politics/policy/trump-dhs-kristi-noem-markwayne-mullin-85815862?mod=WSJ_home_mediumtopper_pos_1) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-tu-152346046) |
| 2026-03-05 | 《華爾街日報》：以色列打擊伊朗警察機構 | WSJ |  | Israel Is Blowing Up Iran’s Police State to Clear the Way for a Revolt | [link](https://www.wsj.com/world/middle-east/israel-is-blowing-up-irans-police-state-to-clear-the-way-for-a-revolt-1015b37e?mod=WSJ_home_supertoppermiddle_pos_1) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-yi-152309466) |
### 2026-02

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2026-02-23 | 幣安解僱舉報 10 億美元轉移至受制裁伊朗實體的員工 |  |  | Binance Fired Staff Who Flagged $1 Billion Moving to Sanctioned Iran Entities | [link](https://www.wsj.com/finance/currencies/binance-iran-sanctions-financing-staff-b1648133?mod=hp_lead_pos7) | y | [post](https://www.patreon.com/u80682909/posts/bi-jie-gu-ju-bao-151514204) |
| 2026-02-22 | 西方的夢幻宮殿：舊秩序為何一去不返 |  |  | The Dream Palace of the West | [link](https://www.foreignaffairs.com/united-states/dream-palace-west) | y | [post](https://www.patreon.com/u80682909/posts/xi-fang-de-meng-151431034) |
| 2026-02-19 | 經濟學家：金融業是騙局——《紐約時報》文章，中英文 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-jia-151199136) |
| 2026-02-13 | 黎智英案會如何進展（中文、粵語、英文原文） |  |  | Claire relates that her father treats his imprisonment as a kind of spiritual retreat. She writes: | [link](https://www.realclearpolitics.com/articles/2026/02/12/whats_next_for_jimmy_lai_153829.html) | y | [post](https://www.patreon.com/u80682909/posts/li-zhi-ying-hui-150656749) |
| 2026-02-12 | 從格陵蘭到毛里求斯：“非殖民化”的終結 |  |  |  | [link](https://www.compactmag.com/article/from-greenland-to-mauritius-decolonization-is-over/) | y | [post](https://www.patreon.com/u80682909/posts/cong-ge-ling-lan-150579420) |
| 2026-02-10 | 變性複合工業體的垮臺 |  |  | The Transgender Industrial Complex Is Collapsing | [link](https://amac.us/newsline/politics/the-transgender-industrial-complex-is-collapsing/) | y | [post](https://www.patreon.com/u80682909/posts/bian-xing-fu-he-150460641) |
| 2026-02-10 | 白宮削減預算大刀闊斧 |  | Kimberley A. Strassel | Vought Bends the Curve | [link](https://www.wsj.com/opinion/vought-bends-the-curve-e09c7f0d?gaa_at=eafs&gaa_n=AWEtsqe3SXUlFGVNjvgnMqkhbavzDRGyyxE7jBjHgm8c1ivU46uwrIwXLBX2plazXYU%3D&gaa_ts=698a9155&gaa_sig=JN6UNckWbaoI8xcnJnYy5omjjnq2m-rvJ1n3orJyJJw2tT8FjFcjjSF7okW4lwHL_zT6JOtF0LTxIpYdWjU3nw%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/bai-gong-xue-yu-150460459) |
| 2026-02-06 | 《紐約雜志》：紐森係咪太早出頭 | New York Magazine |  | Is Gavin Newsom peaking too soon? | [link](https://nymag.com/intelligencer/article/is-gavin-newsom-peaking-too-soon.html) | y | [post](https://www.patreon.com/u80682909/posts/niu-yue-za-zhi-150098349) |
| 2026-02-05 | 華爾街日報：比特幣大跌 | WSJ | Vicky Ge Huang | Bitcoin Booster’s $12 Billion Loss Headlines Crypto’s Worst Day Since 2022 Crash | [link](https://www.wsj.com/finance/currencies/strategy-earnings-fourth-2025-33688dab?mod=hp_lead_pos7) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-bi-150056079) |
| 2026-02-05 | 白宮核心人物：史蒂芬·米勒（簡體中文、繁體粵語、華爾街日報原文） |  |  | How Stephen Miller Stokes Trump’s Boundary-Pushing Impulses | [link](https://www.wsj.com/politics/policy/ice-stephen-miller-pretti-trump-2448e779?mod=hp_lead_pos7) | y | [post](https://www.patreon.com/u80682909/posts/bai-gong-he-xin-150010151) |
### 2025-11

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-11-24 | 從紅衛兵到藍髮女：為何左派要摧毀女人味 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/cong-hong-wei-fa-144340624) |
### 2025-10

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-10-29 | 不幸之輪：受害者、受害意識與加害行為 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/bu-xing-zhi-lun-142336153) |
| 2025-10-27 | 殺戮執照：是甚麼令普通人變成政治暴力的執行者？ |  |  |  | [link](https://www.dailywire.com/news/license-to-kill-what-turns-normal-people-to-political-violence) | y | [post](https://www.patreon.com/u80682909/posts/sha-lu-zhi-zhao-142197095) |
| 2025-10-11 | 《紐約時報》：我們所知道的關於被捕的佛州男子與洛杉磯山火案 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-140977827) |
| 2025-10-11 | 《華爾街日報》：川普顛倒式外交如何帶來重大外交勝利 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-pu-140977689) |
| 2025-10-07 | 伊恩·羅伯茨案件 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-en-luo-bo-ci-140711734) |
| 2025-10-03 | 大政府的殺手 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-zheng-fu-de-140396195) |
### 2025-09

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-09-09 | Meta 與馬克·紮克伯格剛剛成為我們所需要的言論自由捍衛者 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/meta-yu-ma-ke-ke-138498897) |
| 2025-09-05 | 中國秀導彈，川普秀實力：習近平的戰略比不上美國 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-xiu-pu-138202805) |
| 2025-09-05 | 末日人工智慧機器比你想像的更接近現實 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mo-ri-ren-gong-138202480) |
### 2025-08

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-08-26 | 《華盛頓郵報》：川普世界的六大派系 | Washington Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-pu-137408566) |
| 2025-08-22 | 經濟學人文章：香港的法庭大戲 | Economist |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-137132953) |
| 2025-08-22 | 紐約上訴法院推翻了對川普4.54億美元的民事欺詐判決 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shang-su-137088426) |
| 2025-08-22 | 川普並不是在試圖“抹去歷史”——他是在扭轉一種具有破壞性的覺醒接管 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-bing-bu-137088298) |
| 2025-08-21 | 加巴德啟動歷史性情報改革 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jia-ba-de-qi-li-137010490) |
| 2025-08-20 | 馬斯克暫緩組建新政黨計劃 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ma-si-ke-zan-zu-136932556) |
| 2025-08-20 | 成功著裝：澤連斯基穿西裝造訪白宮 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cheng-gong-zhu-136929017) |
| 2025-08-14 | CNN报道：川普誓言要釋放黎智英 | CNN |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cnnbao-dao-chuan-136521804) |
| 2025-08-13 | 深喉與「深層政府」 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shen-hou-yu-shen-136435999) |
| 2025-08-11 | 搖籃減少，拐杖增多：東亞的人口大考 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yao-lan-jian-duo-136271400) |
| 2025-08-07 | 麥肯錫如何失去了鋒芒 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mai-ken-xi-ru-he-135984649) |
| 2025-08-07 | 如果美國打擊印度的石油貿易，中國將從中受益 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ru-guo-mei-guo-135984526) |
| 2025-08-07 | 拜登濫用職權，把聯邦緊急事務管理署變成極左政治機器 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-lan-zhi-135984417) |
| 2025-08-05 | 新披露的備忘錄揭示國土安全部對蒂姆·沃爾茲與中共關係的擔憂 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-pi-lu-de-bei-135818592) |
| 2025-08-01 | 川普如何扼殺了「歐洲夢」 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-ru-he-e-135519894) |
| 2025-08-01 | 川普、習近平和普京根本不把歐盟當作主權國家 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-xi-jin-135519782) |
### 2025-07

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-07-31 | 中國擁有頂尖的人工智慧模型，但在運行方面仍然困難重重 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-yong-135424055) |
| 2025-07-31 | 歐洲向川普大幅屈服的代價 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ou-zhou-xiang-pu-135423838) |
| 2025-07-29 | 吉奧爾賈·梅洛尼是川普時代的「鐵娘子」嗎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ji-ao-er-jia-mei-135275200) |
| 2025-07-28 | 美國太空司令部如何為衛星對衛星作戰做準備 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-tai-kong-135173364) |
| 2025-07-25 | 川普：不會因美聯儲翻新成本爭執而解僱鮑威爾 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-bu-hui-134964525) |
| 2025-07-24 | 位俄羅斯士兵眼中的戰爭 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-e-luo-si-shi-134893887) |
| 2025-07-23 | 川普抨擊奥巴馬並呼籲展開調查 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-peng-ji-134780828) |
| 2025-07-23 | 全球經濟正頂住歷史性關稅上漲的衝擊 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/quan-qiu-jing-ji-134780623) |
| 2025-07-21 | 新書揭露KGB與CIA的弱點 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-shu-jie-lu-134663398) |
| 2025-07-19 | 古巴正處於危機之中——美國有機會採取行動 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gu-ba-zheng-chu-134508313) |
| 2025-07-16 | 短視頻正在「煮熟」我們的腦袋 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/duan-shi-pin-zai-134283453) |
| 2025-07-16 | 日本政治正步入一個混亂的新紀元 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ri-ben-zheng-zhi-134283245) |
| 2025-07-14 | 埃隆·马斯克重返工作岗位，并持续“烧掉”高管 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ai-long-ma-si-ke-134143784) |
| 2025-07-14 | 習近平對「價格戰」開戰——但罪魁禍首往往是他自己的政策 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-jin-ping-dui-134143662) |
| 2025-07-14 | 中美離婚進行時 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-mei-li-hun-134143431) |
| 2025-07-11 | 南華早報獨家消息：習近平正在放權 | SCMP |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/nan-hua-zao-bao-133919705) |
| 2025-07-07 | 伊隆·馬斯克輸給了川普，他還放不下 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-long-ma-si-ke-133578354) |
| 2025-07-07 | 哈佛大學因與川普政府衝突面臨年度十億美元預算缺口 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-da-xue-yin-133578177) |
| 2025-07-01 | 讓對外援助再次偉大 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/rang-dui-wai-zhu-133053775) |
| 2025-07-01 | 參議院共和黨領袖约翰·圖恩如何讓川普的法案脫困 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/can-yi-yuan-gong-133053487) |
### 2025-06

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-06-26 | 不要輕信左派所謂的專家 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-yao-qing-xin-132341111) |
| 2025-06-23 | 習近平繼承的遺產 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-jin-ping-ji-132151876) |
| 2025-06-17 | 全球對華貿易正成為一條單行道 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/quan-qiu-dui-hua-131664413) |
| 2025-06-03 | 喬·拜登是如何把總統職位交給川普的 |  | 傑克·塔珀 & 亞歷克斯·湯普森 2024年大選後的第二天早上，喬·拜登總統起床時堅信自己被冤枉... |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-bai-deng-ru-130600743) |
### 2025-05

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-05-27 | 塔克·卡爾森每日新聞簡報：2025年5月27日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-129995547) |
| 2025-05-23 | 《時代》封面故事：民主黨的重啟 | Time | 夏洛特·奧爾特（Charlotte Alter） 就像很多民主黨人一樣，克裡斯·墨菲（Chris Murphy）最近也在反思。 多年來，這位在桑迪·胡克小學槍擊案發生后不久當選的康涅狄格州參議員，一直是全美最直言不諱的槍支管控宣導者之一。 他曾主張，槍支安全問題如此重要，以... |  |  | n | [post](https://www.patreon.com/u80682909/posts/shi-dai-feng-gu-129684269) |
| 2025-05-21 | 塔克·卡爾森每日新聞簡報：2025年5月21日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-129519780) |
| 2025-05-21 | 華爾街日報評論：如何阻止學生用AI作弊 | WSJ | 約翰·戈耶特 每當我讓大學一年級新生在教室的黑板上演示歐幾里得幾何命題時，我從未預料他們會表現得如何。 他們可能表現出色，也可能失敗，但有一點是肯定的：沒有人作 |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ru-129518683) |
| 2025-05-20 | MAGA智庫為川普2.0配備人馬：美國優先政策研究所 |  | Philip Wegmann 曾被譽為川普卸任期間的“候任白宮”，如今，美國優先政策研究所（AFPI）幾乎已成為另一座白宮園區——預計幾乎一半的川普內閣成員將在本週於華盛頓舉行的AFPI政策高峰會上發表演講。 這份講者名單不僅體現了這家新興智庫的影響力日益上升，也展示了共和... |  |  | n | [post](https://www.patreon.com/u80682909/posts/magazhi-ku-wei-2-129485213) |
| 2025-05-20 | 總統的推手們 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zong-tong-de-tui-129453626) |
| 2025-05-19 | 塔克·卡爾森每日新聞簡報：2025年5月19日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-129340882) |
| 2025-05-19 | 喬·拜登的悲劇 |  | Maureen Dowd 《紐約時報》專欄作家 【編者按】以文風尖酸刻薄著稱的紐約時報專欄作家Maureen Dowd這次將她的筆刀從川普總統轉向了拜登。 在她最新一期的專欄中，她指控拜登傲慢自負，讓一批論諛小人包圍，最後造成了現在的悲劇。 喬拜登的結局令人心碎得難以承受... |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-bai-deng-de-129339975) |
| 2025-05-15 | 歡迎來到后進步主義政治時代 |  | 埃裡克·考夫曼（華爾街日報） 幾十年來，右翼在文化領域幾乎每一場戰鬥中都節節敗退。 但如今，左翼顯然已經走得太遠。 我們是否低估了「川普式顛覆」的影響？ 這是否可以更準確地理解為「去全球化進程」的一部分，就像脫歐所加速的那樣？ “覺醒文化”的衰退不僅僅是某種“氛圍轉變”，而... |  |  | n | [post](https://www.patreon.com/u80682909/posts/huan-ying-lai-bu-129021820) |
| 2025-05-14 | 和平締造者川普（英國觀察家雜志） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/he-ping-di-zao-128970954) |
| 2025-05-13 | 塔克·卡爾森每日新聞簡報：2025年5月13日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-128848498) |
| 2025-05-13 | 中國有兩個面貌，美國必須同時理解這兩個中國 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-you-ge-128846564) |
| 2025-05-12 | 退休成為民主黨人新一輪的反抗 |  | Russell Berman，大西洋月刊 今年早些時候，66歲的加里·彼得斯做出了一個對大多數同齡人來說再普通不過的決定：他要退休。但彼得斯的身份是美國聯邦參議員，因此他宣布不尋求明年第三個任期的消息震驚了政壇。“啊？你還這麼年輕！”密歇根州的民主黨選民這樣對他說。兩週後，... |  |  | n | [post](https://www.patreon.com/u80682909/posts/tui-xiu-cheng-yi-128793405) |
| 2025-05-11 | 美利堅股份有限公司的資產負債表 |  | 金伯莉· A·斯特拉塞爾，《華爾街日報》 即便是最小的企業，也明白資產負債表的重要性：即它擁有什麼，以及它欠了什麼。 令人鼓舞的消息是，共和黨人正在讓聯邦政府重 |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-li-jian-gu-128682639) |
| 2025-05-11 | 美國最危險的依賴（外交事务） |  | 海蒂·克雷博-雷迪克（Heidi Crebo-Rediker） 海蒂·克雷博-雷迪克是美國對外關係委員會格林伯格地緣經濟研究中心高級研究員，曾在奧巴馬政府中擔任 |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zui-wei-128675760) |
| 2025-05-09 | 塔克·卡爾森每日新聞簡報：2025年5月9日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-128531882) |
| 2025-05-09 | 一位美國教宗將嘗試統一分裂的教會 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-wei-mei-guo-128529681) |
| 2025-05-08 | 川普的三步經濟增長計劃 |  | 斯科特·貝森特 讀《華爾街日報》的讀者比任何人都更清楚：在過去四十年中，華爾街取得了歷史性的成功。 自1980年以 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-de-san-128443850) |
| 2025-05-08 | 歐洲在烏克蘭問題上仍然處於沉睡狀態 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ou-zhou-zai-wu-128443690) |
| 2025-05-07 | 中國影響令加州處境危險 |  | 喬爾·科特金（Joel Kotkin） 加州州長辦公室提供的消息顯示，加文·紐森是四年來首位訪問中國的美國州長。 最近曝光的消息指出，加州大學接受了來自與中國共產黨有關聯的組織的大筆捐款——其中包括一項對加州大學伯克利分校與清華大學聯合研究項目高達2.2億美元的投資。 這或... |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-ying-128364610) |
| 2025-05-07 | 眾所皆知，好萊塢已成鬼城 |  | Sasha Stone，影評家 我不敢妄言自己完全瞭解川普提出的、對外國製作的電影徵收100%關稅的計劃將如何運作。 但我知道一件事：不管這對好萊塢有沒有好處，他們都會因為政治立場而反對，只因這是川普提出的。 我彷彿已經能聽到他們遠遠傳來的憤怒叫囂。 有人甚至公開叫囂要殺... |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-suo-jie-wu-128364440) |
| 2025-05-06 | 川普政府宣布暫停哈佛大學的新研究資助，政治意識形態和學術自由之爭升級 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zheng-128284327) |
| 2025-05-06 | 達賴喇嘛的圖片如何讓一名藏族女子落入中國的監控網 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-lai-la-ma-de-128284068) |
### 2025-04

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-04-29 | 塔克·卡爾森每日新聞簡報：2025年4月29日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-127734773) |
| 2025-04-27 | 改變地緣政治，萬斯在印度的講話（全文翻譯） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gai-bian-di-yuan-127612272) |
| 2025-04-22 | 塔克·卡爾森每日新聞簡報：2025年4月22日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-127208696) |
| 2025-04-14 | 美國如何失去了「世界製造業強國」的地位 | WSJ | 賈斯汀·拉哈特 20世紀50年代，美國約35%的私人部門就業崗位屬於製造業。 如今，美國的製造業崗位為1280萬個，僅佔私人部門就業總數的9.4%。 川普總統表 |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-ru-he-qu-126632797) |
| 2025-04-14 | 中國夢的終結 | Project Syndicate | 易富賢，威斯康辛大學經濟學家 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-meng-126632005) |
| 2025-04-14 | 為什麼中國贏不了貿易戰 | Time | 鮑勃·大衛斯（Bob Davis） 作者簡介：鮑勃·大衛斯是《華爾街日報》前資深編輯，合著有《超級大國對決》（Superpower Showdown），講述川普 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-zhong-126628382) |
| 2025-04-08 | 塔克·卡爾森每日新聞簡報：2025年4月8日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-126210485) |
| 2025-04-07 | 塔克·卡爾森每日新聞簡報：2025年4月7日 |  |  | Poll Shows Tariffs’ Popularity Despite Media’s Ire |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-126124305) |
| 2025-04-07 | 夥伴關係：烏克蘭戰爭的秘密歷史 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/huo-ban-guan-xi-126122493) |
| 2025-04-04 | 塔克·卡爾森每日新聞簡報：2024年4月4日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-125916936) |
| 2025-04-02 | 塔克·卡爾森每日新聞簡報：2025年4月2日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-125765881) |
### 2025-03

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-03-31 | 塔克·卡爾森每日新聞簡報：2025年3月31日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-125584659) |
| 2025-03-31 | 當北京的惡霸來到你家門前 |  | 傅希秋 中國共產黨長期以 |  |  | n | [post](https://www.patreon.com/u80682909/posts/dang-bei-jing-de-125581879) |
| 2025-03-19 | 塔克·卡爾森每日新聞簡報：2025年3月19日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-124710975) |
| 2025-03-18 | 美國副總統萬斯有關經濟發展和貿易的重要講話（中英文） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-fu-zong-124678508) |
| 2025-03-18 | 塔克·卡爾森每日新聞簡報：2025年3月18日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-124628713) |
| 2025-03-17 | 塔克·卡爾森每日新聞簡報：2025年3月17日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-124552386) |
| 2025-03-16 | 新聞稿：美國全球媒體總署遵守總統行政命令，精簡聯邦機構 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-gao-mei-124526896) |
| 2025-03-14 | 塔克·卡爾森每日新聞簡報：2025年3月14日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=a29075f2f98d478da9e560ee07f8954a&_e=sGWExwGbK-yYvuGBPEWnC_HVlYEENtPSq3jpFJApeZ8cqT-iasy0_JWyGr8zzLIPTQAoaQEu4FptBfkimXhXbaWhONh8-0s0XdzG9kHwGdOK7RW74X_JQ_XdI-7a_rj-1R1V9ONFBtkG7pEr5mBEOXrdJLSjBA_tpxUHFNwZTdL6Y929SXnCWGtX4BL9xEOIDuLJCt0IZeoh73-825h-zWJyj15Fcj650Z51HTBpJz89O2yquSy0o01sQiVUWoSRVTc_J-T_etQMdZgWKHZlNbRlFzOE11dxRySh_eDj-Ta-xJ26LJG6DxJrv8Ma08arhTQ3HRClvkEccSt9RYLk8Pewpx3Ruqo4jRzjnXmFkHQ%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-124349899) |
| 2025-03-13 | 塔克·卡爾森每日新聞簡報：2025年3月13日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-124277305) |
| 2025-03-12 | 塔克·卡爾森每日新聞簡報：2025年3月12日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-124202594) |
| 2025-03-12 | 西方的死亡？ 西方精英正艱難面對其合法性與目標的喪失 |  |  |  | [link](https://www.spiked-online.com/2025/03/11/the-death-of-the-west/#google_vignette) | y | [post](https://www.patreon.com/u80682909/posts/xi-fang-de-si-xi-124201251) |
| 2025-03-12 | 美烏呼籲 30 天停火，取決於俄方接受條件 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-wu-hu-xu-30-124197966) |
| 2025-03-12 | 川普在白宮與馬斯克一同購買紅色特斯拉 Model S：“我喜歡簽支票！ ” |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zai-bai-124197610) |
| 2025-03-11 | 塔克·卡爾森每日新聞簡報：2025年3月11日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-124121967) |
| 2025-03-10 | 塔克·卡爾森每日新聞簡報：2025年3月10日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-124043635) |
| 2025-03-10 | 僞文化——關於資金騙局與文化創作 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-wen-hua-guan-124043041) |
| 2025-03-07 | 塔克·卡爾森每日新聞簡報：2025年 3月7日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-123850203) |
| 2025-03-07 | 烏克蘭失敗相互指責的遊戲已經開始 |  | 列昂尼德·拉戈津（Leonid Ragozin）  （列昂尼德·拉戈津是一位居住在里加的自由記者。 ） 過去幾天，俄烏衝突似乎達到了高潮——不是在戰場上，而是在 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wu-ke-lan-shi-hu-123843710) |
| 2025-03-07 | 亨特·拜登因財務困境尋求撤銷針對前白宮官員的訴訟 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-123843588) |
| 2025-03-06 | 川普讚揚其旋風般的六周「常識革命」 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zan-qi-123772899) |
| 2025-03-06 | 塔克·卡爾森每日新聞簡報：2025年3月6日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-123772688) |
| 2025-03-05 | 塔克·卡爾森每日新聞簡報：2025年3月5日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-123698304) |
| 2025-03-04 | 誰殺了奧斯卡？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shui-sha-liao-ao-123613949) |
| 2025-03-04 | 赫格塞斯與美國軍隊的革命 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/he-ge-sai-si-yu-123613712) |
| 2025-03-04 | 塔克·卡爾森每日新聞簡報：2025年3月4日 |  |  | The Latest |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-123613451) |
| 2025-03-03 | 塔克·卡爾森每日新聞簡報：2025年3月3日 |  |  | Here’s a Behind-the-Scenes Look at Friday’s Trump-Zelensky Meltdown |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-123531267) |
### 2025-02

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-02-28 | 塔克·科爾森每日新聞簡報：2025年2月28日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=3c80a1108b514a4a962b32733c6fc2d6&_e=uUGQPcZed2l47bRlTY1_lwLn4sNY3PEcx6sR3HJVcJUwHRYWSeZxxNto34KXw2FXnTQ7uiEO0AGCjz3aN6C56rrEGMoAt3CkVKYrirSYMpjwLcHztBPUS6Ymv5j7aajapwfuxxnxRwrZ5JEeCVsY1BxlX24fu98OgZgSAznAgff5WalhKsdeoJIiOASklPd0esdmQV1BL05kz5piHEymE2FQdAZk05TW2SePNKgOhdcBAJdA0o7hjQFyXcUfVebdv7uDrTu0cU874xQ1RlUrWg_leVIwbRD_l36nEHjilWa8og-SujsuKLTTL3WMUkrff7-QCiGOqJY_mqmZTr86xRpsAoVu0fFUaNGmCXlgCSrEZi2NtI64pUTnAUxNBwy6hajvf2ntzTeT7qruTpXxAT9k9wvsMn4s2xcPb8xyRz-Vb1_dlEgsCq6gW-q6zcem) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-ke-er-sen-123323314) |
| 2025-02-27 | 塔克·卡爾森每日新聞簡報：2025年2月27日 |  |  | “WILL MAKE YOU SICK”: Epstein Files Could Go Public Today | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=c6179626dd3e414aa23c4619da9b62d8&_e=oewR8xfo8xl8Llw7M4Mv5Sd2t2AhxAzPtdiHPkqufEboGyQexxKQJ8byjFbw0gHSxaxYJ2F2nX4QNxGq2hTh0HVmJx3He-kEJQYdjUXE8JWxFaHAduhg6g4VktMDtmbj2GfQT2m1pYCr2xdXvxfkFKBBOIconQQUH_2_KYBPKziO9o22mJzYAH35oHBgSIqi651NYkL_1pP5wwAs-7Oo1iYCw5iy5-ykXR2RhhuY2gUOdZtBGHDZU0qWwCDjnwchnruFWwOujVdQ8iBL931pXvJiaODXA0WkVIipp187eyLmyx0wx_PUFltJtQeSXYghzabbWjgCcGUYhW3hVDqK2nbngUmgSsoWP7n_N2aWjzvRqsprUIGAJ9LjnE9HgdWcR_r0BSq3VZNaX5idKkkQLSUqGK4ynoR8_Lw3-v4gZ5ek-RXwPzfRPnCThIqB5MFE) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-123228574) |
| 2025-02-26 | 塔克·卡尔森每日新闻简报 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=e44d7fbc7ae543e4953f562c1cd2d156&_e=1jraFTcNmMt1dJN40CX5BnsWhJOzv_VQQ9LIbtKsUOLyHuYrng0kTIOwN-zeHolKvuo7BLwyymv_Ivenxt2q572k-Eo68PXIjFSRkoLtYpbadCR5dfCZ1o8PttNkjWy0ylXmpFwnT5cg-KIziJKyC1VqQEcuJFFRyKJtbFsP0kCAXWoVzOv8rw8OtfOCrHawuOZvhRUiibILHj1A-GmpH0ICoJjL567EpfL5EtwHDT-77XZ197zjv-9zWtyl_HbMkQ4vKNC35V0n-Jw2_CKGWklC0YQiQw9T4dgVsq-Fq27or4J0hVa6e9-tinKCXK-B0B5DMoZVhSmAaSNjItYBTV4mkf9uXEXUtLY6UbyhW6QrhWP6uWWPbqPuppLn78XerCy3pRwbB1QWgn7il92EXhjRMITj7pwvLiTkaiWq9HprVOGshrhMywoqy823S5vU) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-123148770) |
| 2025-02-25 | 塔克·卡爾森每日新聞簡報：2025年2月25日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=5bd9d9beb0c14bdab53590c2ae47d07f&_e=DfokmJ00ilbDN4NusyRHOf5b6g1YPKGB6X3NCh_d8EMddEt3Wfs_qp_MttFUmN5ZOnV1JqTzer9JfmWd3iOIckyoX0CY3Nfbiv1yVjGQ4nyPICr8LJBo14UldsUq7G-MR4Nn70aWcpNaHobrIksDbb-EA5GC7Mbipufr8XszARrR3IA3hrO6mk947egzNR5c2lBnR6qM-r0GSrUd7tdmdH0rpGWZOuFlDrgjxODVdgnq4estz0Fxa6u0SxplcXmUhGJgG1tpz57S9GcjPJn1_WlfSezWU_TCnH9-oduu4nMB2i05Or5ImyYWjvAgzyi847uBlmbijMeF9CkiyF8WwBcXGyrplUEh2jHzSs8xWQI%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-123072336) |
| 2025-02-25 | 為什麼美國納稅人要資助AFL-CIO的國際政治機器？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-mei-123070969) |
| 2025-02-25 | DOGE對國務院改革的內幕 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dogedui-guo-wu-123070863) |
| 2025-02-25 | 粤讀天下：2025年2月25日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-123070585) |
| 2025-02-24 | 塔克·卡爾森每日新聞簡報：2025年2月24日 |  |  | The Latest | [link](https://chatgpt.com/c/67bb9ac9-2368-8006-a2ba-43598bf13b57) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-122993544) |
| 2025-02-24 | 阿根廷總統米萊在CPAC上的講話 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gen-ting-zong-mi-122992899) |
| 2025-02-22 | 中國的自我挫敗戰略 |  | 簡介：紮克·庫珀（Zack Cooper）是美國企業研究所（AEI）高級研究員，普林斯頓大學講師。他的著作《命運的潮汐：偉大軍隊的崛起與衰落》（Tides of Fortune： The Rise and Decline of Great Militaries，耶魯大學出版社... |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-de-zi-122866417) |
| 2025-02-22 | 現實正在贏得烏克蘭敘事戰爭 |  | 喬治·比比 在東歐血腥的戰場上，俄羅斯和烏克蘭軍隊正在激烈交戰的同時，一場平行的戰爭也早已在媒體領域展開。 信息戰士的軍團一直在爭奪塑造西方公眾對這場衝突的認知。 在這場信息戰爭中，佔據主導地位的是大多數西方政府及主要媒體機構，他們得到了與烏克蘭政府合作的強大公關公司的支援... |  |  | n | [post](https://www.patreon.com/u80682909/posts/xian-shi-zheng-122864781) |
| 2025-02-22 | 川普對永恆官僚機構的威脅 |  | 拜倫·約克 在福克斯新聞的肖恩·漢尼提採訪美國總統唐納德·川普和 政府效率部主管埃隆·馬斯克時，有一個瞬間讓馬斯克似乎第一次意識到——曾經被稱為“永恆的官僚機構”，而現在有時被稱為“深層政府”的存在。 “聯邦官僚機構龐大無比，並且對總統和內閣抱有不可動搖的反對態度，”馬斯克... |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-dui-ji-122864364) |
| 2025-02-21 | 塔克·卡爾森每日新聞簡報：2025年2月21日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=ddf997790b3e4e6fb2d1599269bcc8ea&_e=DJFXKD0OHwNja9CBIaicpuurmj1BV0cT5H8DqFcpTkS7RDga3-HsIQQf4gpvupx0WJ-Lqx05Jvj_qkEYCW9WD6oOi1H449umyRrOU26EpfIgzvpnEJ-1-IHm172Xn_1MM1RLoK9_J2UxoyVA1L96Y8caxgvF3e_88cU6dyOq-twyWx08TPB4uThBTkEa7krnOZYlAGYBAG0lTSceVbHLNxEvcPY8FBFOxikcyLHbap1OVYiC3IMd-rHU0-63F5Fhj8XYJCOXvux7dB2RgYLBW6W-zTsVF0LmUnNLt-IPeWpMNdTucxF9bOtMYqWquIA_cY6nGzntkBt_d-RmM1XrrqrBkgm4dZ4Vq3Vg32mBh-Q%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-122782276) |
| 2025-02-20 | 塔克·卡爾森每日新聞簡報：2025年2月20日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=37ce245707b7466a82952cc03bbd2c08&_e=aqm7U0f-lC-BQbK81xtq6E91UJxknQTw2Qr0BQb5Nm2pKafr6exfCV72qdnnazo8zqFL6rw8oXEZzJUkEFfyT1yLhR6kk7mVVSeWjkPUaxZY5YcRa6k2xHfB_zrfEzg7dZue_Vr3OZI0bB8llcu5EsniDeCB9t-RwDnivTvOds4ieqHTQ9X_YCWRPXxgHBsMqMVfj9J3b8krT7uhIEKk4WaQnAkiWM6QpT02WfPIkfayQ6FpBOt6Dj23ucM92o2TJrqBXwUW_-zD_zpDRSFVWGuYq0MRiuEpPyRhPF2-IuRVcMO1IkelMYcUWX4CuXWkI4qsN2bC-hu3jHnYI2Fq9A0ujSlbDHo4gBf6B-X-x0rpwYYozI9TGrzlTaWzgKXNnzR36rgJApgx_qz7kKsnnx7J2qDRJ-FOLO0NmptC9yJ-sW2UCtiPzfmZCUl594m6) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-122704802) |
| 2025-02-19 | 塔克·卡爾森每日新聞簡報：2025年2月19日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=1263884f20384c5a98ee3bbc48cb10fa&_e=fj5IbkUPrPy6s0ETxO8TXb0Mv3_dDcwuMKVxNFD_1wulONquQhb23X8oTZyqI7dC9v-t3jJzKqZ7VqyMLEUMT9iuQh1oUHiFY_8CE10pV-Yt5dtvx8StEgyv_UAqFIlUWwD6jN1f59SFlpOdCreAJEFvMOM4fpJc2HzRy9Pq66uJUbJM1rxheEWa04kcRcClyh94-gPXmpIvt_0Eoj4sR8sJzIgxDjaQuPcHP9lLrSRN4T4jybEGm6W_4_p9CFepWcrB8KZbXF9YfcT5VUwFJM-Uxcg1BvZI-uw9HVRtuvLOIKy00SOH01R5Mhbl8Edoe-9AxlF7C722AZa0KLCCAruocwbScNYrv5dooqz_0lJ4yBRu91GjhyLlDA-zLZfP373MkpUTjkLNI7zjqwN9_3YuIF34NIxJsg7n6sXrWQvEzAoxnDbaeMraq8elBbR5) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-122647543) |
| 2025-02-19 | 袁弓夷、龔小夏評論：2025年2月19日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-122629943) |
| 2025-02-18 | 塔克·卡爾森每日新聞簡報：2025年2月18日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=0c008dac42814018854731371d969de2&_e=P6hUlk0cEPwyLVtHlvRzKlw6xHjv5aRmNhcJUy5PtMDQDwzVR9Zj6mw2rKmvQLQIPbpFW_VXO5VZMZOCDWQZEjo0VKGzQqXL0mUQuf9mvu1RdyQ9GiWCO41N34MGvnf4NiJyQ-JPo2UBEWBwzA4EpyIPpC3sFVrXqM3MQUi673D-aLshguDa98A6_k10PJJI09CIXFi9nDiJREjd6ZEL2VXMdS7pSljgwcBUuCurAfoh_ZRrr31Kaq1I9iMrPzaLIk3E4fFGcAtyrSaZ-rZ1BIW4pTmKv2Vmxf0aXlaecqFg5ffquBaMBc_qeb5H6R_-2Y_a5s9z4qai9xcM4b5mj_twiLKxK4jKpBj5Bekg34UAYMhPAVh1piJANCtFP2-jD0x7UKaLwgp3-VNsXmTQaED1YWOMnPo89MnlZ8V5e6heEMfiP6VUwsC2prgLSSZZ) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-122552070) |
| 2025-02-17 | 川普在綠色能源問題上智勝中國 |  | 沃爾特·羅素·米德（Walter Russell Mead） 最近，華盛頓發生的一系列重大事件讓川普對綠色氣候議程的“戰爭”幾乎沒有引起太多關注。 退出《巴黎協 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zai-lu-122477154) |
| 2025-02-16 | 川普政府迅速裁員，至少七個聯邦機構受影響 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zheng-122407310) |
| 2025-02-15 | DOGE 团队取消国家民主基金会资金 | New Criterion | 詹姆斯·皮耶森 |  |  | n | [post](https://www.patreon.com/u80682909/posts/doge-tuan-dui-qu-122341656) |
| 2025-02-14 | 塔克·卡爾森每日新聞簡報：2025年2月14日 |  |  | The   Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=06f28e1f8b264091b7997ed7b59fd57c&_e=83EF8XwZYOHifguxnDyRqfRqaZjxfBDDfzfzENR8zIkWjBKKlUfBoEM3qY6uIFiTaSUUnLl0r7iNLiyFEQNlTyp964rEmFwwWeSSx2o0HQDd5WVk_fHYY_5FZNJ5nwocF0lwSbJTvkExQeNkIGBUoLeL9lKLNk0TdQOZu2_Xw9rjwVFdP662de3A0LiJQSBO69tG77QmLj9WrLHA4QpGB8kFMexX1ZhKNH81KtDQVw5a3sl3J5lsWaNCTcJ2_wU4Cxi4Y8YQAdOP3AAfeZRa42rIa2NkCQq35ICMiSbrx0lBAMLO5l0XyV0ECeHCbXi0iYRt6XN175Vi7Nvb5fDLlF1DET7pAln0kE7wJbdRCV8%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-122278188) |
| 2025-02-14 | 道格拉斯·穆雷：英國人自豪感的危機 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dao-ge-la-si-mu-122270188) |
| 2025-02-14 | 如何解散教育部 |  | 克裡斯托弗· F·魯福 共和黨總統候選人長期以來一直承諾縮減或廢除教育部，但其預算卻不斷增長。 在任何公司，當「重組」、」合併“、”收購“或”惡意接管“這些詞語在辦公室流傳時，都會引發一陣恐慌。 員工們開始修改簡歷，私下討論裁員預測，並評估自己的選擇。 我們現在在華盛頓正... |  |  | n | [post](https://www.patreon.com/u80682909/posts/ru-he-jie-san-yu-122270057) |
| 2025-02-13 | 塔克·卡爾森每日新聞簡報：2025年2月13日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=43cfc677a6a84817b81913922227465a&_e=OMz36Sa56vHZ28SpNGkMh1YnYOlBWu7VlBQETmCgeg7ghqjSg7LRGam5DoozarC_JzsjeK1AUXPO_yR6kAl-q-XjJIushnQPmqCkJfMV52c-G49E4vFq_bSVRAA1nTrtIbtHOli7QtpV3L0ZjXjHvs0LAxfM4FPQWyp-pvSfEv1PZMahRytVGki3ZCg9Cq7SfzBEjDnZaNCWnjuKGGlJO5Z2MTv5IaVhDvZPyrYz2vaQNmLiPGX5OrktCAxN1MB9kdd2EGW_fGxiRIDLOhjv9CBwetor83GP6N0G0z24Z4QjCc2UHHGuaaQiIArJc74I1WA1vUHa3zAi0Sq4qFnYUyVBDuwh0bo-NVVpnI02Vj9PyNJwSQCGswkTaMQLGIj5sS-kd4pdY_6QTKO2aYLziQ%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-122193442) |
| 2025-02-12 | 袁弓夷、龔小夏評論：2025年2月12日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-122120710) |
| 2025-02-12 | 塔克·卡爾森每日新聞簡報：2025年2月12日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=de1d2d1d60c14bc6b889ac873a52b81f&_e=nOFOGbzFPjLg9368NI1VnVMyrR6bXFEVlcx_dWURvKQgd53hGtsnphU5IFuCcNNGCLxzeFlK6gwcsoyfgP5jgyKk9OScyvIkVCRxl8voJq5xDb_UQHpUEeR-vV_nHjnH2RLOO3E7UTjuBWE8iCOu6nDXSeKGRL1x11byxKlYthwPneJmN0IZ0OiDMDwXlHWo2xUiLE_vaHQKIWqQszrsALViPGlpfEauxS-1Nu422mVGaFVRgQ6LgM9QHonEfHyxeDR15E5OiPMXC0xwo62nr11Z2kMn4W6I6d4kfdaalwyq-9SG3YfwddkrhSbnluKrYdd2gIsa775KNqldL-2CXHWlV7O_Nl1uxjaZn84CurvL7Ng9oBF_cYz0e2AvOtsQZc13xjdjh1ubOK72lmDKbt0dhnCmlGESEszh28YvIKH1_eGxak8Ac-FreEU8elL4zBr3HPbs6j5CC-oor7xhtw%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-122120364) |
| 2025-02-11 | 塔克·卡爾森每日新聞簡報：2025年2月11日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=8488d0ca4a9543b1aa574220210f5dd7&_e=WRlwt0DGSIEnGiGI4j0F26WnPbJZCoOQ4luybYsJEds_g3ofpBiAnKIf-Fl6puDw3rGjYSPth-Dqk0Up74UZhn9lpk0HSRxaEKtGI2OMEEVmhHQATFBFMsbB-HVplt1d0bvLfhvW9Lk2zqN3MBBMjKLHvehM7x_ZWDAiRivl3pyI7nDjJbF2gKozOo1HfNsmM9UjRMIkyHdO-YC93Uqmcbnmhqzu8g2eKYqXXDYaFduLY1VIkLNOFFClEryOEY7BOlTHqtUGIG5RQMukKO85imYvJinJ-YXLTerMPCqhlq1I49SxlPDPABle-wu36THPfMpSmnR-VnIzURFC4hVn-KThij-6eB2J2YZAb2sMccZKxR4Qx9AvkL9ixZ8h0gICwPnjsGNXe7urbU6NCbda3wJCow5983ykHpQ4JT5qGRS_uS9D1cn1N8rp74PHQq2s) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-122037433) |
| 2025-02-10 | 塔克·卡爾森每日新聞簡報：2025年2月10日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=e840b73b97954270a6e6fb28948f49c8&_e=1oGehdGWtA9Fk548_Dd1s0W2ZTt2IsEy1ijiXBm05oqDYMwIl-GrD49GVxMBfJrejoru70_W00JDDBhPiSS2m5az1Vfei5NG8TluZA3dR0QjDYVLG6i09geusk8g78qnLrvl4t3MrsijH4C4JKys7_iwYR0TrF7Z1uG_Whwxi2syJK_CIafrci3CT8TNcg-GNROWHhOC89io_oqJseymZc8cHnE_2xYDqTLoPlmVAZZPfD5hn6GGNWPGfE_KaInG1hn34yzNy9CMZtOGtqv1zgfJ1FHJj8o8EmvW6W2JJnSPmDOfE7fbQmZSS4MQ_8iMv6q1okCyGmvMkSiYYZAYycCj2gS-o01ZhnLD9G5Zn3A%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-121927476) |
| 2025-02-07 | 塔克·卡爾森每日新聞簡報：2025年2月7日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=023a96935d5f4aecb1a7b8971466835b&_e=xKuS86XOot4oVDk1eEEzFPMcd5CdC8bAI4nZwLQx64Ed_GvWn-5p9CLzL7-HU2vSFh_1ZB-VP82nU0RH3Prk86UZluFa8ZvXuzEX4BlrCPvCcHox2sL3rApJVDx5YcuAaS4ouwW-1O7Mn3Nu5okN82Mw4qHMg17dZp9l1DQs5iJ04Ed45pUxG6Q4WVBJvIBxbvJypO1ie38fzeTbTqD8rW-wkHRDQzUc4xplfB9HUMnGQuo_v5fycJdS63uErPiQdzdDLgeHHQf0a5Os30p2HGOa8e7sw2eLQNCBTszzP3AM6k0hQ_GV355JNkmBeNW6MCjbK6IW1s8lOKmpkoQHZBIiXkAUmPEyroJS0JLKka05uNYEEevd6UVr9PTInJSfl89Qj2nPqUKdKtqiyVXMLMtShzrF7iLKZhnO985wvSrZG0IhQj8Fmq1cK9sE9iUfcQ3wx-qE-IS67M6SFtjppsDGlHtf9UGcXMkxRV_yIRI%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-121724873) |
| 2025-02-06 | 非政府組織的末日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fei-zheng-fu-zu-121689550) |
| 2025-02-06 | 美國空中交通管制系統：一場國際恥辱 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-kong-zhi-121689405) |
| 2025-02-06 | 美中角力美國贏 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-zhong-jiao-121689316) |
| 2025-02-06 | 塔克·卡爾森每日新聞簡報：2025年2月6日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=7c709b53573940d39292a857b34dc45a&_e=GD439M5TwsHPex2-uaDNqncm4jLmCl5RpI4vEin7tU_tlBFjlcOFgJV5zXBU8v6KXyCUDiAazCFIePCWAjsPzFYZtQLvPal57gwR2ZyF0okasE8fKl7vz9cZUPq0r3xFQkFI0Wj67Gd-fPycNmocVxyPcT6ZEOBm6FIvsJMGpqccsqVq_UnfWtka0s_WzGi67ZOXmoreN9JNEgmS-L_whx0PH2JqYIk456OlZWQC1ujPYYkQPZr5EQPuzBnVv6NFan0X0MrHe6Ma3HqxHvEBcVq3sk3KDDG11vpMyu86fXgBCKZRvDuKuK4BNz-1Vd5xnIkMw6jpiEimKUJZNb8w4tOPzxa953mW_pBDd_gyWXwp3zidtNsRNs-Sc_tCYNW-ywYjpN07D7kK6fw-igUxz0R-L0Q_dfLjj4gW3HJUe4m3wK1SV4dhLQs9MfEAkJRcNGoeVmVsdandqCpi9Jt7GabpdVEdXlkwOTqJFDwcFB4%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-121648999) |
| 2025-02-05 | 塔克·卡爾森每日新聞簡報：2025年2月5日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=fc5d4ceecf3949c49de85c9da6ed99c1&_e=XCmM_gytLt0IMyhuH0Wp8OBkZw0j2YLmbyCaCA7QX1MGKoHrRcPebEe56NlCIvyW9GWIUXZznBEllpZZjw0Dp_tSHczRLZOZs5-uUHV0G9f_r4yAikgi6qFtvw2_hAn5zZDckAF8_FT-B5N_0sioj-tb_Aq2ZJA9ex_zRForOijdWDhoV6Xb2RlYInPrvBnnlLquRQcHhR-lrFglWSAnj1jqNlXlTkXssqXfztv4rnW_OacQT9ifOMGOVjVgfHnH7k77jxG5-T9hBuIYafSatnmSvzi_xR-qQtuJCbb6GUcfvSE5A6ImnRK1neJBldj-PH33g8Eap6VaGGH3bWScCuPlJEdSt3W5I0Ps_E6WkSccxHEHZaNOWbuV1qCZ01toC9ARajyEMvfVceYqPyp2bRmIlZDpBKYp_fPaM35GjcbEvfsTyLQr1EB2eWojENIA) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-121569686) |
| 2025-02-04 | 中央情報局向全體員工提供大規模買斷方案 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-yang-qing-121539543) |
| 2025-02-04 | 塔克·卡爾森每日新聞簡報：2025年2月4日 |  |  | The Latest | [link](https://chatgpt.com/c/67a13c8e-adc0-8006-b06d-309c1e06b9ce) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-121492666) |
| 2025-02-03 | 塔克·卡爾森每日新聞簡報：2025年2月3日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=bf21fce1cfde4ea0be9500435e81edfb&_e=O_krC1XS-THXpe79pMHY0avHDuXruPTRutTFyy2C9XqzDLwDPKrXD4Wk5V4kT8kPmVwJOakPdvTP40UI6S6-LX9hrjCLqVJ-9-j87ANuqkYr8UdhcAULOQedF8hsuuPSYs7OYL_bLoloT6CTnh1DiUBH-7HA3DHFBFGtKigBq16CDy5SuxfYob_fSer0kN9B_tXBI2O_V9LiBU9lvfr9zeSS8wp5YMCAH3kgYouDI3XngGTfoL0Ep6BvsCeNgPHQOqJ7RkSmhcMmKaD4sCVzNNv-12QcNCzm_yMLauCWtZY6rmD--sz6dOkNSGM0ZcKSdUi4DdnzzdxKKBpueZM27A3ETwdv0djIA1u0g4iUDfaEwlRYbjxzQqE00Msrfn9yCizKN8fJRMb9_OkeTjZLJO3mFQ9GBxpqTiBlQpzBOto%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-121414266) |
| 2025-02-02 | 馬斯克談美國國際開發署（USAID）：“是時候讓它消亡了” |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ma-si-ke-tan-mei-121381726) |
| 2025-02-02 | 魯比奧稱巴拿馬必須減少中國在運河周邊的影響，否則可能面臨美國行動 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lu-bi-ao-cheng-121381621) |
### 2025-01

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2025-01-23 | 塔克·卡爾森每日新聞簡報：2025年1月25日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-120621830) |
| 2025-01-20 | 川普總統就職演講中文翻譯 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zong-yi-120422097) |
| 2025-01-20 | 閲讀天下：2025年一月20日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-120421890) |
| 2025-01-15 | 塔克·卡爾森每日新聞簡報2025年1月15日 |  |  | The Latest | [link](https://chatgpt.com/c/6787b82b-2128-8006-a42d-737960f2bd5b) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-120059394) |
| 2025-01-14 | 塔克·卡爾森每日新聞簡報：2025年1月14日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=e3d55a77624a40cdbb7ead0b2f99cb8f&_e=DGLDfQYGJwQ5ehbeDTDICYE3wPSagubXvA4TXFCgiGFB4BMBKp7zk-rlIk7CMzOkG5rK7RPSe-_qJhFcKsexwrewxLkjNHXFXjSjJFHpA5VViFFy-cT8UsJqDw63mkxF3BymywiayCzKKQT8H-lHy6bJe9mmBszSTSxkiwsWjtQx8tlqA-hb1nl2DcEJwklxtVC1pr_9kZycIOgMBhaXOESdRIHjblmCPYz5Lw8t7kZHarOLgs8_QiDtYP3g6w6YEiy8rX0WaNnnl7dGz6Dg6Hc8PZiZEd-MFL4AJD1dkJ_nlmM0vfYYckEDZTUFnscEEJ6chfzESY3ZoGOCTCKFVdENKZWN7MzSJeV8NQPModnggtbAwVS3Id_DfNA8t8XCOzDMpGq7ccYsSa7w1LH6edHasOxp8xjJxBcy91RS5Hg%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-119985215) |
| 2025-01-14 | 粤讀天下：2025年1月14日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119983637) |
| 2025-01-10 | 塔克·卡爾森每日新聞簡報：2025年1月10日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=7b09a5baabd544d98d8180b0e290189a&_e=YYlqInNAEr9NSlJ4yappOZ65-TgNcg0FmsoG63Jp4mCZQSp08QEZsbzMCtZFjquYwEMMlLtlsaKeA00Bqpwg559DCjH-b8nJreN5m9oU_ScZUctZQnV4KIflE_2VI7vuADRcja2WRrdyRSJ_n1lswnHetzbDuZZoc9vflYfhpt6Rj2VarJj7gocMKnws4A8xWihDiKz62ux2CGOSACljQraRqOmUWjOnEJqLJUZ7Lk7hbiycn0uXtezUE4ZjnHqerVZUm95um1LTKjnF6Oi9N-aEfH20wpJ2wWOQhFeHyFJ7ahAGFz574uTTmGqNc3T5uR0DqTdgWGD3G1KLgMMk9Tz1bmC7YJp7eIxySwrEAWFz4xpkQYERjooYcw9AoshO848nNa1zdPAig-ayenHMBA%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-119709875) |
| 2025-01-09 | 塔克·卡爾森每日新聞簡報：2025年1月9日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=beb6ec14ab0549a19300b6fba3c451ad&_e=mQS8qggx4RkA4PAzceEiNioUaLbG3AN-MmW-HQlk7_7eEATwFoAj1hLY0r2w1mMUUJNE1NFbKwvP8QIq0ObMS9UsvInuad0SJv-_s_3M-Htd3PyiVmJHnsrXfe1JmK4kB70REpiXbNhVAqJacxleye8X1s9N_uJuqsCUqLE6YYUu_uCR7XyFtKYrI5AMYPmUNOFcM9UjlZVstPU_-6xDIcTAVXCfHj2ZsdKPXZSHL2gZqaBTl4mNy-9zDjd5a7Gr7QHEL04juz3o-OAPntwADcB8_8pAwlyNAQKxGeJwxBXzV144P0_XsIk4UByNx_4BvglT6Qg_GvIJKaYCF50AaXk-K5syjzVZ-VC1PpHeYl5Wl1kLxTyiXNlq1_V6vvbmHJ0eNL3WuA6enCvxIC-OwmyFm_uebeiMBRst_-94bC0%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-119641440) |
| 2025-01-08 | 塔克·卡爾森每日新聞簡報：2025年1月8日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=a6edbe711d3e40be983e4b9f317132c8&_e=8ZRMIHtniFD9Pq1EBM_p4Ceo9lmWUshycbw7Uub-ZGc8f3v3yVX_Vg0I6VduF5AQkkt0kXg7XO-Qvc3qTdZGBCPiPiQY7mBpc5TXzgGSSNQKxOYdkD-oxvjAqyQ1l_Dg9otgZ-w4XnVPMjj3Gwz5LiJFJ8JuOaRJKWKyYc1vr4U8nq-ychelS5yYl499CuB4WaGjarCXhF5RpiUvBgIcTPNIWppJS6Z7ULxoAXSpE35q8CyNJ3jFLswKACx3Xw-0Cx5KMKMJKhx5WFOtEIWOJLl3mcGFIjD5GEYjuyde98rNLNCPkNeNxeCL6Tb22qJ4OKgWvF9hqL86OycZ8DTwUbioU1cFZdtk-PDm5wvfRjSbhV_fX19l1akg0HkkyzuBkCxR2JpQ5cA_s7oDqYRhuiUK4VBFlUb1F-jfqW2fYLykqdOEIwHXKnsHIzUyy6VT) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-119573943) |
| 2025-01-07 | 塔克·卡爾森每日新聞簡報：2025年1月7日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=8ff43283d0e8473cb217ce6864cd63db&_e=zynTXsqJwF_0E2QPouwVT1djoDNb5LPjbfHXQ-AcTokMbeAO4HV63xQohxDVnqdvO7ss_qr9wDIWiKSZxIsVlDI-FIk4Prr8iX7y2CObP8DOChUKBdyTJUyacWj7JBSJ-VosQkRYcN3yNgUocRHKTImV5IzAeJja-GLjJtkYh33FC_D7M_0Z6v2C1KeI_n-cAifJ9pRlURAF_yI_CDGheSBjCimyKhTbdP2nQehoAit8JNoFMzTLW8ooxcteT22ZvO_T_KStgfPpmuLzU2fyVEhoJ2pzhnT8T7H-6WqTh6lzFC1t-Jxt-wBJr_qoR8WqJZeXxxqjPF6XFigIBchiHoH672wp9sNVzqHcGV2E_AnDSgIwBDQyeX4__DjV2TfL1xam8v9BuRPHXI4M6M6C-w%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-119494211) |
| 2025-01-07 | 四年後，回顧莉茲·切尼和1月6日委員會的十大謊言 | Federalist | Tristan Justice 前懷俄明州眾議員莉茲·切尼上周被授予了美國最高平民榮譽之一，此時眾議院共和黨人已向司法部提交建議，對這位曾經擔任已解散的1月6日 |  |  | n | [post](https://www.patreon.com/u80682909/posts/si-nian-hou-hui-119493493) |
| 2025-01-07 | 被劫掠的英國 | American Conservative |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bei-jie-lue-de-119493240) |
| 2025-01-07 | 特魯多辭職，加拿大選民對其願景感到失望 | WSJ | 維帕爾·蒙加（Vipal Monga）和保羅·維埃拉（Paul Vieira） 多倫多——加拿大總理賈斯廷·特魯多周一宣佈，他將在執政近十年後辭職。 他做出此決 |  |  | n | [post](https://www.patreon.com/u80682909/posts/te-lu-duo-ci-zhi-119493072) |
| 2025-01-07 | 粤讀天下：2025年1月7日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119492922) |
| 2025-01-06 | 塔克·卡爾森每日新聞簡報：2025年1月6日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-119422433) |
| 2025-01-05 | 2025年1月5日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2025nian-1yue-119377270) |
| 2025-01-03 | 塔克·卡爾森每日新聞簡報：2025年1月3日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=9cb43f4f05ed4b0f93e9436f6bfdb392&_e=FG1jwXv6yXYAfScXo31iTXOoMIbE0neZ_jWTYOSkNiKGjGyNb5TWgevCDAtkMSDkfODk651ZXB7VpRlL1JFrIlYg8yjAXQbWrFnXtotCpi-BPPlU47wi5xE8lLABvWYEze8bzcJ-gINYuLWomBDSnwLfnYo4Ss6iuh-t0wvV_g0U6L38084Iie1OPh35Mkx6TXY44D7x66W2b1EHhONR_E0cH4qrvy62qtNtMwsBIN-tn6hphjY-UQE3TQZbqODKmvM-vuXWG5edDMY1f2Dxk2wWH0V_VGDsb2dhEWIfzXq0gfeq453xVFCIzwElXRl_VN-P8lDgpJxp_TYOrL7ras7QckHpTD2IN8b_RHbGsPgugMhEICmn8_LE4SxatmghTNOXMddviHLLyl1IMgD6tVQYxuoRRKuO-P4ce3XCTrY9GXI07b6g4_W4wzs_2LrT) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-119229170) |
| 2025-01-03 | 2025年1月3日：香港議會，主權在民 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2025nian-1yue-yi-119223124) |
| 2025-01-03 | 粤讀天下：2025nian1月3日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119223053) |
| 2025-01-02 | 塔克·卡爾森每日新聞簡報：2025年1月2日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=1dc95a8e7dcc4b91a5fd3191dabd1efb&_e=WZxn_5L58Fi-HRW65_XXKSV4p4b-QYyihp6HZV8gvZMHMDfSRq-ltuTk0ub9dkr9ue6X_H5RJGy0xYT6lXC0U8nGQH5KtFBNWCQNyDnWzEjK3vFAsJGXOrUe4m9RYKcFNufCbZ7UWMv931w3ciaUHmwPmrIfQFkEKr5ya4172Cxixa_StJ_TEthCYbdVwlmJyXvr3NhSEl-XAMnIUHrtYQGxDhTqWvejjKrn2BFThGHDY-FYAWHCekdtrtIp4UqTi5cZdWpA_6aKMr0gtM1AyeKYpVrIX-B8u5kSt7kX40ivLv1lknDKcgeSsvWS1KaPAOTKS2CoTI99_w7VhiJPr8m6VS1LAhMkSsmXHtOTtDcF2pteQrAyBFdCOuEjxXm-HNJ6FaDElbw7qOG_7doRGGJ_TAnabN99gt9774ZYgrk%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-119151122) |
| 2025-01-01 | 知識份子如何找到上帝 |  | 彼得·薩沃德尼克 將近150年前，尼采曾宣稱「上帝已死」。。 然而，如今，一些最重要的思想家正在重新發現宗教。 馬修·克勞福德：原來什麼都不信 “關於上帝的問題，根本不在我的雷達範圍內，”這位暢銷書作者告訴我。 克勞福德8歲時，父母離婚，他跟隨母親去了加利福尼亞奧克蘭的... |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhi-shi-fen-zi-119120593) |
### 2024-12

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-12-30 | 塔克·卡爾森每日新聞簡報2024年10月30日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=e3eb7430c8054276ba16e54d8412bb35&_e=e19yh9AS94pxF7TltQna5NzQ6e2i7rEWov1j46PaDuXP91n8s5HOw09BS9ArqSIgNtPOyMxXp1v0DMgxaBKAm2zzTtbPEpwdbkyJtOOv139j3QNhzGaIiLfIdcdOTKAJ2QO4B6xywPf_M5Ihq9XqbwTOPaZeOqaUyTR87TNmsnpP0OalTqnrfSq6M8VhIw3FgFAtWwe1F1aU73bpZhxmmBaV2W75h40ZhhIpHr6oDJWqZQGxJKzeqT_JZTD4XDV1Fm5wlzX0nUzwASUZ4KOsCxI3ZysEMxPy_vETyg7ST_Xmh9zGDMG4kk-PFKv57cy2dLb1-D7r9MBxihJ_qULsHol-1aIVc0BuYh3bYF-0hGeSTYDnObizFHuNVuERdoY9XKJyAYiwBRn09O0aTh4RhYa8wg1_RaUIS6crS4hzKjY%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-118946408) |
| 2024-12-29 | 拉馬斯瓦米推特：美國文化推崇平庸 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/la-ma-si-wa-mi-118888930) |
| 2024-12-29 | 川普支持馬斯克力推的移民簽證：『我的產業中有很多H-1B簽證員工』 |  | 喬恩·萊文 當選總統唐納德·川普週六接受《紐約郵報》採訪時表示，他支援為高技能工人提供的移民簽證，這似乎表明他在這一問題上站在埃隆·馬斯克一邊，儘管這在MAGA內部引發了激烈爭論。 “我一直喜歡這些簽證，我一直支持這些簽證。 這就是我們設立它們的原因，「川普在電話中說道，指... |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zhi-chi-118888798) |
| 2024-12-29 | 埃隆·馬斯克與MAGA圍繞H-1B簽證的爭論：它們如何運作？ |  | 裘莉安·文圖拉 科技大亨埃隆·馬斯克和維韋克·拉馬斯瓦米因支援H-1B工作簽證計劃而遭到川普當選總統支援者的一些反對意見。 這一關鍵計劃旨在吸引國際人才，但也因複雜性和潛在濫用問題受到批評。 過去一周，在馬斯克的社交平臺X上，這場爭論愈演愈烈。 共和黨內一些人對拉馬斯瓦米和... |  |  | n | [post](https://www.patreon.com/u80682909/posts/ai-long-ma-si-ke-118888683) |
| 2024-12-29 | 2024年12月29日：美國關於H1B工作簽證之爭 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-118888476) |
| 2024-12-27 | 塔克·卡爾森每日新聞簡報：2024年12月27日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=ab596f92a33d416fa211b2773c6ed693&_e=uUhvkdq6ExT2Z_kLnCQb61phr6_MVrGMNex7-KKX9v3uySet3KCHOMSJ2xRYrnG3XaS9ngH1Xlyc3_L3QbhrZC8OHYDlklmJ6xkMCui-787jgiV-ZX2VYAeHtnxzGZ__V2-UV2OK_2fDAzOFZBo7Q-AhlA-JPXEpI3Wc_dF2_wVsmxTvr1PC7rUOg8QfFtUL2uS8Yfbh3IT14XU_F5f8m8veA-fvCBlFghksST1xk0CbizU_zQBzlw_EDpmJrB4lyQe6cHzR05ptzYKPw_32aKgZ991vn3Pawb9xKl_VxAQMKtBEt2OiDSopDIMZFMT684zN8PkH4Dj4Sb1Hzl4uzCHW2jsoRK5-sN2F__t_pgYFb41LfBVQyI0sBAAzSYfumcSJLY5_iiC7mqVzox4nUmVczsPNlTNMrZTsKMytf9y9s5TdKVQE-aydS71Ou5IzA3BYIRs21UHP8SPLqJVNDl4MevoYp69cf7inHanzi8w%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-118774327) |
| 2024-12-27 | 西方基督教復興的驚人真相 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-fang-ji-du-fu-118773282) |
| 2024-12-27 | 2024年12月27日 香港對於美國的重要性 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-118772868) |
| 2024-12-26 | 為什麼是猶太人創作了你最喜歡的聖誕歌曲？ |  | Eli Lake 今年，自2005年以來，耶誕節和光明節首次在同一天相遇。 我們認為，沒有比向創作了美國最受喜愛的聖誕歌曲的猶太裔美國人致敬更好的方式來慶祝這一“聖光雙節”（Chrismukkah）。 請點擊下方連結收聽Eli Lake的精彩播客，或繼續閱讀他的文章，祝大家... |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-shi-118713664) |
| 2024-12-26 | 塔克·卡爾森每日新聞簡報：2024年12月26日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=eac5c02b1a1f43e1bf5ffbfa80fcc58d&_e=YFDqjBE-lPwQ-RLEHOb2FUTpBdXDDrJilgIMNxS0xu4QUMP67n40xb827_A7fnJuqtLUmERNfd7yVljlVmnElenziSyum7uloAGCBuuhHzdHXxAqpk01oSzxNXGCVDBD0r7elF65EDkZ7IichmWdA1FeszCF7fRwgTl9BukxyYmsS9LKM_7hlbC6kT7lZ_2iADRcSFY8hpmSQ4VDWKBSwmqP22CFYb61c8U-T-nELbX7DOsdU--fM_Of9GxrcriqHIAp6-m83cTudeRTN4o9MvB1ga2SwvR0oEos467KVWWcRG-QQox6uDBCEx5wKERddrFOApu3jF0PVNKlaw8BElkIAj2D03U8rQb9Clj663DJaUWrSciVLUrs30hCQW9HAhjZsqbeVTTJ42rvNfKMPq5VI5ESlZDY-mF5hgwDrgBvv1N9fUA9SMkhoS9RawoEglZsd75IGnj-FpTiNTKUZwUKhvryqx_F1FIeqDOPFF767uYRGCBCyYwPlRDyClFU-HSshy45QLtcCZ-oBumZWA%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-118710469) |
| 2024-12-23 | 塔克·卡爾森每日新聞簡報：2024年12月23日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=39d214422c774e65b7c8864e870fadaf&_e=-0tSJnPhFko3dDIKVVFvFtm0s5yVM_lsF8BTEo0D6G7KF69XDbjGnrPh2p0Uw6ZUhCQJxYeO4s5wf8IYFlTVhYDOqhv2MtEaBSPzGhOEO7I_k6fK1V4wy0CkpcOVXqtIsPszmMGGWxz9grso4oGN1PpkCPcGHd2pe3RCbbL_sqxct87cVbenmuP1lxj3g-2chAbxRbgqA8TTu56ifij5wa4Ixnyr8LDT8cViUgNvEd-9dNJlAr0XT8Yq7kYuZR6ybiYkfcNZr0IiY_PdL3pDUDcHNVrza4VBsNfjDDsm-Og_ThJJ6ZoahgQ_eGRrxc-hDQk0XN8t67RUZx9gu_CgdKxD7oX1QqkQq98sT6rkUiPWwsRhOkqWSozVdkXapNsc7RBp-CxNgXWZrm4QANQRKkLoLmiiEZ3iVM-pF4o5wpVATu5xWsgAGP1Wa8jn7YCNEP4RirQMo9hjbt-KmhRhX6-D1wDC1v-PC75YubO6sYM%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-118538518) |
| 2024-12-23 | 2024年12月23日 美國是否會對香港銀行開刀？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-118537257) |
| 2024-12-22 | 粤讀特別節目——「黑天鵝選舉」：川普競選團隊負責人講述他們的內幕故事 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-te-bie-mu-118478952) |
| 2024-12-21 | “黑天鵝選舉”：川普競選團隊負責人講述他們的內幕故事（國語視頻） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hei-tian-e-xuan-118425920) |
| 2024-12-20 | 塔克·卡爾森每日新聞簡報：2024年12月20日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=5375f8c245b0431c90ec144305160984&_e=corKE6Wg11CrCk4v8KjI_hJ-gnxl0nU7OCE4HNynlNk35r6mcAL4VPPg1p9pXPetrAx7nqxz-46fWLMOa8rg5H4fQZCrMRD75zwKigM4RkRHU3aoGq4Q-463xxGrfEIfsi_Un3-SDBfmRyjbyJyKhhyDAJWdJ8PQupPDAu-NvjwGnr1FTm2FE7jghABSIqlzWxwxJL6XltUpyfQ-3-443vRUsVwYRe9zSNjL7818YZDo_xwb8bOadRIm9D-dClhQO6meDHqDTPa4s2ywTuPFixLf03xAM3-watY50DIil_5Cz3hsA_YeN_r2td7cOqOl_k3BCkeMhrPi9FhnvrQlVjgsGmUOnee8COa4IbsxYk6JcThbZEE6MP9eNwsuzcIAuGwPn4zF9CciQUWfXEoJPDmJMBQHF4SBnrd0hYonWVw%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-118358981) |
| 2024-12-20 | 2024年12月20日：國會撥款通不過，政府關門？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-118358296) |
| 2024-12-19 | 塔克·卡爾森每日新聞簡報：2024年12月19日 |  |  | The Latest | [link](https://chatgpt.com/c/6763bbd1-6868-8006-a2e9-bdb7e80a9f9a) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-118287343) |
| 2024-12-18 | 塔克·卡爾森每日新聞簡報：2024年12月18日 |  |  | The Latest | [link](https://chatgpt.com/c/6762e426-2c7c-8006-8826-0853576f4d7a) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-118229518) |
| 2024-12-18 | 2024年12月18日：展望川普新政府與中國的關係 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-118224250) |
| 2024-12-17 | 塔克·卡爾森每日新聞簡報：2024年12月17日 |  |  | The Latest | [link](https://chatgpt.com/c/67617666-33ac-8006-9134-ec7e7ce6158d) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-118154355) |
| 2024-12-16 | 塔克·卡爾森每日新聞簡報：2026年12月16日 |  |  | The Latest | [link](https://chatgpt.com/c/676026d8-499c-8006-a90f-4a0f34e0453c) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-118084308) |
| 2024-12-16 | 2024年12月16日：展望2029 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-118083307) |
| 2024-12-16 | 粤讀天下：2024年12月16日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118083064) |
| 2024-12-15 | 國語視頻：時代雜志采訪當選總統川普文字記錄 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-shi-pin-118030869) |
| 2024-12-15 | 2024年12月15日：重提一月六日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-118029510) |
| 2024-12-13 | 時代雜誌採訪當選總統川普文字記錄稿翻譯 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shi-dai-za-zhi-117936406) |
| 2024-12-13 | 2024年12月13日：川普邀請習近平，任命美國之音臺長 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-117905226) |
| 2024-12-13 | 塔克·卡爾森每日新聞簡報：2024年12月13日 |  |  | The Latest | [link](https://chatgpt.com/c/675af36f-1504-8006-b681-e1d4ede51073) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-117904989) |
| 2024-12-13 | 韓國深陷更嚴重的政治危機 |  | 吉田健二 首爾——韓國正在朝著更深層次的政治危機邁進，上周末的彈劾動議未能因總統尹錫悅短暫的戒嚴令聲明而將其趕下臺。 尹錫悅所在的執政黨國民力量黨（PPP）在1 |  |  | n | [post](https://www.patreon.com/u80682909/posts/han-guo-shen-yan-117896075) |
| 2024-12-12 | 塔克·卡爾森每日新聞簡報：2024年12月12日 |  |  | The Latest | [link](https://chatgpt.com/c/675af0ae-aaec-8006-9c3b-2ba630e54423) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-117832622) |
| 2024-12-11 | 塔克·卡爾森每日新聞簡報：2024年12月11日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=cb94ce9ff4034369937450b8603dd214&_e=eQvVcmQdDIGmeWMCZnyBxIWQlCpyb5qcaTbAuK16XNOmXPvyJ9XX_PPE1V9oMo9V8ubeYtkpmLi_foZjzIO21cBLgCB20-9ePI2za1T6cbK3n3bGKKoEZ5J-5w00wzf9qvwftZpHfLpq4QL4Mo6NOLI7ZOvD5EukJz5psbCZhhH0kwxUrxqKOoUWV40dY7ZU5W72PMqzcuiz-OTBB1CZviNDJnmCk6INh0ffUMiJOzADtCYMJkbCZCUZ30_foJOl_VQ8AqO_AACMmaNpi12hE-By7gp96YUf1ZvSqaC04JcqI77qqb2hxlwzcg3h-Wtr5gURIrFxo1DAgMg0eJFdBty4OGGWrlBRvMWHMTMUhRKK9u4VDLeEbI2lXVmFtiJVNHvLPTxXWRLKqSLOj3qw1iujCbVa0IJNXTUxtnU9NO8H78OgQ4wcEpF2meEIW2BH) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-117765773) |
| 2024-12-10 | 塔克·卡爾森每日新聞簡報：2024年12月10日 |  |  | The Latest | [link](https://chatgpt.com/c/6757beb0-af1c-8006-8f92-29edfdffead7) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-117690549) |
| 2024-12-09 | 用悲劇性思維看待敘利亞問題 |  | Francis P. Sempa 據路透社報導，敘利亞伊斯蘭主義叛軍已攻佔大馬士革，推翻了巴沙爾·阿薩德的政權，暫時結束了阿拉維派政權長達六十年的統治。 《衛報 |  |  | n | [post](https://www.patreon.com/u80682909/posts/yong-bei-ju-xing-117665245) |
| 2024-12-09 | 四年過去了，“1月6日”起訴仍未停止 |  | Julie Kelly，RealClearInvestigations 即便候任總統唐納德·川普周日承諾將“非常迅速”地特赦許多參與2021年1月6日事件的抗議者，拜登政府的司法部仍繼續逮捕和審判發生在近四年前的相關人員，同時反對因需要“迅速且高效的司法管理”而推遲審判的動... |  |  | n | [post](https://www.patreon.com/u80682909/posts/si-nian-guo-qu-117665158) |
| 2024-12-09 | 丹尼爾·佩尼因喬丹·尼利「鎖喉致死」案被判無罪 |  | Janelle Griffith 和 Erik Ortiz 週一，丹尼爾·佩尼（Daniel Penny）被判無罪，免於因“刑事過失殺人”指控受罰。 這起案件涉及30歲的流浪漢喬丹·尼利（Jordan Neely），他有精神疾病史，其生命最後時刻在紐約市地鐵上被旁觀者錄像記... |  |  | n | [post](https://www.patreon.com/u80682909/posts/dan-ni-er-pei-ni-117665061) |
| 2024-12-09 | 塔克·卡爾森每日新聞簡報：2024年12月9日 |  |  | The Latest | [link](https://chatgpt.com/c/67570281-1e7c-8006-9a72-0c44352ec398) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-117623089) |
| 2024-12-06 | 塔克·卡爾森每日新聞簡報：2024年12月6日 |  |  | The Latest | [link](https://chatgpt.com/c/67523a65-23ac-8006-abac-6dab286d40b4) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-117441428) |
| 2024-12-06 | 2024年12月6日 台灣式的民主選舉是中共的剋星 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-117438105) |
| 2024-12-05 | 塔克·卡爾森每日新聞簡報：2024年12月5日 |  |  | The Latest | [link](https://chatgpt.com/c/6751b1a7-d8fc-8006-a858-3e7558ffcfa7) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-117365076) |
| 2024-12-04 | 塔克·卡爾森每日新聞簡報：2024年12月4日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=23600835a7c74e73a71704bae3d2dfa8&_e=fjlEiSatQG7MtSRWSqWO5q_Z1NqJVxqiJDX1L7AnUCLrpnxvjwfvU6j62iWVnQ3MqxndvznqOAbQaDZUImmt-aaoWaKqgRj08cqb2yennREny4kkN_hdC1l2fMxHm_Serq7bJmPn0mCT-v7Pa7D6lL3P3YFBJ3ePI6mugOwPXPt3GCIasnfYK6lry5-ZVSu7i-wnebmxGI3l-ikDXa2Aq2iaSkwo3IccfnFli7C6zJk8zOE80kbRzX9i2RBB5eJceWP2K06ddNlz25R-Fz-QmqLNsmPDWFwTI5tFW9-aI4JLDJCZKn7Wh7fOSXT1kVrWi78Dkr2nB_2lxnifO-_VHs9LygTrHpFFcSOWh1_8sPqYBd0f_5N9wan4YzGYnk6aLZkr_F61yPKOfXL-CkCSfYLblu7xk4dyfD9Cdvr7prrEXLZnFsnVkAYk3PBWufLs9cyEATtEUyPjFgz9vCzTkw%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-117295941) |
| 2024-12-04 | 2024年12月4日：世界局勢千變萬化 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-117295234) |
| 2024-12-03 | 馬克龍邀請川普訪巴黎，凸顯權力正快速從拜登轉向川普 |  | 斯蒂芬·科林森，CNN 當法國總統埃馬紐埃爾·馬克龍本週末在巴黎對唐納德·川普大獻殷勤時，人們會有一種強烈的“似曾相識”的感覺。 在川普擔任第45任總統期間，沒有幾個外國領導人比馬克龍更賣力地取悅他。 事實上，馬克龍曾在香榭麗舍大道上的法國國慶閱兵中對川普表示極大的敬意，以... |  |  | n | [post](https://www.patreon.com/u80682909/posts/ma-ke-long-yao-117250174) |
| 2024-12-03 | 塔克·卡爾森每日新聞簡報：2024年12月3日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=a07a9356f78f4cae8e2cfd580bea2c6b&_e=Ca6YX6SHQSE91B6_prwJn7qvNca2OF6Uwc44FYTsjBiHgIr0soUloRFwcYvpXrQinx6W-gfb8bUgIdQeqbRexFSe5S4vlse2mYXWlfvKqkUBdCynuhL-ll-9yMpwWX1vDOhYokLvrrNFcAfImjVOi2ayJdNEvoHPUXMr-xUi-p6QJ7ZbKe9KDBOwN2X-enfdltBnlnpP_b88gi3LYZwp4_A_kJjTY5s1wXk6iIQLSCOPrpSy6gSeAUJ8pwL9T_aMg6lYfzDASVMMOd2COYUVOqD6zJWo9lHvK0sFG7fv-I8NI4cL-r1wbIIT_b7vxiqANC4pyrxixK6-Cmb7sUHeUmS-jhoFs-Tssa7XBXf2JiHN_aK7foSScOEFjFAuShvBA_N8UOPyxyXonSYrBLnd6eU-aQTrVSPqqjj9xZMPLyfvBkFyc2jAuOCykz5sEx-m) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-117218937) |
| 2024-12-02 | 川普2.0与下一次亚洲战略转移 |  | 伊戈尔·克雷斯廷 本文最初发表于太平洋论坛，经授权转载。点击此处阅读原文。 即将上任的川普政府将面临一个复杂的全球地缘政治环境，包括欧洲的战争和中东的冲突。在已 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-2-0yu-117194341) |
| 2024-12-02 | 亨特·拜登的赦免與理查·尼克松的頗為相似 |  | 貝琪·伍德拉夫·斯旺 亨特·拜登的赦免與理查·尼克松的頗為相似。 喬·拜登總統周日晚間的赦免——這一非凡的政治行為具有極其廣泛的法律範圍——使他的兒子免於因過去十年可能犯下的任何聯邦罪行而面臨指控。 赦免問題專家表示，他們能想到的唯一一個獲得如此廣泛總統赦免的人是尼克松，後... |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-117194255) |
| 2024-12-02 | 川普要求金磚國家“承諾”繼續使用美元 |  | 斯蒂芬妮·賴 “金磚國家試圖遠離美元，而我們只是袖手旁觀的時代已經結束了，”川普週六在他的 Truth Social 平臺上發文說。 川普一直強調，他希望美元繼續作為全球儲備貨幣。 他在3月接受 CNBC 採訪時表示，他“不會允許國家脫離美元”，因為這將“對我們國家造成打擊... |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-yao-qiu-117194106) |
| 2024-12-02 | 塔克·卡爾森每日新聞簡報：2024年12月2日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=83fdd793f1de4d5992ad0e0a11d11f76&_e=qBvhGwylfGCw6y1rTMjXaDn_oAjBA6cnkoSjk3W5dqtNsO4cU1TUpxciqAhnWG3nfZm86zuaiEuUS363kV1qO46xEfycV5ULFbCmqf5qgqMoN7wnQBw1T0s-q8y5KzyOHP3ZKCCz-QtA2Qx3Y2THuYQS8J6pnMTO9nnIWhJqaNzswYfxbKiJvuRnFJlyqs_lVwUn5TUZx9_fjjdxyD4Q9UwUfefzSXpbJxxBF00n7D4NJGYi1bVVP07r83qtqNHuuKa9ZVNQmOTp-g-XOOLNh6MM59BStNdEQ0GVedR4B0P_MmhPg6mJSipNESnqG6BuCYFSAjr0uJgg1GeJkNrDC25RkKhmNCjusKBJXoXrzRHGfFFKwBONtcR-vIn3QEGT_HIsPDAFUoYg6oTZD8O72uSDJPSw1P37gt9uvcMf1c0%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-117152739) |
| 2024-12-02 | 2024年12月2日：袁先生在台灣爭取支持 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-117150955) |
| 2024-12-01 | 真正的叛亂分子：聯邦雇員 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhen-zheng-de-zi-117117557) |
| 2024-12-01 | 2024年12月1日：中共政局與中美關係 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-12yue-117092972) |
### 2024-11

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-11-30 | 結束《1619計劃》的洗腦 |  | Mary Grabar 唐納德·川普的連任被廣泛視為對“覺醒”（“多元化、公平與包容”（DEI）和“關鍵種族理論”（CRT））的否定。 川普計劃清除聯邦部門中這種有毒且常常致命的意識形態。 首先要廢除的是虛假的歷史教育。 川普的首個任期因各種騙局和彈劾困擾，但是他在2020... |  |  | n | [post](https://www.patreon.com/u80682909/posts/jie-shu-1619ji-117050162) |
| 2024-11-29 | 塔克·卡尔森每日新闻简报：2024年11月29日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=d13c3191e0cb45c1b6205687176afcc3&_e=IS30hiaCT2WfnebBQyTSHJm4n8qKAuGfEjqg0ostMyCEPyr-jkevAOxiAiU7Wi7QC7x_l0fatvevZmM84AdhbQ5nEzJ2eiD0vY3GWfMCeqI9hh2GLF4eTWPUuw6sDGv8voMxIERJtA-BuIQKZFSWVUftrhBkZnKZaf1ckeJobMNFxNccunu0RSfX42p_nkNvofkuXlZ2Q6oScQqcVHnEQCdMyM5KsDxnQeOV1t-a6flfkcyL8IJrBQtYs8_Cs3fY6wKjMUzMz5EkB4AO3Zk8cCAz4TtgeDrAUf6TjwTAnzRpHcfcvoH4rzkykCNA-DBkX6LphFmX2pWDpltWPc7A82DkzNQHLYpBrGSy6SKWGrfSgWUp1F6WZJevYMQgI-qwGx2R0tPUAA8p2QLVR3k43A%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-116953113) |
| 2024-11-29 | 2024年11月29日：溫哥華港人聚會；國會立法程序 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-116952948) |
| 2024-11-28 | 2024年大選的餘波 |  | 維克多·戴維斯·漢森 選舉結束三周后，我們開始體會到選票所帶來的清晰意義。 它解釋了很多關於當前、過去和未來的問題。 以下幾點值得思考： 1. 即使是川普的敵人，也開始勉強承認他不可戰勝的事實 川普的敵人逐漸承認，他以一種他們從未想像過的方... |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-da-xuan-116887560) |
| 2024-11-28 | 疫情期間被封殺的教授取代福奇領導NIH |  | Victor Nava 當選總統唐納德·川普週二宣佈，斯坦福大學教授、疫情期間強烈批評封鎖政策的傑伊·巴塔查里亞（Jay Bhattacharya）將在他第二個 |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-qing-qi-jian-116887343) |
| 2024-11-27 | 塔克·卡爾森每日新聞簡報：2024年11月27日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=7891e7af963e447ea64b0d46ec2b1351&_e=uJKlL5qNLstzV03lXvIWc8sUANXHjx-7xz-RIv2mspGJx37zREN-cvw9yX5X9OIjVQNAHjxvPhcjBDmWvLZguO02d0hmWzFT-12Guki8w_Vw13uwqZ_pCtFBblKSAgn0mwGby1PrFZpfmqQz4WyeMdHrLo6P6FCgD2gURWPsYW08gM7AsppdknIgDgPtMtVMb3pLYWqGKAbZK4yi-Cr_k9D1GuH7QRfgkUMAX9Re-ZiOsWwFKK3tklNnma7aAbjyU0mx4qxfTzW9eeNtN1-kwjurrqIQkzkGxVWNpsRo4IgXF4gUPRygiHKLXUTvi6BVCD2iE6unPuRgBHdXZS7jtVR1RYX3KCBUs-5v2LGeTqftHPc6HLfTHW76xtbmcqUIpzXxwgCjPSm652HGdS9XFE4qMqlZI5p1uD2BYHjKQdeZ3H4sbvTUzxmNe0B0FzKW) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-116825424) |
| 2024-11-27 | 2024年11月27日：川普威脅就職第一天就加關稅，能否實現？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-116824582) |
| 2024-11-25 | CBS新聞民調：大多數人認可川普過渡期處理方式 |  | Anthony Salvanto， Jennifer de Pinto， Fred Backus 當選總統唐納德·川普的新政府開局總體上得到了公眾的善意支持：大多數美國人對他勝選感到高興或至少滿意，並對他作為總統的表現感到興奮或樂觀。 川普在總統過渡期的表現得到了大多數美國... |  |  | n | [post](https://www.patreon.com/u80682909/posts/cbsxin-wen-min-116725674) |
| 2024-11-25 | 悲劇的阿什莉·巴比特與被掩蓋的1月6日真相 | NY Post | 米蘭達·德威恩（Miranda Devine） |  |  | n | [post](https://www.patreon.com/u80682909/posts/bei-ju-de-shi-li-116725559) |
| 2024-11-25 | 法官同意撤銷唐納德·川普的2020年選舉干預案 |  | Ryan J. Reilly 和 Ken Dilanian 華盛頓消息——特別檢察官傑克·史密斯（Jack Smith）週一提交動議，要求撤銷對當選... |  |  | n | [post](https://www.patreon.com/u80682909/posts/fa-guan-tong-yi-116725447) |
| 2024-11-25 | 塔克·卡爾森每日新聞簡報：2024年11月25日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=b8efb30b1e5d4396853afde6ec0db5dc&_e=kYOYiTni_E1o3xrBpufxeSmxHAa3YDvOa4rGlg3yQpLhIsRjCuc_q2d0HdTBG7_3Ud2_n266sGgZJHHK5Fc1D6XO6V-UjOZO9qTsw2fpyxJHtNRP_fghrdP9bgq7ZQlhkTTuRQeQNXvnIEV0ULfHZk_TMV236LczjQFqUcypdeLMsb4sANwHKVV0B93wZcZUKa0lgeMVhzzlmKPjvio-8GfNUEMcQzOE_pXfa6Y9OFzdiRZw2ssXtmyNB_7Vefd0_mderUSVY2KC2o-6CEddifM2Jq0Bn5EZS9Wg3vBZ-Zhkh3rdOk3YF6_9tt2uCec2oS18qG8mW5cQBDEe67ixm74Rhn_2ndz6nSsH-wHVPiwpasArWw2al9gKlk210mV7AKNvpDmhbxc43gJ3k8UEZWOMq3KapFH1M8Z7RoF1BXwmpjX3vmJeFS3athbinVv6MOjSRi8t_A6_UkEeEXa0k2zIQC2t3W3b2_tNUoLhv84%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-116689847) |
| 2024-11-25 | 2024年11月25日：美元資產與美國前景 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-116689286) |
| 2024-11-23 | 美國的衰落與崩潰？ 還沒有 | WSJ | 大衛·馬梅特 |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-shuai-116599060) |
| 2024-11-22 | 塔克·卡爾森每日新聞簡報：2024年11月22日 |  |  | The Latest | [link](https://chatgpt.com/c/67409677-0a88-8006-8cf2-5cb64bb984cd) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-116509467) |
| 2024-11-22 | 2024年11月22日：俄烏戰爭局勢；川普任命 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-e-116509117) |
| 2024-11-21 | 塔克·卡爾森每日新聞簡報：2024年11月21日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=38d4d37a6c8d444fb3bd4e3ddd53f92f&_e=OcYgLMQXXaLxvu03465Hpl47a_SNMdKrEH_e7qPnKmPIn-xEsDmwSVSqcYOExH4SlCJsK7ZOOwPs6HUAD9FH3N0zCBaZ5YzucoDyTHsbtypwmsPT2bqTFbuNSz5O4hM3iaxqupQkJ1RcSgxgWUOwuunZNPJMe2D81GarWSGQGmxMZvFgmdA4BIkmm6nAtWu96AyvtvkS4j-_8carsHbvN_8Lqq-Vlvw2NzOazi8eubX2lvKM8baR8WzoDpAe200JHIEtn2YvLEQwBNA35iAl9hRWjjHNvRZyJlfeX779a-xyIHAaATaPYZA-VVzC8wkfR6iLjUlxfPhyIcC4ocXwSBVQWWJNGB6aeTFurrTnFUy-QmTmWiRkwirLE2DN6dtDcl1gMH0A_3k7JJiuj24-aQSYinjhNJlddJ2u2v8A9Oo%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-116439858) |
| 2024-11-20 | 川普重返權力之際，FBI面臨重大改革 |  | 約書亞·瑞特·米勒 新聞週刊首席調查記者 隨著當選總統唐納德·川普重新入主白宮，聯邦調查局FBI正面臨一場動蕩的轉型，包括局長克裡斯托弗·雷（Christopher Wray）和其他高級官員會離職。 據前特工和執法分析人士向《新聞週刊》透露，這將對這家擁有35,00... |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zhong-116417407) |
| 2024-11-20 | 埃隆·馬斯克與維韋克·拉馬斯瓦米：DOGE計劃改革政府 | WSJ | 埃隆·馬斯克與維韋克·拉馬斯瓦米 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ai-long-ma-si-ke-116417319) |
| 2024-11-20 | 川普內閣提名增加斯諾登在美國獲得自由生活的可能性 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-nei-ge-116417251) |
| 2024-11-20 | 塔克·卡爾森每日新聞簡報：2024年11月20日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=a661065865db4948b163ea9a0a577f2f&_e=ekfUD8DQ4dipvgEs8oKykHjouuY3gF5Wk7mnghrQLZPuEai9zPM90MD2hnDPFyuYmOrWlhUwVrpqIX03PsrlMlQpBvVRrP8icnCokYyl7wkZUl-PuhOWqp_wjfsDMVceNsMVGdg6jpvybgQaoUno7mn1ZLBXmu_KMkDvRaKbQfVM1-Ll02PE2D7cDF4v7kyx_JhqBpBYUV1vBuwe7lpGwwiDu_GOPI0VtClygmThx9W8WigGTt3rJsRZMIww2Ly5IoE4RhG_WDgg88qJOKYTBE40iz8t5mCv8b2E0gU6OE9TUUdGP5yZ5n69PGPKe-su_iZCFpjyPxV9kcM17KLvZG0ykJ34i7lfBvWtGojfi6Qg4qQiWruNyEtV1YiHhfDSkY7FLNuB6oRdTbaSBPEtE5O9gIsXnGnjaKOjzY8BNf4%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-116377601) |
| 2024-11-20 | 自由亞洲電臺粵語部報道：黎智英出庭剖析國際聯繫 |  |  |  | [link](https://www.rfa.org/cantonese/news/htm/hkcourt/hongkong-court-jimmylai-appledaily-politician-connection-11202024033923.html) | n | [post](https://www.patreon.com/u80682909/posts/zi-you-ya-zhou-116376827) |
| 2024-11-20 | 2024年11月20日 香港47人案及黎智英審判 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-116376440) |
| 2024-11-19 | 塔克·卡爾森每日新聞簡報：2024年11月19日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=835be53eab5e468cb2ac0e74eec5fdbb&_e=TGv4aBX1eV522vFaEZ0hXqtoZhFT5Tg0x73jlddf7SZqoHVra-Equ3-QqPTx1KuP0Y_pB0agtREyyXqBcpo1O289MoEhtu5hqU4zmaqMZ9pZNVSDTZVo50_tLiDQs1BOcFdMbAQ1ugETQ5cYOYHR3LsUQ2-8O4iR8osPI9oW7lZwJgF8hpUSPRl9GKC9UY058-cikqJG9YIJZCzgLyrxQpfFki-uPu9qjgjXqqhmpAYnpA-TXkuEh9gM1F1N0r__exyEEdDyY5dDQBR7Ryvr7AFOhFN-G6vJYo166MxHtCnOTqSt9SnbGfPTVRdfyh1gr2PLBVgOa-eLgUNBgA2-afN6lALMSLBILXZqYNrrSrOMhKcUzHXFna8Z7KDfiwgF2Hm6MVLRTiJuwowdvJvPb9Bxjv_Rqbm4FpixpBqviWU%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-116329319) |
| 2024-11-18 | 自由亞洲電臺報道：戴耀廷囚10年 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zi-you-ya-zhou-116282634) |
| 2024-11-18 | 潮流正在轉向：綠色精英正面臨挑戰 |  | 喬爾·科特金 ——西方公眾正在拒絕凈零政策的自我毀滅性和使人貧困的措施 這是一場無人關心的全球氣候變化大會。 最新一屆聯合國氣候變化大會（COP29）目前正在盛產石油的專制國家亞塞拜然舉行。 雖然少有重要政治人物出席，但各種精英、投機者和媒體蜂擁而至，希望從中獲得更多的... |  |  | n | [post](https://www.patreon.com/u80682909/posts/chao-liu-zheng-116282005) |
| 2024-11-18 | 塔克·卡爾森每日新聞簡報：2024年11月18日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=80ae3526704746b9a73f79dfc23cd448&_e=CzkXkDG70_qwZKsZrIKXla5Lf4eA2Hk3z-8YHNbMnPxX4hJd6craNonS499OGnESamYpVsDhnnVTItuqqVcGshRLF_w6kHcsF8EnmFXCZMTFwXb1zQdCf_jWA-9HhxMox-OUsbySxALiP-cJnsqxhAhstS1BKhPuc_PSOy16N2ageHyUlYSFP42y59D7Tlb4GPLHtkRoTTUei4vxBhfVyRl8NBDb-kCGkEjCVsLM2msjScSv2qcA3sGkMqcvrKJIwqCf6ixtEfiOUsWrJ32nu3r1iliP0YpKdP-nM0petntZxiAllqpbO7pIggfwjqqSif09zUsm_2XTJdNv7uLTyezDaVrS9OtDLbqYpz71kWxhEfRYeEaQHmpq1FlDhVQMqV_NCyoYAm5zRd6sXqgkgHhi8YOtCdq9eGMbzMoC-Kg%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-116240709) |
| 2024-11-18 | 2024年11月18日 美國對華貿易最惠國待遇 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-116239896) |
| 2024-11-17 | 2024年11月17日：川普對華政策 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-116183872) |
| 2024-11-16 | 民主黨的抵抗運動正在消沉 | Politico | Michael Schaffer |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-de-116152715) |
| 2024-11-15 | 阿根廷總統米萊11月14日在海湖莊園慶祝會上的講話（中文配音，中英文稿件） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gen-ting-zong-mi-116097997) |
| 2024-11-15 | 川普任命一覽表（截至11月14日） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-ren-yi-116091915) |
| 2024-11-15 | 塔克·卡爾森每日新聞簡報：2024年11月15日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=cbcf63f2f077432291048e3f7d676f14&_e=SwSUohAbWS9Iu4UGcIE2jiZFDXK31KwrLbxis242OuM1v_SBaYdnnESsYeweyV6LQLjMQDnzCCl9fFjWpQbadO8sCb6LbDijNIpFN3y7M2D0Z7I-CfeNcdvu9s8CIbzas6fPCDajQp8IR4AXA6PFgN4MPWfiYJL2FkY6l6kedv9MNr1zNwRLsqjektrmKF6yWpHUexyPVOoncdtriRGyMBfGoYMFF8pb1UNwdapWOqMRDW-15DRsHVGO3Btk2gfv5Cmu2DchCc3pKtjy2Zj1uyDFI1jHSozvSfHILpCw33y57s3252xsXs1RtHx9MKmvgGKF9l6ybwXg362kgmoOcv88c_6iD0U9alLvIH3aQk9cWlib1VcDuM4z1DltH9oKL8gfWm3nAtFadukDK_SVhvb6uT5DKwtXjo19c-XnR2j_PfElgusUQ745MvZU6fNfsziVdeIUEFJatvzkOpPH-Q%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-116063673) |
| 2024-11-14 | 塔克·卡爾森每日新聞簡報：2024年11月14日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=602cfb6fc3744ad59bd5bcf8ebbd8844&_e=TaxwoDJNy9PZ4k0mpO90Mo8wh4HFZQULFzHFkG02zJp9Lwu_oTIrKdgTIy8GMvZURbH_UmgUixuZd813PrLTTAP3LgDgALiBxUZfKkZvplKhU726FX-wNln4JcR1faZ-0VRePMpLh58b0KZMgAexyGHNwPKYnHDuadh77A99oO4v-lwIhmqPFopLCWreXRkojJBU9j-gycbZPNOf9ewy4EvN-IjuQUZyBfgRtN5tUx3pdURUV-lJIEtYcd1xxWQI7lF8c3Y8Kfh6D2oPUti4j-J5vGNeG_5ljF7tWOAWNdZUegUZxNQE4bFV5DHCxjjOtd0cvr0Etun8ui-Ag59HwEa1bE8eUD85xlkLzXVnWtkVtD-OYkomjqcmVx32wwCdSJ1xFh6c6H48oupgYAX6_YOIr80ThY50Or1dPOt3hevCFYr-L9j6k8W50gmQCsEX) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-115992821) |
| 2024-11-13 | 2024年11月13日：川普挑選内閣，清除沼澤地？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-115930592) |
| 2024-11-13 | 川普新政府的十大優先事項 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-xin-fu-115928840) |
| 2024-11-13 | 塔克·卡爾森每日新聞簡報：2024年11月13日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=eb41ff158fd14310a0ccee8916837c2f&_e=d76WlRtplZAyLvjG2-F5z6Di8Ue8k8hVqpaK4VE6YxqWycsa8sQmvRtpm_egg-0aTF-4gi_cizPx96MB5DoAFRzn-vCh4EodPl9J2EH2niB9Ll8RqyiV-367srhSg9eLvmE-j_gmrvX_YoQnK9e_2Yk4dV1X_kqdSw06hC85iHk4mf8INSc8zTEgpxXJhKu3dMEvsoI2mtAS9HP48WZxhRCHUtrjO9oUC3eTdGHhPg3kN794c_DRTvSoAXRZ8rI1H0_uEEpQ_5u7YGEako4R3axgGjQY3g85iLs1Ce2MjbGlqFzCZhk81M4LpDuSfXLtWV_1fggeKYWYbKpxwAoroH_RHNXiSyD5RjCnE1mX01giu5Y9LdkHxdRDhgAiiA0tzEuBm-nR6ZH1Kyx1TyleSTjqkDZ6MP2pQzVvSG3qupryvf751x1X3roOfpmJ4HjVOyCUg7_l5LCq0ppylnCwWpeGbju1DWxaFx-_oYU6zov2r2oOaCWMHUbmzw1_ofWH) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-115927113) |
| 2024-11-11 | 消息傳：川普將任命魯比奧參議員為新政府國務卿 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xiao-xi-chuan-pu-115829668) |
| 2024-11-11 | 川普確認紐約州眾議員斯特凡尼克將成為駐聯合國大使 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-que-ren-115793317) |
| 2024-11-11 | 川普如何摧毀奧巴馬的遺產   ——當選總統承載了牛仔精神 | UnHerd | 大衛·薩繆爾斯 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-ru-he-115793160) |
| 2024-11-11 | 2024年11月11日：西方左翼思潮起源；川普是否能幫助黎志英 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-115787487) |
| 2024-11-11 | 索尼婭·索托馬約爾大法官預計將繼續留任最高法院 | WSJ | 傑斯·佈雷文 |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-ni-ya-suo-ma-115782168) |
| 2024-11-11 | 2024年11月10日 川普新内閣 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-115781884) |
| 2024-11-10 | 鍍金時代的復讎 | City Journal | 特洛伊·塞尼克 |  |  | n | [post](https://www.patreon.com/u80682909/posts/du-jin-shi-dai-115729636) |
| 2024-11-09 | 川普聲明：不會啓用蓬培奧與黑利 |  | 羅傑·斯通 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-sheng-115697504) |
| 2024-11-08 | 卡瑪拉·哈裡斯如何花掉了十億美元 | Washington Examiner | 蓋布·卡明斯基 |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-115645226) |
| 2024-11-07 | 川普「封口費」審判法官在選舉勝利後考慮撤銷重罪判決 | NY Post | Emily Crane |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-feng-fa-115576771) |
| 2024-11-07 | 卡馬拉·哈裡斯競選在最後一周欠下2000萬美元債務 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-115576678) |
| 2024-11-07 | 川普逆襲 | RealClearPolitics | 理查·波特 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-ni-xi-115576607) |
| 2024-11-07 | 塔克·卡爾森每日新聞簡報：2024年11月7日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=db9f92c81324455785988ea6cc22fcaa&_e=ciouByp4VZu36au5JsFc2lh4ObkSLfEN1LIwlCcVPnBmSR7_GCNR53PwA3MWjsQHW5CTCF0OmlouRxthG3HSzmi4rxvH2q_wZjuNuWhR145UXgwUX-78xhrmdSdUoXzJYMa6dngtFjZVpK8LvEagcS5Mynfv04PTIdRYMGbhhm2rESr49lHyGq_VZzXT2QrD-unfjInjF4amLjCudHX7KSGmIlcHrAN61ielVLNqSHmwNl81dL_cbIt3DMIbKxRZba6emRlDOM4z9L_YO4FW5UOSQFqhop86yJ0YwsrirRfLt__Jayz5xoLhnlYrjfmT9AN8_o3JsXMNSqkFsl0kMwkt9OH8gaoGxiwwoOkuL4KwIX8YS_bis-7Y3aPu5gy4MjJsqWn4z1DERBAmkFOeP1H0oB7P8bmCJzxmfa9uvWc%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-115547642) |
| 2024-11-06 | 2024年11月6日：川普勝選 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-115496511) |
| 2024-11-06 | 塔克·卡爾森每日新聞簡報：2024年11月6日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=677b5ff9d02342c7846fb672e5e51775&_e=I5ln4xQ4C-7_Nx_hUmppWu6aNOHAocLg4iqG_QlaEQzHtP2WsoF31dIc0K6XGjLJ4i8KuIj5HW9ZvFnUFiLjjzXBU_eCRgauRzP0UhG_-GpOFdwwNVRpt-0856vN-UsxQSRUPOjk9gLQUyUerxWsqEwmkAi4W_EVthVeXiCEVwZCRhB6WWd5GtD_4FD2Qp_1_WZhB8pG5VpmkkyiZQnJQH17KsjP3VJwhjv4GPsl1Kg4XGFUN_LZsGItlVlqX-a7ejSsEvmrTet2q-hOyTUUTy_dT1Mls2QgqiewSPkzWqwxCHx7FvfSjTMHRxAxbw8dgQxKsoMZkDznhrPPm47cQyzQgDAE0jqn39YmHvBBo-SBMlQ5LyY2F6r-4-5HCo4k-9xlqGPZTqgwEwI2RQj46nwJP35RLGem-3_nos2Vo1s%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-115476266) |
| 2024-11-06 | 大選夜直播：從晚上十點到凌晨三點，見證川普勝利 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-xuan-ye-zhi-115475496) |
| 2024-11-05 | 2024年11月5日——大選日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-115432141) |
| 2024-11-05 | 塔克·卡爾森每日新聞簡報：2024年11月5日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=38b2cfa09b4e4763aff75c0a2d4ee52e&_e=lgIjr0iDuxj5HllZmeuUs02enNoo75PehwA69HCQpiYdCcamzldyLxPtR3Matq658BTO-VoEMacO6BhxNss9Br4Atd1ztdPQvq-PQw-mwyheJNyekBA0NrbKskg9OmTzcSZJ82x0fktci4uKdWGX6PCh4i5rBL1FPLFslI17YtcxMvxYMNmzhZU92Ny93ifNI0_BO7Cbzh6N_MGZcAmbBgrd0Mv8piAAGgni3gZd1rPLrOeLvVd0VkVowKDM23k3BjuMMf1GfS4oMD1N7pKO4kI8rWHTwpXmQpFRybUEUNAiFsocBiB1dirhJrweMTLGowY-eOd3Dyv-epiyJTuqy-JRjeGLje13TslythK3F5hX4fMlH7L0wYBnXjOSfeRCCZA163PyzaAv4fr_ICOa5wfycxoQTbqqspBR4vK1YEewOQqLYeEwRsle--aBG9maXLWUtAgtd5zZiMnTt42V8s9Pu5v7aRjnrMMORhBCJd8Rh3HFZw4mDpa8wX29MjOyd5PPtoOc0Wk1hn_fA1ekdw%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-115412051) |
| 2024-11-04 | 這場選舉很接近，但我預測唐納德·川普將贏得選舉人團票甚至普選票 | NY Post | 亨利·奧爾森 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhe-chang-xuan-115370068) |
| 2024-11-03 | 2024年11月3日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-115305704) |
| 2024-11-03 | 訪談原聲帶：因參加一月六日示威而被監禁三年的約書亞·海恩斯 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fang-tan-yuan-yi-115279352) |
| 2024-11-03 | 2024年11月2日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-115279253) |
| 2024-11-01 | 2024年11月1 日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-11yue-1-115163608) |
| 2024-11-01 | 塔克·卡爾森每日新聞簡報：2024年11月1日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=dade8f31f8764566a0162190bb2a8135&_e=oFucVnGGVlLUGU8q_gI3SRWApJKNfA-bAP73Y0cN5vc53754RTTTcSxmi9oOuyqzSDYIEplRVGsUq6_suhIo2-0zhxkSVch91ATtuzA7fyivpmg87QdM3Duzpguf_Kk2XcMk5NOjRpb-KIbcKWTh1AMGhES9fnjqOp3DN3Br-sxGbRnZDODdkrKfJQCuNI5Qa2Y2D7ihzTSGZ6WmJoVC7SJzth0lB7xWJCGT8EU76a6pGXtozmgOtxruAomCFfn3-Q3sYaiS6tRgujnDccWwV1Ba-dONI5sTp71NKlN17ULBr1kETBzO_VPzEpxXAAIFWaW-uWlzRTnK0-nEMtKhZyC6swfL8-hlyiNy364TPD0%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-115153340) |
### 2024-10

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-10-31 | 塔克·卡爾森每日新聞簡報：2024年10月31日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=6fad071e58dd4dd29a46a1d4e56d9ab9&_e=s8wJj4dhJme45A-YkAeCV3pT4S9iOXTT4ItVUoBaiDdp2339dzC-ug5ZH3bEoiD1EDiz3D02L_4EH0XMhSg5-rqZsZeI6vut8YDcvmA2URA2I9LZVC2rJVNNDFHAeVfcvuEMiK_j30I90MNwhpt347nPLImQuVqWqf4sEXB_002yvZgYjO_eKVVVxrW5PG4GQS4XPKX2vkIoMkm8fbpnlFLQzoGSNObxLJ5Vxf08FSbKLxCO1RNgJ3pidNrgbmMoCUiAUbJPB9DaqFPL52cY1Pi9FAUYGB1mNlmeZFw-e9f-YQM23dVUN4uxNgeBNctiH7MV3mf2xwLLeuan3y6D80QJoALuyWyxB3GynN2fqWCNcXuAuPNGijM8BhKDHEpDtEuEcCxGeQE7l1D5kGuHg8UCflPeyrcwU0GCVc_ru4B9GNnBC6xznKhdXyF8GSnYvjjzYSWMq7lbU8dcBd1jAw%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-115077011) |
| 2024-10-30 | 2024年10月30日：大選最後衝刺，媒體倒戈？中國政府期待誰？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-115025237) |
| 2024-10-30 | 塔克·卡爾森每日新聞簡報：2024年10月30日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=566430230f934f39b2813f69a48de73d&_e=PZ4JfB3U8q1HAes4MQcY0ArKoZMUAAOuUC7i85gZI9p9tujjH09sTLAjhNgqIHZwB50rFeGk8j8N0RoELvGePfpdI7sMbvYHwgs5T7BrXMoHgkM4BEJdKDCIuBv48ipZB5AXohEgpRjxpI0Qs-j7LlLSfvZiGhhYuEGbl7d0HR2wj9CnaBqhISnEqfgLgGNZci-r1-ReZN6XZjmL9lj-rBC4I4gjuVFs6Y07IAYNu_MF41FhQV6iWetSb54X2izHqg_6ACeqdbvGGIdc1posN8hcNsX7gsMBpxIhsmfawRCFHMYAqtNhl339Cn1_oxjI6NpeLA287ea1RJnNGRjlxoWl99c2k1jibngJAta1GPFlzIpwhrjAVuqE2PkCbqYoMM-QkAvD99dyl5qdiWcaYeydKincZCyG4JMXiDtNVbeEQ5ByJ06ukmwMgPYKk6ri4_mYL2CJ6DHs6V4KspXcbQ%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-115004977) |
| 2024-10-30 | 2024年10月29日：大選聯合直播 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-115002841) |
| 2024-10-28 | 2024年10月28日：美國大選最後衝刺，麥迪遜廣場人山人海 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-114871288) |
| 2024-10-27 | 麥迪遜廣場川普大會講話——萬斯 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mai-di-xun-guang-114844297) |
| 2024-10-27 | 麥迪遜廣場川普大會講話——拉馬斯瓦米 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mai-di-xun-guang-114844213) |
| 2024-10-27 | 2024年10月27日：大選最後衝刺，川普人氣飆升 |  |  |  | [link](https://www.donaldjtrump.com/events) | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-114809014) |
| 2024-10-26 | 川普的勝利將是人類精神的勝利——中英文版本 |  |  |  | [link](https://x.com/TuckerCarlson/status/1849255533921829310) | y | [post](https://www.patreon.com/u80682909/posts/chuan-pu-de-li-114786576) |
| 2024-10-25 | 華盛頓章魚——吞噬美國首都的官僚體制 | New Criterion | 詹姆斯·皮雷森 |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-yu-114729740) |
| 2024-10-25 | 塔克·卡尔森每日新聞簡報：2024年10月25日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=08adbb52a28942c885d57cf5f84a2aea&_e=j_jfzv7P9SVYYx-9K4t3m-DCqGvuF0nSd3hvSgaK1rS0AN88orhcO4MX8rnbebUQyysSLQGgsbN_-ov1gcxu8eZWZWtLFO7MqsHZT2eIYrTwfRQgT920ouAB8LWCxz8dxDelw8kha0JiIV0pCk-6mIvGjZAOvYBRNBCjv1pZdg53OX1SbtJ3d75e2NYZVEwOmWeIJroFKhcni684WlQj6gvQt35MzpsQ-XnH1Ia32cF9tvIazCIjdHjGOzPQW51Q-5u2kOLqeuzE4yIHX1hrTS5xQSGRBq5gSCqtNRyVwQaKbEZc9V7gn8uDIoJgmawG987hNtQhLj9VI5NjG6uFyOn1EhUPu4qsov6_l7nxiJkZ4EMOaHmqsWlB4IJHNaLhtyCLDFxG3BD5yd3hzY6M4JamSMP2cnbefIgc2Yg8UX1KNgTDmf-_u68172CgVNqs) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-114689326) |
| 2024-10-24 | 塔克·卡爾森每日新聞簡報：2024年10月24日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-114622696) |
| 2024-10-23 | 李南央龔小夏周三時評：2024年10月23日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-gong-114601311) |
| 2024-10-23 | 卡瑪拉·哈裡斯的有影響力的大金主 | Washington Examiner | 加布·卡明斯基 |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-114584195) |
| 2024-10-23 | 民粹主義信息的優勢 | Guardian | 達斯汀·瓜斯特拉 |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-cui-zhu-yi-114581935) |
| 2024-10-23 | 哈里斯的時間所剩無幾 | Politico | 喬納森·馬丁 【作者简介】喬納森·馬丁是《POLITICO》的高級政治專欄作家和政治局主任。 他曾報導美國各地的選舉，並共同撰寫了一本關於唐納德·川普和喬·拜登的暢銷書。 他的專欄記錄了塑造美國政治的內部對話和主要趨勢。 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-si-de-shi-114578185) |
| 2024-10-23 | 2024年10月23日：川普將關稅武器化 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-114560854) |
| 2024-10-23 | 塔克·卡爾森每日新聞簡報：2024年10月23日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=737844e8e34a432cadff44c0b645398e&_e=P6z5RcmqJz1klzaz_CHBY8AlqPyC9ZcG5X6nnXsOJrsoKu_5XnwefYWTFtoXXhFFTekTYXMHyBwl48fOspIrdWFw5kJG2qU2DwDpkbFBJOzq0rLm94buLQG-8_M1UGuC7xO0pvbLbP6wiCMh_JIa9UbZZIQkdqnpUOOrSPhH3zjG3hd0fdTGbwvl9trMSENsI6fUqqsQN_gsxE4mXtbO8pMk3FiDXCzY2nAU0tuGLsILjszc9BWlIR149FFkgOR37QOnmv7OGpPsOKXsJCr7njgvYBG8ZxBEZ4xXyDOayHAIeLY5cbwSpddUkRTufIrlAqGiNgpyPa0ZEbajjzLL4x_ePN_6xVB4kWWQE8LToVqNrz9bvy6QL4HW11F2IBIjP4nVfe11YcclQXVunO5CJ1CkHpKsgMP-G0RZLXO644idfgFgr0qvLaHuJp7mWLpGCr4Hkj7HgX8wNSH8vF_qnw%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-114555772) |
| 2024-10-22 | 民主黨圈内人質疑：換下拜登是否錯了？ | The Hill | 哈蘭·烏爾曼 |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-nei-114521119) |
| 2024-10-22 | 哈裡斯和民主黨人的假裝遊戲結束了嗎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-si-he-min-114511243) |
| 2024-10-22 | 川普會在2024年再次超過民調表現嗎？ | RealClearPolitics | 喬納森·德雷格 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-hui-zai-114509149) |
| 2024-10-21 | 兩周後崩潰即將開始 | RealClearPolitics | 弗蘭克·米勒 |  |  | n | [post](https://www.patreon.com/u80682909/posts/liang-zhou-hou-114455680) |
| 2024-10-21 | 共和黨的幕後操盤手 | Daily Wire | 瑪麗·瑪格麗特·奧洛漢 |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-de-114455483) |
| 2024-10-21 | 塔克·卡爾森每日新聞簡報：2024年10月21日星期一 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=0b2af6b0cda3472fb453f31503839a84&_e=_r2K90UwluO1vzfJmh85cyOiIpy2frcsweNFOr5xsyHhy8FEvum2QXGJlqaRrl0Id8v1eZb-2RJWKrAfMSWzQgCLhtVHtoZEh_v7Ct-hNlIObXIQS6HOIo3Hvhgfvd9R_26BApuHSFGbGL1r-WcG9i4tqwT_WQVpZqUmvMZkTXqImGozQnWx87K0sgP83e70X7MmTS0KlPJ7EnRIRseMusL0HIyQxlaJgp1to6Adw7C7AFUSK00oKNNfp9TUxLnErGu8LPysh-kI9xNXcX6W6kndLxGFW9Pmx9iGBLHsWvXqENV_iN3B4oBhbCHKyhkJZfjUwYKaHltgz0IzGmkMT4ivCJd21St-A6Ewq5ve4UUtlI1Nszy7C6EcFa8Qfh2Csyb6AzG51eHSGkQukCZj2Gr0LsbVL2xYzdzv5Wk4XSgHDd3M2dVMnPFM-LTT4Ypn) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-114419849) |
| 2024-10-20 | 川普將以壓倒性優勢獲勝 | Telegraph | 羅傑·金博爾 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-jiang-114341387) |
| 2024-10-18 | 第二個川普任期與各州的關係 | RealClearPolitics | William Crozer |  |  | n | [post](https://www.patreon.com/u80682909/posts/di-er-ge-chuan-114281208) |
| 2024-10-18 | 多元化、公平和包容（DEI）主導財政部 | City Journal | 克裡斯托弗· F·魯福 |  |  | n | [post](https://www.patreon.com/u80682909/posts/duo-yuan-hua-he-114280855) |
| 2024-10-18 | 賓夕法尼亞州一團糟：哈裡斯團隊內部相互指責 | Politico | 霍利·奧特賓（Holly Otterbein）和愛琳娜·施奈德（Elena Schneider）撰寫 |  |  | n | [post](https://www.patreon.com/u80682909/posts/bin-xi-fa-ni-ya-114247083) |
| 2024-10-18 | 2024年10月18日：競選中的美國政治幽默 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-114246915) |
| 2024-10-18 | 塔克·卡爾森每日新聞簡報：2024年10月18日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=c80c074696974bed95fec7a17313fd90&_e=B5aFJGkmYBK23bM-v-jM_KmkkdRjN2g797szv1R-p9XffxnWRB9FM121IEfoHUSHxajdDsLgiAGIP321g4uxftYShU1lmLscAheqWL5IGnv0kxR8pEsUG3ieKJomQsVhjDaf6GYdqkVOcTtFlgLJVaweZ8rJf59AC0gIdYSI1EvpaKkaZaWMg4frv22QoPrA-Ykh9w41l0x6MLIEUB8gZVBioZdCWO8oWmCJiJvtyOBa-5sDSjzvccvv1Ab_UMFx19KqbQMbcwd329mzU44A9rdcsS1h8Xi2FS__T_00RcptPQ54IJm2lo2Bhcc78gKtwPNRFOPo_SivkULFbrwYfpWQ6hXlQGkRwtwet1DdOtj5HbVVrRv1ytBlSIm8KSN6LWOLuVFQRXGVvH8S3uetkdV24ZzVs5_Xn4YUTZY83K9icP3Z_KbDGUSP8YFNS1JVSOJtwZvu8OT0v8DiD896f51sEkPRPYuiWwTZ8ZqIA7d1Gv2juRsSSgJdFXdMn_rh) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-114241238) |
| 2024-10-17 | 塔克·卡爾森每日新聞簡報，2024年10月17日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-114177140) |
| 2024-10-16 | 進步派正在推動一個建立在移民農奴制基礎上的經濟 | Newsweek | 索赫拉布·阿赫馬里 |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-bu-pai-zheng-114138742) |
| 2024-10-16 | 2024年選舉中的已知未知因素 | WSJ | 威廉· A·加爾斯頓 |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-xuan-ju-114137076) |
| 2024-10-16 | 2024年大選：男孩對抗女孩 |  | Rachel Janfaza |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-da-xuan-114116752) |
| 2024-10-16 | 2024年10月16日：美國大選最新時局 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-114116576) |
| 2024-10-16 | 塔克·卡爾森每日新聞簡報 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=e1bf77d96e284e3182e7c336e3108f08&_e=-dpIzcIUb1bKMcnW2l0_Vv_Bk4R6M4rnuRU_5JC-2LDzWgtHZXU5jOVLbIPie9h1KNCP-B6Jbso6H0MEVq0YAp1z9qRekHDQXWqgBWlrzp9ExYeEAhjEbudnMUcuq7uABWjM6belk1hQrZwCGw0oWyxFEx7tYbfPRO5us9dm9tHhxdKVPXGVAFLo1afkFwFs-rab_KHjPf3Pqc5LKS_CdTnfmMZmpXu3vLz-PtsjURSfxgJVm2ur-oNCYp7D-Y6aexPS2tr2g3Genx2ASYcErq4PwUg2ERk1Ocd7CK1QslJSoMTl1eWb3FHz4thFBiyKONGiT3cCKO18fTzd4mIsTZ4Ahhxlw5x1RCVAHOAgEytPBDsYyHcH-08cdPktKSgcrxHixvr3ItV-L6ePugZFR-gwbReggAAuX4g_0Y0gVnFFUhgZnmNn2En4uknoilLK) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-114111016) |
| 2024-10-14 | 拜登破壞哈里斯的總統競選？ | NY Post | 多瑞·萊瓦克和裡奇·卡爾德 |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-po-huai-114009962) |
| 2024-10-14 | 競選形勢的變化 | Washington Examiner | 拜倫·約克 |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-xuan-xing-114008964) |
| 2024-10-14 | 2024年10月14日：川普和馬斯克聯手創造新時代 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-113986001) |
| 2024-10-13 | 2024年10月13日 美國選舉的成本 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-113919701) |
| 2024-10-12 | 人口減少的時代：在灰色世界中生存 | Foreign Affairs | 尼古拉斯·埃伯施塔特 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ren-kou-jian-de-113875600) |
| 2024-10-12 | 華爾街大亨比爾·艾克曼：支持川普的33條理由 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-da-bi-113874389) |
| 2024-10-11 | 美國的民主是什麼 | TomKlingenstein.com | 羅傑·金博爾 |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-min-113837865) |
| 2024-10-11 | 左派新話語的真正意義 | TomKlingenstein.com | 羅傑·金博爾 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zuo-pai-xin-hua-113804808) |
| 2024-10-11 | 2024年10月11日：哈里斯走下坡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-113809468) |
| 2024-10-11 | 塔克·卡爾森每日新聞簡報：2024年10月11日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=8721194e42d1462396f26b4c5f40a108&_e=t-6us-khabgAZ_exBG5isFgyIaEDSktdAXfOyObIPTi7c8P62NNwS0ruOlDpj3GGzOS9KwKZOEPSiZb8V5_svG86zqmPoQ4jOnF7KrrUz3egM747R2GEHHCtQnyX1Q5KCMHt-UO9fM7wq9kv_U7Tn9eASpXoh2SniyqV0wtN5hSL5UShe5N1HVxvaIN_mBF-s70dWleY30N0_zuwk1VbnDFHG5ag2hyprEpN62tcTik0C7LEcfoANXZLH3jX4qefOt1QfvEARmFUnFsTwvH9dyQB5dsMQm6rIGLm8zkGckX9hZDyeWpOirOpYO4cMYLorcWiTrEOoVunbYF84eJt3eJkkhYRr8OzpdSF3eM9hoPNzcn0xIKoyReTXprgM_S4mnHkMh9A3ckfqyuB-bNgA9EbUpoHd736dKv4bXfGBSnU_c59ih-UZhwNTJwt9IOI) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-113803717) |
| 2024-10-09 | 卡瑪拉·哈裡斯在《60分鐘》採訪中無法回答基本問題 | NY Post | 丹·麥克勞林 |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-113710749) |
| 2024-10-09 | 2024年總統大選的5個關鍵數位 | Fox News | Arnon Mishkin |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-zong-da-113710660) |
| 2024-10-09 | 2024年10月9日：哈里斯接受采訪答非所問 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-113680381) |
| 2024-10-08 | 卡馬拉的墜落 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-de-luo-113605726) |
| 2024-10-07 | 塔克·卡爾森每日新聞簡報：2024年10月7日（中英文） |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=cd2af28d60084037b49e9b85ad7fd373&_e=-FYF8QqDPpjteRhAr5Er3WeZXjpRyVm3ucGxxwoFMo6YD7mSrQ998dNlT_UEQnP8BuzdFJkT5Lgf3htimVCi5b8_uoMebFA8rDn12u30aGE7r2cdd3oo7NdNy4KIRfdC7mYfTDmRrnA4iA9MuG31PuV1FSrbFlKhsbSnfjEE2BzvLnEm6LiPzZ1a665p-Jdv68Z_QFxmRGykxlP0jh29KUWKoNXiMGvBl7Y-WnGt86H65HfcUgbk3QhTHufqpI64j6wI10fPSAX1ps_8Bgv1kavz3nI0VLs5yXWZpjKjJWSgGd4cZXJcOMqrs686DdrB3nqPH0nP4Wb48Is8j6zb6PEZPnSop1A5EQQVvm8F16dI0GaOMB4Hf-rWk-K7EsrIhwdttOYUus6r0RgdBbGDuT6yWGWbmfm1XzEK9aRBbPybWpEZGckUD6VemrRej8m82tGaEsY2CaWucbNbyVZjlsEbRhpPMO_5YIHZDZGv5Dw%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-113536655) |
| 2024-10-06 | 我們正經歷美國歷史上最危險的反言論自由運動 | USA Today | 喬納森·特利 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-zheng-li-113479143) |
| 2024-10-06 | 美國對外政策針鋒相對的辯論 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-dui-wai-113477441) |
| 2024-10-06 | 2024年10月6日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-113477076) |
| 2024-10-06 | 共和黨副總統候選人萬斯在賓夕法尼亞州巴特勒鎮集會上的講話（中文配音） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-fu-113472024) |
| 2024-10-04 | 2024年10月4日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-113364772) |
| 2024-10-03 | 哈裡斯面臨三重困境 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-si-mian-113325278) |
| 2024-10-03 | 李南央龔小夏周三時評：2024年10月2日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-gong-113286076) |
| 2024-10-02 | 中國已為戰爭做好準備，而美國因其防禦工業基礎崩潰尚未準備好 | Foreign Affairs | 賽斯· G·鐘斯 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-yi-wei-113236889) |
| 2024-10-02 | 2024年10月2日 萬斯辯論大贏，對選舉的影響 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-10yue-113223555) |
| 2024-10-02 | 塔克·卡爾森每日新聞簡報：2024年10月2日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-113217005) |
| 2024-10-02 | 沃爾茲在辯論中被問到他的天安門謊言 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-er-zi-zai-lun-113216438) |
| 2024-10-01 | 沃爾茲在六四問題上撒謊 | Free Beacon | 阿拉娜·古德曼 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-er-zi-zai-liu-113181629) |
| 2024-10-01 | 遭到伊朗導彈大規模襲擊后，以色列誓言讓攻擊者付出代價 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zao-dao-yi-lang-113181519) |
### 2024-09

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-09-29 | 以色列如何在地下掩體中擊斃真主黨領袖 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-se-lie-ru-he-113032553) |
| 2024-09-29 | 黎智英：梵蒂岡與中國關係中危險沉默的受害者 |  | 安德列亞·皮喬蒂、撒母耳·格雷格、丹尼爾·迪·馬蒂諾、愛德華·康登 香港商人、天主教徒黎智英的艱難處境仍在繼續，他正因被捏造的違反中國國家安全法的指控等待審判。 作為忠實的天主教徒，我們敦促聖座打破對此事的沉默，要求立即釋放黎先生。 黎先生的國際律師團隊已向聯合國酷刑問... |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-zhi-ying-fan-113032417) |
| 2024-09-29 | 2024年9月28日：中共建政75年 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-113003361) |
| 2024-09-27 | 粵讀：美國情治政府的誕生 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-mei-guo-112909185) |
| 2024-09-27 | 塔克·卡爾森每日新聞簡報：2024年9月27日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-112878950) |
| 2024-09-26 | 塔克·卡爾森每日新聞簡報：2024年9月26日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-112812829) |
| 2024-09-26 | 李南央龔小夏周三時評：2024年9月25日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-gong-112806343) |
| 2024-09-25 | 薩爾瓦多總統 Nayib Bukele 在聯大的講話預言黑暗時代要到來 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/sa-er-wa-duo-zai-112769459) |
| 2024-09-25 | 阿根廷總統米萊聯合國講話的視頻鏈接 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gen-ting-zong-mi-112765675) |
| 2024-09-25 | 2024年美國大選大環境對共和黨有利 | Gallup |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-mei-guo-112765161) |
| 2024-09-25 | 阿根廷總統米萊在聯合國的講話 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/gen-ting-zong-mi-112760462) |
| 2024-09-25 | 2024年9月25日：美國大選最新選情 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-da-112748429) |
| 2024-09-25 | 塔克·卡爾森每日新聞簡報：2024年9月25日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-112742493) |
| 2024-09-24 | 為什麼卡瑪拉依然失利？ | American Spectator | 羅伯特·斯泰西·麥凱恩 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-qia-112711066) |
| 2024-09-23 | 所謂專家和他們愚蠢的集體信件 | American Greatness | Victor Davis Hanson |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-wei-zhuan-he-112633807) |
| 2024-09-22 | 不可思議的「死亡蜂鳴」行動 | Hudson Institute | 邁克爾·多蘭 |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-ke-si-yi-de-112568292) |
| 2024-09-22 | 被驚嚇的大多數人可能為川普帶來壓倒性勝利 | The Hill | 道格拉斯·麥金農 |  |  | n | [post](https://www.patreon.com/u80682909/posts/bei-jing-xia-de-112567612) |
| 2024-09-22 | 2024年9月22日：中國今天是否處於蘇聯解體之前的狀態？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-yu-112547810) |
| 2024-09-21 | 我今天投下的一票 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-jin-tian-tou-112514032) |
| 2024-09-20 | 川普上Gutfeld的節目 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-shang-112434742) |
| 2024-09-20 | 2024年9月20日：美國大選最新選情；人民炒政府的quanli2 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-da-112434383) |
| 2024-09-20 | 塔克·卡爾森每日新聞簡報：2024年9月2049 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-112428504) |
| 2024-09-19 | 謀殺川普？ | WSJ | Daniel Henninger |  |  | n | [post](https://www.patreon.com/u80682909/posts/mou-sha-chuan-pu-112392018) |
| 2024-09-18 | 2024年9月18日：深層政府的游戲槼則 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-fu-112324406) |
| 2024-09-18 | 塔克·卡爾森每日新聞簡報：2024年9月18日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-112298451) |
| 2024-09-17 | 肯尼迪川普聯名：與莫斯科談判結束烏克蘭戰爭以防止核災難 | The Hill | 小羅伯特·肯尼迪和小唐納德·川普 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ken-ni-di-chuan-112266392) |
| 2024-09-17 | 塔克·卡爾森每日新聞簡報：2024年9月17日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-112230777) |
| 2024-09-16 | 塔利班實施針對女性的嚴苛新法律 | Washington Post | Rick Noack |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-li-ban-shi-nu-112202527) |
| 2024-09-16 | 中國是否在公立學校教導你的孩子？ | The Hill | 瑪吉·麥克尼利 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-shi-li-112172526) |
| 2024-09-16 | 網上瘋傳的川普貓狗之歌 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wang-shang-feng-112170108) |
| 2024-09-16 | 2024年9月16日：川普再次遇刺；哈里斯無料無腦 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-pu-112169834) |
| 2024-09-16 | 塔克·卡爾森每日新聞簡報：2024年9月16日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-112165284) |
| 2024-09-15 | 再次發生刺殺川普的企圖，槍手被捕 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-ci-fa-sheng-112131649) |
| 2024-09-15 | 薪水勉強能維持生計的選民會“相信自己的眼睛”，並投票反對哈裡斯 | The Hill | 道格拉斯·麥金農 |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-shui-mian-ji-112124169) |
| 2024-09-15 | 俄亥俄的吃貓者 | Substack | 克裡斯托弗·魯福 |  |  | n | [post](https://www.patreon.com/u80682909/posts/e-hai-e-de-chi-112110946) |
| 2024-09-15 | 2024年9月15日：中國前景？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-112109899) |
| 2024-09-13 | 塔克·卡爾森每日新聞簡報：2024年9月13日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-111984918) |
| 2024-09-12 | 川普對美國衰落的警告在选民中引起共鸣 |  | 約翰·薩德沃斯， BBC新聞北美特派員 發自密歇根州薩吉諾 卡馬拉·哈裡斯可能在辯論舞臺上讓唐納德·川普感到不安，但這位前總統拯救一個衰退中的國家的承諾在這個關鍵戰場州的未決定選民中引起了共鳴。 保羅·西蒙在他的經典歌曲《America》中曾唱到，從薩吉諾搭車走了四天。... |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-dui-mei-111930167) |
| 2024-09-12 | 選民說哈里斯贏了辯論但他們不會改變對候選人的看法 | WSJ | 薩布麗娜·西迪基 |  |  | n | [post](https://www.patreon.com/u80682909/posts/xuan-min-shuo-ha-111925407) |
| 2024-09-12 | 塔克·卡爾森每日新聞簡報：2024年9月12日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-111919764) |
| 2024-09-11 | 川普與哈里斯辯論中的最大輸家 | Fox News | Liz Peek |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-yu-ha-111891577) |
| 2024-09-11 | 川普與哈裡斯的辯論證實了我們早就知道事情：男的好鬥，女的不誠實 | NY Post | 丹·麥克勞林 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-yu-ha-111891485) |
| 2024-09-11 | 美國在全球範圍內的威懾力下降 | RealClearPolitics | John Sitilides 和 Jason Epstein |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zai-quan-111875481) |
| 2024-09-11 | 粵語配音視頻：梅根凱利憤怒斥責ABC總統選舉辯論主持人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-pei-yin-111863114) |
| 2024-09-11 | 2024年9月11日：川普和哈里斯的辯論 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-pu-111859523) |
| 2024-09-11 | 塔克·卡爾森每日新聞簡報：2024年9月11日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-111852383) |
| 2024-09-10 | 攸關存亡的審查戰爭 | City Journal | 克裡斯托弗·魯福 |  |  | n | [post](https://www.patreon.com/u80682909/posts/you-guan-cun-de-111796810) |
| 2024-09-10 | 哈里斯與川普對決中值得關注的五件事 | ABC |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-si-yu-pu-111798261) |
| 2024-09-10 | 研究發現：新冠封鎖導致女孩大腦衰老速度超過男孩 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yan-jiu-fa-xian-111793845) |
| 2024-09-10 | 塔克·卡尔森每日新聞簡報：2024年9月10日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-111786494) |
| 2024-09-09 | 共產制度真的完結了嗎？ | American Conservative | 肖恩·麥克米金 |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-chan-zhi-du-111761443) |
| 2024-09-09 | 川普的最佳主意：让埃隆·马斯克改革政府 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-de-zui-111746898) |
| 2024-09-09 | 中國在貿易戰中是否已無計可施？ | Forbes | 克裡斯汀·麥克丹尼爾 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-zai-yi-111745771) |
| 2024-09-09 | 布什-切尼家族不支持川普 | USA Today | 大衛·傑克遜 |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-shi-qie-ni-zu-111744411) |
| 2024-09-09 | 塔克·卡爾森每日新聞簡報：2024年9月9日（中英文） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-111720661) |
| 2024-09-08 | 中國在紐約的間諜是一個警鐘 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-zai-de-111675452) |
| 2024-09-08 | 對照2020年看現在搖擺州的民調 | Washington Examiner | 拜倫·約克 |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-zhao-kan-zai-111674533) |
| 2024-09-08 | 利茲·切尼支持卡馬拉：精英恐慌的徵兆 | American Greatness | 羅傑·金博爾 |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-zi-qie-ni-zhi-111662280) |
| 2024-09-07 | 美國教室的問題比你想的還嚴重 |  | 喬納·戴維斯 【編者按： 美國的公立學校，作為塑造下一代能力和世界觀的機構，也許是冷戰中的最重要戰場。誰控制學校，誰就控制未來。這就是為什麼近年來批判性種族理論、跨性別意識形態以及其他政治干預進入教室成為了政治焦點。然而，喬納·戴維斯認為，問題比這些表象更深層——整個... |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-jiao-shi-111604497) |
| 2024-09-07 | 納粹、馬克思主義者與思想史 |  | Stephen Soukup 儘管希特勒和墨索里尼都表達了對“馬克思主義者”的反對與仇恨，但他們實際上接受了一種與列寧和斯大林的左翼思想只有微小差異的意識形態。 鑒於最近一些事件和討論試圖為德國納粹歷史聲譽翻案，重新審視國家社會主義和它的近親法西斯主義背後的意識形態基礎可... |  |  | n | [post](https://www.patreon.com/u80682909/posts/na-cui-ma-ke-si-111603981) |
| 2024-09-06 | 2024年9月6日：川普經濟政策 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-pu-111547036) |
| 2024-09-05 | FBI與司法部高官之間圍繞海湖莊園的激烈私人爭鬥 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fbiyu-si-fa-bu-111481487) |
| 2024-09-05 | 李南央談李銳日記案件以及庭審的前前後後 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-tan-111453882) |
| 2024-09-04 | 拜登-哈里斯政府壓制教育競爭 | WSJ | Jason Riley |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-ha-li-111422238) |
| 2024-09-04 | 卡馬拉熱在退潮 | Fox News | 大衛·馬庫斯 |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-re-zai-111420711) |
| 2024-09-04 | 烏克蘭政府官員辭職大潮 | Newsweek | 布倫丹·科爾 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wu-ke-lan-zheng-111419574) |
| 2024-09-04 | 塔克·卡爾森每日新聞簡報：2024年9月4日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-111414340) |
| 2024-09-04 | 2024年9月4日：賴清德是否改變了蔡英文對中共的政策？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-de-111413694) |
| 2024-09-03 | 德國選擇黨的勝利是誰造就的 | Brussels Signal | 拉爾夫·舍爾哈默 |  |  | n | [post](https://www.patreon.com/u80682909/posts/de-guo-xuan-ze-111353086) |
| 2024-09-03 | 巴西對X的禁令預示著未來的發展趨勢 | Spiked | 弗雷澤·邁爾斯 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ba-xi-dui-xde-yu-111349583) |
| 2024-09-03 | 委內瑞拉的馬杜羅政權對反對派領袖發出逮捕令 | ADN America |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-nei-rui-la-111351810) |
| 2024-09-02 | 英國的言論自由正在消亡 | Spectator | Ayaan Hirsi Ali |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-de-yan-111287464) |
| 2024-09-02 | 民主黨能在70天內重新塑造卡瑪拉·哈里斯嗎？ | American Greatness | Victor Davis Hanson |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-zai-111281292) |
| 2024-09-02 | 為何馬斯克對Media Matters的訴訟如此重要 | Jonathan Turley | Jonathan Turley |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-he-ma-si-ke-111287882) |
| 2024-09-02 | 沃爾茲的兄長支持川普 | NY Post | 喬恩·萊文（Jon Levine） |  | [link](https://nypost.com/2024/08/31/us-news/tim-walzs-older-brother-is-100-opposed-to-all-his-ideology-believes-vp-hopeful-is-not-type-of-character-who-should-make-decisions-about-us-future/) | y | [post](https://www.patreon.com/u80682909/posts/wo-er-zi-de-zhi-111279319) |
| 2024-09-02 | 2024年9月2日 香港議會籌備進展 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-yi-111278874) |
| 2024-09-01 | 2024年9月1日：中國要“砸鍋賣鐵”，意味著什麽？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-9yue-za-111209247) |
### 2024-08

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-08-31 | 如果川普的性生活是選舉的公平話題，那麼卡馬拉·哈裡斯的也是 | Federalist | 馬克·海明威 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ru-guo-chuan-pu-111163318) |
| 2024-08-31 | 科技卓越人才超過90%是亞裔或白人，超過80%是男性 | WSJ | Charles Murray |  |  | n | [post](https://www.patreon.com/u80682909/posts/ke-ji-zhuo-yue-111162797) |
| 2024-08-30 | 2024年8月30日：如何解讀美國民調 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-ru-111082365) |
| 2024-08-29 | 卡馬拉兒戲般的外交政策 | Federalist | 查克·德沃爾 |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-er-xi-111037997) |
| 2024-08-29 | 假間諜、真騙子，以及他向民主黨輸送的100萬美元 | WSJ | 喬·華萊士 |  |  | n | [post](https://www.patreon.com/u80682909/posts/jia-jian-die-zi-111036052) |
| 2024-08-29 | 塔克·卡爾森每日新聞簡報：2024年8月29日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-111013795) |
| 2024-08-28 | 2024年8月28日：關於言論自由 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-yu-110979301) |
| 2024-08-28 | 失落的美國夢 | WSJ | Rachel Wolfe |  |  | n | [post](https://www.patreon.com/u80682909/posts/shi-luo-de-mei-110963708) |
| 2024-08-28 | 塔克·卡爾森每日新聞簡報：2024年8月28日 （中英文） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-110947902) |
| 2024-08-27 | 俄羅斯的埃隆·馬斯克帕維爾·杜羅夫 | Politico | 伊娃·哈托格 |  |  | n | [post](https://www.patreon.com/u80682909/posts/e-luo-si-de-ai-110917141) |
| 2024-08-27 | 扎克伯格承認政府施壓進行言論審查 | Fox News |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zha-ke-bo-ge-ren-110881477) |
| 2024-08-27 | 沃爾茲的不實之詞 | USA Today | Ingrid Jacques |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-er-zi-de-bu-110880986) |
| 2024-08-27 | 塔克·卡爾森每日新聞簡報：2024年8月27日（中英文） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-110878616) |
| 2024-08-26 | 美國力量基礎的崩塌 | Foreign Policy | 艾米·澤加特 |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-li-liang-110846665) |
| 2024-08-26 | 前民主黨衆議員加伯德宣佈支持川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qian-min-zhu-yi-110845177) |
| 2024-08-26 | 2024年8月26日：美國與中國能否實現脫鈎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-yu-110816820) |
| 2024-08-26 | 塔克·卡爾森每日新聞簡報：2024年8月26日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-110812304) |
| 2024-08-25 | 陶瑞与龚小夏X Space 聊天（國語） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tao-rui-yu-gong-110791164) |
| 2024-08-25 | 正在崛起的反精英群體 | City Journal | 撒母耳·哈蒙德 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zheng-zai-jue-qi-110783441) |
| 2024-08-25 | 2024年8月25日 中國經濟與美國選舉 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-ji-110760777) |
| 2024-08-24 | 李南央：我有這樣一個母親 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-wo-110729895) |
| 2024-08-23 | 小羅伯特·肯尼迪退選演説全文翻譯 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/xiao-luo-bo-te-110674363) |
| 2024-08-23 | 肯尼迪退選演説，號召支持川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ken-ni-di-tui-pu-110672467) |
| 2024-08-23 | 2024年8月23日：哈里斯接受民主黨提名，蜜月還有多久？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-ha-110672296) |
| 2024-08-23 | 讓美國再次美麗 | TomKlingenstein.com | 賈斯汀·舒博 |  |  | n | [post](https://www.patreon.com/u80682909/posts/rang-mei-guo-zai-110609966) |
| 2024-08-22 | 肯尼迪的競選搭檔：一生中最大的錯誤就是支持過民主黨 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ken-ni-di-de-da-110610133) |
| 2024-08-22 | 沒人能看到的大會 | American Prospect | 盧克·戈爾茨坦（Luke Goldstein） |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ren-neng-kan-110609873) |
| 2024-08-22 | 小羅伯特·肯尼迪預計將在本週末退出競選，並計劃支持川普 | ABC |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xiao-luo-bo-te-110589556) |
| 2024-08-22 | 塔克·卡爾森每日新聞簡報：2024年8月22日（中英文） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-110579479) |
| 2024-08-21 | 卡馬拉·哈里斯選擇極左副總統人選 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-110556296) |
| 2024-08-21 | 卡馬拉·哈里斯如何贏得華爾街的支持 | CNN | Krystal Hur 和 Matt Egan |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-110530538) |
| 2024-08-21 | 塔克·卡爾森每日新聞簡報，2024年8月21日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-110514821) |
| 2024-08-20 | 沃爾茲告訴學生共產主義是「人人平等，人人分享」 | Daily Caller |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-er-zi-gao-su-110459307) |
| 2024-08-20 | 哈里斯獲得「史無前例」的正面媒體報導，川普則面臨89%的負面報導 | Washington Examiner |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-si-huo-de-110457596) |
| 2024-08-20 | 塔克·卡爾森每日新聞簡報：2024年8月20日 |  |  | The Latest | [link](https://links.tuckercarlson.com/u/click?_t=d7b41c9476494a22b598e01750dba4d3&_m=29da6c9c68bd465a812714e6cbf96a2b&_e=UZh9DmcxlFnTf_Oj_4C_kT5u1gzWMVjzsyvjGEJGxYBZNW-grOUxYMgOUxNe-K-UM5eU1RmaSsgLQrSEzRWEYsUPex5fNAhGVnf1SwFotA7B0gpkHSQssc86f2WJqJGXFruTzjlRe1sWLnRaNpQZ7IVMn4ixPTk17NqF0Bcsj4Yh4owTOe-LZ2Xjd2WpAX9zaJ41J_makyQBA-NKyRzA0sQdNNUCZEBrJHgUjHaorYQySgtRRsmrnqlUgGNNODQVhlPrRputSC9W6ClsuKWEawyZzIVVoGQWligfK4YqESjdd6TkH2tTGEopgrz8jYXmzAtB04yR-tPneeBE8ytFxka32I47mDpvAJeYxX0I8fY_cfXgbADlI6C3N51jEYiAe8Kgy7Yy47OrysA_KeYVhA%3D%3D) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-110450029) |
| 2024-08-19 | 2024年8月19日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-110392611) |
| 2024-08-18 | 未來的中美“歷史紀念碑”：毛澤東秘書日記之爭 | Guardian | 艾米·霍金斯 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-lai-de-zhong-110363675) |
| 2024-08-18 | 哈里斯試圖轉移拜登時代的通脹責任 | Washington Examiner | James Antle |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-si-shi-tu-110363632) |
| 2024-08-18 | 2024年8月18日：奧巴馬對美國的破壞 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-ao-110333496) |
| 2024-08-17 | 川普競選最大的二十六位金主 | Forbes | Leo Kamin |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-jing-da-110304911) |
| 2024-08-16 | 美國國會要求調查沃爾茲與中國的關係 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-hui-110234220) |
| 2024-08-16 | 2024年8月16日：美中關係走向；美國大選新選情 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-xi-110234074) |
| 2024-08-16 | 塔克·卡爾森每日新聞簡報：2024年8月16日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-110218978) |
| 2024-08-16 | 當你的對手稱你為「共產黨」時，也許你不要提出價格管制的政策？ | Washington Post | 凱瑟琳·蘭佩爾 |  |  | n | [post](https://www.patreon.com/u80682909/posts/dang-ni-de-dui-110216903) |
| 2024-08-16 | 英國骚乱：不受歡迎的真相 | Spectator | Douglas Murray |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-sao-bu-110216427) |
| 2024-08-15 | 2024年總統選舉取決於選民更看重哪個因素 | City Journal | 傑弗里· H·安德森 |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-zong-ju-110185826) |
| 2024-08-15 | 塔克·卡爾森每日新聞簡報：2024年8月15日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-110152463) |
| 2024-08-15 | “歡樂”的競選活動？ | 議題與內幕 |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/huan-le-de-jing-110126716) |
| 2024-08-15 | 媒體不願討論真正的競選議題，因為他們不希望川普獲勝 | Federalist | 馬克·海明威（Mark Hemingway） |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ti-bu-yuan-110126636) |
| 2024-08-14 | 卡馬拉的「新娘大軍」：痛苦的年輕女性成為民主黨的基層士兵 | UnHerd | David Samuels |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-de-xin-110126521) |
| 2024-08-14 | 卡馬拉·哈裡斯的冷酷的競選 | WSJ | 霍爾曼·W·詹金斯（Holman W. Jenkins， Jr.） |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-110095897) |
| 2024-08-14 | 2024年8月14日：川普與馬斯克為人類爭取自由 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-pu-110094100) |
| 2024-08-14 | 塔克·卡爾森每日新聞簡報：2024年8月14日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-110086501) |
| 2024-08-13 | 川普與埃隆·馬斯克在X平臺上對話的五大看點 | Washington Examiner | Mabinty Quarshie |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-yu-ai-110058852) |
| 2024-08-13 | “我們在監控你”：歐盟審查員在川普採訪前威脅馬斯克 | Jonathan Turley | Jonathan Turley |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-zai-jian-110055581) |
| 2024-08-13 | 價值840億美元的拜登補貼製造專案陷入困境 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jia-zhi-840yi-de-110055462) |
| 2024-08-13 | 塔克·卡爾森每日早間新聞簡報 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-110022088) |
| 2024-08-12 | 無法就業——越來越多的美國人不僅僅是失業了，他們已經不再適合工作 | City Journal | 史蒂文·馬蘭加 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wu-fa-jiu-ye-yue-109984957) |
| 2024-08-12 | 2024年8月12日：美國選舉現狀與有關爆料 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-ju-109957755) |
| 2024-08-12 | 塔克·卡爾森每日新聞簡報：2024年8月12日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-109952800) |
| 2024-08-11 | 中國對美國：地緣政治的奧林匹克 | National Interest | 格雷厄姆·艾利森著 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-dui-di-109918601) |
| 2024-08-11 | 哈里斯-沃爾茲政府將是言論自由的噩夢 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-si-wo-er-e-109918473) |
| 2024-08-11 | 2024年8月11日：中國未來體制 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-ti-109896260) |
| 2024-08-10 | 蒂姆·沃爾茲與中國關係的相關信息（粵語、國語、英語音頻見附件） | Time | 查德·古茲曼 |  |  | n | [post](https://www.patreon.com/u80682909/posts/di-mu-wo-er-zi-109867157) |
| 2024-08-09 | 法律戰的腳本 | City Journal | 詹姆斯·皮爾森 |  |  | n | [post](https://www.patreon.com/u80682909/posts/fa-lu-zhan-de-109776839) |
| 2024-08-09 | 哈里斯在選舉中必須避免經濟議題 | FT | Chris Giles Top of Form |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-si-zai-ju-109776735) |
| 2024-08-08 | 塔克·卡爾森每日新聞簡報，2024年8月8日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-109710198) |
| 2024-08-07 | 英國的騷亂代表了英國統治階層的徹底失敗 | Federalist | 約翰·丹尼爾·戴維森 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-de-sao-109679135) |
| 2024-08-07 | 弗吉尼亚州檢察長要求解答關於向民主黨捐款的可疑「虛假賬戶」問題 | 弗吉尼亞縂檢察長辦公室 |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fu-ji-ni-ya-zhou-109678962) |
| 2024-08-07 | 一個明尼蘇達人評價蒂姆·沃爾茲 | WSJ | 斯科特·詹森 |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-ge-ming-ni-su-109678701) |
| 2024-08-07 | 卡馬拉·哈裡斯令人困惑的副總統選擇 | RealClearPolitics | Sean Trende |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-109678420) |
| 2024-08-07 | 臺灣問題上的謬誤：美國的力量並不依賴於單一島嶼 | Foreign Affairs | Jonathan D. Caverley |  |  | n | [post](https://www.patreon.com/u80682909/posts/tai-wan-wen-ti-109648238) |
| 2024-08-07 | 2024年8月7日——中國房地產危機繼續；哈里斯的副總統候選人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-di-109647220) |
| 2024-08-07 | 塔克·卡爾森網絡2024年八月七日新聞簡報 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-109641913) |
| 2024-08-06 | 共和黨對付蒂姆·沃爾茲的計劃：他是哈裡斯的“意識形態靈魂伴侶” | RealClearPolitics | Philip Wegmann |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-dui-109616352) |
| 2024-08-06 | 哈里斯選擇蒂姆·沃爾茲作為競選搭檔的原因 | Slate | Jim Newell |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-si-xuan-ze-109616293) |
| 2024-08-06 | 種族主義的新形式 | City Journal | 希瑟·麥克唐納 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-zu-zhu-yi-109616223) |
| 2024-08-06 | '非理性的卡馬拉狂潮'： 選情真的改變了嗎？ | Washington Times | 拜倫·約克 |  |  | n | [post](https://www.patreon.com/u80682909/posts/fei-li-xing-de-109616093) |
| 2024-08-05 | 卡瑪拉·哈裡斯的重塑 | WSJ | 傑拉德·貝克 |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-109536139) |
| 2024-08-05 | 粵讀：聯邦政府開支與稅收一覽 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-lian-bang-109525918) |
| 2024-08-05 | 2024年8月5日：世界股市普遍大跌，如何看一片亂象？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-gu-109513040) |
| 2024-08-04 | 《華爾街日報》采訪大法官戈薩奇 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-da-109460899) |
| 2024-08-04 | 粵讀：共和黨副總統候選人萬斯在亞特蘭大講話（粵語配音） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-gong-he-109457069) |
| 2024-08-04 | 2024年8月4日：中東進入全面戰爭，美國有什麽責任？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-ru-109449629) |
| 2024-08-03 | 總統歷史上的八月 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zong-tong-li-shi-109416259) |
| 2024-08-03 | 美國公民教育水平持續急劇下滑 | City Journal | Paul du Quenoy |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-gong-min-109415746) |
| 2024-08-03 | 拜登退選：美國歷史上瘋狂的二十八天 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-tui-mei-109392090) |
| 2024-08-02 | 鄉巴佬學徒：與川普的競選搭檔J.D. 萬斯的訪談 | RealClearPolitics | 菲利普·韋格曼（Philip Wegmann） |  |  | n | [post](https://www.patreon.com/u80682909/posts/xiang-ba-lao-xue-109362502) |
| 2024-08-02 | 2024年8月2日：中國人，是去是留？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-8yue-qu-109332349) |
| 2024-08-02 | 塔克·卡爾森今日讀報推薦（翻譯和原文） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-109324639) |
### 2024-07

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-07-31 | 哈里斯的競選策略：不讓氣球落地的游戲 | RealClearPolitics | Sean Trende |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-si-de-jing-109200074) |
| 2024-07-31 | 2024年7月31日：巴特勒鎮之行；美國競選 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-7yue-ba-109200308) |
| 2024-07-31 | 身份政治的陷阱 （國語和英語視頻在附件） | RealClearPolitics | Richard Porter |  |  | n | [post](https://www.patreon.com/u80682909/posts/shen-fen-zheng-109255229) |
| 2024-07-30 | 建制派與民粹派的分離 | National Interest | Colin Dueck |  |  | n | [post](https://www.patreon.com/u80682909/posts/jian-zhi-pai-yu-109147932) |
| 2024-07-29 | 西摩·赫什：奧巴馬和卡馬拉威脅如果拜登不退出競選將援引第25修正案 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-mo-he-shi-ao-109077642) |
| 2024-07-28 | 川普能用「常識」擊敗哈里斯嗎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-neng-ji-108975560) |
| 2024-07-28 | 2024年7月28日 中國經濟是否已經進入大蕭條 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-7yue-ji-108975418) |
| 2024-07-27 | 現實主義、克制與自由保守主義 | American Conservative | 約翰·伯恩斯 |  |  | n | [post](https://www.patreon.com/u80682909/posts/xian-shi-zhu-yi-108953652) |
| 2024-07-26 | Megyn Kelly 采訪共和黨副總統候選人萬斯 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/megyn-kelly-cai-108897882) |
| 2024-07-26 | News Nation 深入報道：刺殺川普事件前前後後 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/news-nation-shen-108887035) |
| 2024-07-26 | 萬斯與新興反菁英潮流 | City Journal | 克里斯托弗·魯福 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wan-si-yu-xin-108882175) |
| 2024-07-26 | 2024年七月26日：民主黨候選人哈里斯 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-qi-yue-108864703) |
| 2024-07-25 | 硅谷從民主黨轉向的變化遠不止於總統競選 | City Journal | Robert Bellafiore 和Jon Askonas |  |  | n | [post](https://www.patreon.com/u80682909/posts/huo-gu-cong-min-108836993) |
| 2024-07-24 | 2024年七月24日：哈里斯上位，民主黨大打DEI |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-qi-yue-108736143) |
| 2024-07-24 | 希拉里紐約時報發文，為哈里斯競選定調：打女性牌 |  | 希拉里·羅德姆·克林頓  歷史正在注視我們。拜登總統決定結束他的競選生涯，是我一生中見過的最純粹的愛國行為。這也應該成為我們其他人繼續為國家靈魂而戰的號召。接下 |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-la-li-niu-yue-108731484) |
| 2024-07-24 | 川普的民意調查員關於哈里斯的備忘錄 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-de-min-108731078) |
| 2024-07-23 | 七月歷史性的九天 | City Journal | Tevi Troy |  |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-li-shi-de-108706649) |
| 2024-07-23 | 芝加哥大佬將拜登趕下臺 | WSJ | 伊利諾伊州前州長布拉戈耶維奇 |  | [link](https://www.wsj.com/articles/barack-obama-and-the-chicago-way-biden-withrawal-ward-boss-be1a45e1?mod=opinion_lead_pos12) | y | [post](https://www.patreon.com/u80682909/posts/zhi-jia-ge-da-108705272) |
| 2024-07-23 | 卡馬拉·哈里斯的外交政策 | Politico |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-108666676) |
| 2024-07-22 | 正在浮現的共和黨打敗卡馬拉·哈里斯的計劃 | RealClearPolitics | Philip Wegmann |  |  | n | [post](https://www.patreon.com/u80682909/posts/zheng-zai-fu-de-108602717) |
| 2024-07-22 | 為什麼民主黨在81歲的喬·拜登身上下賭注成為了一個史詩級的誤判 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-min-108602460) |
| 2024-07-21 | 為什麼喬·拜登退出競選（英語和國語音頻見附件） | Time | Brian Bennett、Philip Elliott |  | [link](https://time.com/7001028/why-joe-biden-stepped-down/) | y | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-qiao-108575871) |
| 2024-07-21 | 哈里斯在加州的紀錄揭示了什麽 | Politico |  |  | [link](https://www.politico.com/news/2024/07/19/kamala-harris-california-record-political-future-00169103) | y | [post](https://www.patreon.com/u80682909/posts/ha-li-si-zai-jia-108571124) |
| 2024-07-21 | 拜登退選，支持哈里斯 | RealClearPolitics | Philip Wegmann |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-tui-zhi-108565280) |
| 2024-07-21 | 拜登宣佈退選 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-xuan-bu-108553117) |
| 2024-07-21 | 2024年7月21日——川普的内政外交政策理念 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-7yue-pu-108551031) |
| 2024-07-21 | 《紐約時報》專欄文章：主啊，喬，放手吧！ | NYT | Maureen Dowd |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-108546435) |
| 2024-07-21 | 萬斯副總統候選人名著：鄉下人的悲歌 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wan-si-fu-zong-108538740) |
| 2024-07-20 | 拜登因盟友施壓要求退出競選而苦惱（國語、英語音頻見附件） | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-yin-you-108519616) |
| 2024-07-20 | 特勤局的無能正是為何我們需要川普來解散深層政府的原因 | Federalist | Ben Weingarten |  |  | n | [post](https://www.patreon.com/u80682909/posts/te-qin-ju-de-wu-108486912) |
| 2024-07-19 | 2024年7月19日 共和黨代表大會完滿結束 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-7yue-he-108434165) |
| 2024-07-19 | 大會之後共和黨的夢想和民主黨的噩夢 |  | Philip Wegmann |  | [link](https://www.realclearpolitics.com/articles/2024/07/19/republican_dreams_and_democratic_nightmares_leaving_milwaukee_151301.html) | y | [post](https://www.patreon.com/u80682909/posts/da-hui-zhi-hou-e-108430197) |
| 2024-07-19 | 拜登感到憤怒和被背叛，因為民主黨高層對他的競選搖擺不定 |  |  |  | [link](https://www.nbcnews.com/politics/joe-biden/biden-left-feeling-angry-betrayed-top-democratic-leaders-wavering-camp-rcna162635) | y | [post](https://www.patreon.com/u80682909/posts/bai-deng-gan-dao-108428702) |
| 2024-07-19 | 共和黨代表大會六個講話中文配音（國語） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-dai-108427573) |
| 2024-07-18 | 李南央龔小夏周三時評第38期——共和黨代表大會，各派力量整合 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-gong-108400398) |
| 2024-07-18 | 突發消息：民主黨内部人士聲稱拜登將在周末宣佈退選 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tu-fa-xiao-xi-bu-108397795) |
| 2024-07-17 | 2024年7月17日 共和黨全國代表大會；郭文貴案件宣判 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-7yue-he-108309370) |
| 2024-07-16 | 為什麼他們仇恨萬斯（英語和國語音頻通過附件收聽） | Spiked | 丹尼爾·麥卡錫 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-ta-si-108276239) |
| 2024-07-16 | 川普集會射手從屋頂開火時，警察狙擊手就在建築內部 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-ji-hui-108269576) |
| 2024-07-16 | 中國億萬富翁郭文貴被判詐騙追隨者罪名成立 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-yi-wan-108266494) |
| 2024-07-15 | 粵讀：川普宣佈競選搭檔萬斯；萬斯背景介紹 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-chuan-pu-108214390) |
| 2024-07-15 | 突發新聞：川普選擇參議員J.D.范斯為2024年大選副總統競選搭檔 |  |  |  | [link](https://www.cbsnews.com/news/trump-vp-pick-jd-vance/) | y | [post](https://www.patreon.com/u80682909/posts/tu-fa-xin-wen-pu-108197140) |
| 2024-07-15 | 突發消息：川普文件案被聯邦法官駁回 |  |  |  | [link](https://www.cbsnews.com/news/trump-documents-case-dismissed-by-federal-judge/) | y | [post](https://www.patreon.com/u80682909/posts/tu-fa-xiao-xi-pu-108175847) |
| 2024-07-15 | 2024年7月15日：川普遇刺，特勤局失職？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-7yue-pu-108175246) |
| 2024-07-14 | 川普遇襲與兩個歷史鏡頭 （英語和國語音頻在附件） | AMAC | David Deavel |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-yu-xi-108140008) |
| 2024-07-14 | 2024年7月14日 刺殺川普未遂，美國民情洶湧 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-7yue-ci-108115743) |
| 2024-07-14 | 托馬斯·馬修·克魯克斯被確認為在集會上射擊川普的槍手 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tuo-ma-si-ma-xiu-108109795) |
| 2024-07-14 | 川普遇刺未遂事件不像應該那麼令人驚訝 | The Hill | 喬納森·特里 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-yu-ci-108109328) |
| 2024-07-13 | 我們的勃列日涅夫，我們的真理報，我們的蘇聯...... | RealClearPolitics | 維克托·大衛斯·漢森 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-de-bo-lie-108062300) |
| 2024-07-12 | 2024年7月12日 拜登是否能繼續做民主黨候選人？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-7yue-ji-108032725) |
| 2024-07-11 | 民主黨法律戰的歷史性失敗 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-fa-107978092) |
| 2024-07-11 | 第三次世界大戰的根源（英語和國語音頻通過附件收聽） | RealClearDefense | Francis P. Sempa |  |  | n | [post](https://www.patreon.com/u80682909/posts/di-san-ci-shi-da-107977568) |
| 2024-07-10 | 李南央龔小夏周三時評第37期 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-gong-107916123) |
| 2024-07-09 | 破裂的北約的自我陶醉 | Responsible Statecraft | Anatol Lieven |  |  | n | [post](https://www.patreon.com/u80682909/posts/po-lie-de-bei-de-107837014) |
| 2024-07-09 | 北約在烏克蘭問題上不能再掩耳盜鈴 | 歐洲政策分析中心CEPA | Kurt Volker |  |  | n | [post](https://www.patreon.com/u80682909/posts/bei-yue-zai-wu-107835997) |
| 2024-07-08 | 保護喬·拜登的沉默陰謀（粵語、國語、英語音頻） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bao-hu-qiao-bai-107784672) |
| 2024-07-08 | 主流媒體中引發了地震的文章：保護喬·拜登的沉默陰謀 | New York Magazine | Olivia Nuzzi |  | [link](https://nymag.com/intelligencer/article/conspiracy-of-silence-to-protect-joe-biden.html) | y | [post](https://www.patreon.com/u80682909/posts/zhu-liu-mei-ti-107783283) |
| 2024-07-08 | 拜登告訴國會民主黨他將繼續競選 | CNN CNN |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-gao-su-107774335) |
| 2024-07-08 | 民主黨掩蓋總統殘疾的歷史（英文、國語音頻在附件） | American Spectator | Francis P. Sempa |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-yan-107773202) |
| 2024-07-08 | 2024年7月8日：法國選舉，美國政治，左右拉鋸 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-7yue-fa-107746330) |
| 2024-07-08 | 探究馬克龍的複雜心靈（國語和英文音頻通過附件收聽） | Politico | Jamil Anderlini |  | [link](https://www.politico.eu/article/magnificent-mind-emmanuel-macron-france-legislative-election/) | y | [post](https://www.patreon.com/u80682909/posts/tan-jiu-ma-ke-de-107740730) |
| 2024-07-07 | 萬能的操控手在呼喚拜登 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wan-neng-de-cao-107704255) |
| 2024-07-07 | 拜登的頑固幻想 | CNN | David Axelrod， |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-de-wan-107703534) |
| 2024-07-07 | 在多年的脫歐混亂之後，英國選出了一位情緒穩定的首相 | WSJ | Max Colchester |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-duo-nian-de-107700772) |
| 2024-07-04 | 粵語：美國獨立日特別節目 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-mei-guo-107455236) |
| 2024-07-03 | 詩意的正義 | City Journal | Heather MacDonald |  |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yi-de-zheng-107388267) |
| 2024-07-02 | 美國的運轉依賴總統有豁免權（英文和國語音頻通過本文附件收聽） |  | 大衛·里夫金 伊莉莎白·普萊斯·弗利 最高法院週一做出了其歷史上最重要的分權保護裁決。 川普訴美國案中裁定憲法要求對總統的官方行為提供豁免權。 此決定不僅關乎川普，還旨在保護總統職位及其未來的任職者，包括現任總統拜登，以及政府的正常運作。 在《聯邦黨人文集》第70篇中，... |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-yun-107324421) |
| 2024-07-02 | 第一夫人吉爾拜登不會讓她丈夫退選（國語和英文音頻在附件） | CNN | Kate Andersen Brower |  |  | n | [post](https://www.patreon.com/u80682909/posts/di-yi-fu-ren-ji-107321549) |
| 2024-07-01 | 班農向聯邦監獄自首，開始服刑4個月 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ban-nong-xiang-107285430) |
| 2024-07-01 | 最高法院關於總統豁免權裁決進一步推遲了傑克·史密斯在華盛頓對川普的審判 | Federalist | 布里安娜·萊曼 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-gao-fa-yuan-107281654) |
| 2024-07-01 | 2024年7月1日：剛剛得到的消息，最高法院六比三，川普贏 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-7yue-de-107248818) |
| 2024-07-01 | 拜登的拯救計劃的幕後（國語和英語音頻在附件） | Axios | Mike Allen 和 Jim VandeHei |  | [link](https://www.axios.com/2024/07/01/biden-2024-election-pr-campaign-step-aside?stream=top) | y | [post](https://www.patreon.com/u80682909/posts/bai-deng-de-jiu-107244875) |
| 2024-07-01 | 拜登的真相大白不可避免（英文與國語音頻見附件） | WSJ | Molly Ball |  | [link](https://www.wsj.com/politics/elections/the-sad-inevitability-of-bidens-reckoning-464e4849?mod=wknd_pos1) | y | [post](https://www.patreon.com/u80682909/posts/bai-deng-de-zhen-107243740) |
### 2024-06

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-06-30 | 誰在領導這個國家？——英文和國語音頻見附件 | Substack | Seymour Hersh   拜登的衰退在朋友和內部人士中已經眾所周知。 本欄目的讀者都知道，拜登總統在外交政策上無所作為已經持續了好幾個月。 儘管他和他的外 |  |  | n | [post](https://www.patreon.com/u80682909/posts/shui-zai-ling-ge-107207277) |
| 2024-06-30 | 拜登辯論災難揭示了一個建立在謊言上的競選 | NY Post | 朱利安·埃普斯坦 |  | [link](https://nypost.com/2024/06/29/opinion/pres-bidens-debate-disaster-reveals-a-campaign-of-lies/) | y | [post](https://www.patreon.com/u80682909/posts/bai-deng-bian-yi-107184820) |
| 2024-06-30 | 2024年6月30日：辯論後的民主黨人；最高法院重要判決 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-de-107178069) |
| 2024-06-29 | 更新：《時代》本期封面故事，粵語、國語、英文音頻通過附件收聽 | Time |  |  | [link](https://time.com/6993760/joe-biden-debate-disaster-democratic-panic/) | y | [post](https://www.patreon.com/u80682909/posts/geng-xin-shi-dai-107114639) |
| 2024-06-28 | 誰在領導這個國家？ | Substack | Seymour Hersh |  |  | y | [post](https://www.patreon.com/u80682909/posts/shui-zai-ling-ge-107088665) |
| 2024-06-28 | 每日粵讀：2024年6月28日——總統辯論特輯 | NYT | 《紐約時報》首席白宮記者Peter Baker (2) 拜登應該離開了 |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-te-107072911) |
| 2024-06-28 | 《紐約時報》專欄：拜登是個好人，也是個好總統，但他必須退出競選 | NYT | 湯瑪斯·弗裡德曼 我一個人在裡斯本的酒店房間里觀看了拜登和川普的辯論，這讓我流淚。 我記不起在我一生中，有哪一刻的美國總統競選政治讓我如此心碎——正因為它揭示了 |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-107072383) |
| 2024-06-28 | 2024年6月28日 美國總統辯論，皇帝新衣謊言被揭穿 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-di-107059171) |
| 2024-06-28 | 笨拙的表现，恐慌的党派 | NYT | 《纽约时报》首席白宫记者Peter Baker   拜登总统希望通过同意在正式提名前两个月进行辩论，为他的连任竞选注入新的动力。然而，他在周四晚上的结巴和不连贯 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ben-zhuo-de-biao-107050117) |
| 2024-06-27 | 民主黨對拜登的辯論表現感到恐慌：“拜登完了” | Politico |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-dui-107031985) |
| 2024-06-27 | 美國總統大選辯論現場直播 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zong-da-107026391) |
| 2024-06-27 | 中央情報局讓拜登當上總統 | NY Post | Miranda Devine   考慮到如果沒有中央情報局在2020年選舉中的惡意干預，唐納德·川普將贏得第二個任期，並且目前在烏克蘭和加沙地區的戰爭永遠不會發 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-yang-qing-107025638) |
| 2024-06-27 | 中國告訴魯比奥參議員：反腐法案挑戰紅線 | RealClearPolitics |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-gao-su-106989265) |
| 2024-06-27 | 每日粵讀：2024年6月27日——奧巴馬的情報沙皇如何在2016年和2020年操縱選舉 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-ao-106988482) |
| 2024-06-26 | 競選專家談週四總統候選人辯論的四個主要看點 | Roll Call | David Winston 這可能是我們見過的最重要的總統辯論。 距離辯論還有一天，許多未知因素仍然存在，但對我 |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-xuan-zhuan-106944281) |
| 2024-06-26 | 烏克蘭戰爭將如何結束？ 我們的領導人未能定義「勝利」 | UnHerd | Aris Roussinos   烏克蘭戰爭將如何結束？ 在一個被世界不穩定陰影籠罩的選舉中，令人驚訝的是，到目前為止，在英國唯一認真探討這個問題的候選人是奈傑 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wu-ke-lan-zhan-106925294) |
| 2024-06-26 | 2024年6月26日 美中之間言辭日益激烈？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-ci-106925134) |
| 2024-06-25 | 海軍力量的東升西降 | RealClearPolitics | Francis P. Sempa 將近五十年前，歷史學家保羅·甘迺迪寫了一本關於英國海軍力量演變的書，名為《英國海軍霸權的興衰》（1976），它回溯了從伊莉莎白 |  |  | n | [post](https://www.patreon.com/u80682909/posts/hai-jun-li-liang-106893945) |
| 2024-06-25 | 中國可能是烏克蘭戰爭的最大贏家 | Atlantic | Michael Schuman   一年前，中國領導人習近平告訴烏克蘭總統弗拉基米爾·澤連斯基，按照北京官方的說法，“中國始終站在和平的一邊”。 但是，中國在最 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-ke-shi-106863482) |
| 2024-06-25 | 習近平與俄羅斯——來自父親的教訓 | Foreign Affairs | Joseph Torigian   2022年2月4日，在入侵烏克蘭之前，俄羅斯總統普京訪問北京，與中國領導人習近平簽署了一份檔，讚揚兩國的“無限合作”夥伴關係 |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-jin-ping-yu-e-106859890) |
| 2024-06-25 | 川普對拜登：這場總統辯論可能改變一切 | WSJ | 傑拉德·貝克   在我們已經習慣了總統競選政治戲劇的時代，本周的辯論仍然讓人心跳加速。 在現代，沒有任何一場總統辯論的賭注如此之高，競爭如此激烈，候選人的表現如 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-dui-bai-106831242) |
| 2024-06-25 | 拜登辯論準備策略：為兩個不同的川普做好準備 | NBC |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-bian-ce-106831187) |
| 2024-06-24 | 奧巴馬對拜登耳語的內容  ——兩位總統的計劃是要從川普手中拯救他們的遺產 | New York Magazine | Gabriel Debenedetti   喬·拜登認為這是個與他老上司見面的好時機。 他知道巴拉克·奧巴馬即將離開灰濛濛的華盛頓去夏威夷度假過耶誕節，所以去年 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ao-ba-ma-dui-bai-106831141) |
| 2024-06-24 | 每日粵讀：2024年6月24日 | CNN | 尼爾·弗格森... |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-106795240) |
| 2024-06-24 | 2024年6月24日 大陸經濟及樓價問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-da-106795106) |
| 2024-06-23 | 美國軟弱給了反美軸心以時機 | NY Post | 尼爾·弗格森   對於那些反應遲鈍的人 |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-ruan-ruo-106746577) |
| 2024-06-23 | 如何不需要入侵就能拿下臺灣 | CNN | 布拉德·倫登    一份知名智庫警告稱，中國的軍事力量可以孤立臺灣、削弱其經濟，並使這個民主島嶼屈服於北京執政的共產黨意願，而不需要開一槍。  近年 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ru-he-bu-xu-yao-106746515) |
| 2024-06-23 | 國際運輸工會主席將在共和黨大會上發言 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-ji-yun-shu-106738661) |
| 2024-06-23 | 川普在明尼蘇達州和弗吉尼亞州押注新設立的辦公室 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zai-ni-106737966) |
| 2024-06-23 | 拜登的大規模新廣告投注聲稱川普是罪犯 | MSNBC |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-de-da-106737205) |
| 2024-06-22 | 川普接受自媒體采訪 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-jie-zi-106700980) |
| 2024-06-22 | 福奇只是一個癥狀 | TomKlingenstein.com | 傑弗里·安德森 |  | [link](https://tomklingenstein.com/fauci-was-just-a-symptom/) | y | [post](https://www.patreon.com/u80682909/posts/fu-qi-zhi-shi-yi-106683006) |
| 2024-06-20 | 每日粵讀：2024年6月21日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-106589907) |
| 2024-06-20 | 通過實力回歸和平  ——為川普的外交政策辯護 | Foreign Affairs | 羅伯特·奧布賴恩 2019年至2021年擔任白宮國家安全顧問   “Si vis pacem， para bellum” 是一句出現在四世紀的拉丁諺語，意思是“ |  |  | n | [post](https://www.patreon.com/u80682909/posts/tong-guo-shi-li-106561064) |
| 2024-06-20 | 每日粵讀，2024年6月20日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-106554975) |
| 2024-06-19 | 2024年6月19日 俄羅斯與中國結盟；拜登政府為川普挖坑 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-e-106495127) |
| 2024-06-18 | 每日粵讀：2024年6月19日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-106466219) |
| 2024-06-18 | 大力推荐必读文章：我們現在都是蘇維埃人 |  | 尼爾·弗格森 |  | [link](https://www.thefp.com/p/were-all-soviets-now) | y | [post](https://www.patreon.com/u80682909/posts/da-li-tui-jian-106425570) |
| 2024-06-17 | 每日粵讀：2024年6月17日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-106364361) |
| 2024-06-17 | 2024年6月17日 歐美右派崛起 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-ou-106364136) |
| 2024-06-16 | 2024年6月16日 所得稅與大政府 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-de-106305293) |
| 2024-06-14 | 2024年6月14日，川普確立共和黨的團結；網絡控制 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-pu-106196506) |
| 2024-06-12 | 2024年6月12日 亨特被判罪；台灣與美國 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-te-106069977) |
| 2024-06-10 | 2024年6月10日，油管如何控制媒體；AI推動新教育形式 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-ru-105960415) |
| 2024-06-09 | 今天對民主制度最明顯的威脅來自左翼，而不是右翼 | The Hill | 喬治華盛頓大學憲法教授Jonathan Turley 2024年，我們憲法的最大考驗可能是它能否在那些所謂“民主捍衛者”中倖存下 |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-tian-dui-min-105904618) |
| 2024-06-09 | 中國對臺灣可能實施隔離策略的深入分析（摘要） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-dui-ke-105896328) |
| 2024-06-09 | 2024年6月9日 美國的未來；科學的終點是神學 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-de-105877828) |
| 2024-06-08 | 英国人以“杀手本能”和“舰队街伦理”入侵美国新闻编辑室 | The Wrap | Natalie Korach 美国新闻媒体的危机在很短的时间内导致了一个意想不到的结果：英国编辑们入侵了高级新闻编辑室。专家们表示，这些编辑带 |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-ren-yi-105828025) |
| 2024-06-07 | 2024年6月7日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-105787625) |
| 2024-06-07 | 每日粵讀：2024年6月7日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-105761909) |
| 2024-06-05 | 每日粤讀：2024年6月6日（音頻通過附件收聽） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-105671546) |
| 2024-06-05 | 左派脫口秀主持人透露消息，檢察官要求將川普判刑一年 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zuo-pai-tuo-kou-105664797) |
| 2024-06-05 | 前聯邦調查局長科米談如何監禁川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qian-lian-bang-105664703) |
| 2024-06-04 | 每日粵讀：2024年6月5日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-105597600) |
| 2024-06-03 | 每日粵讀：2024年6月4日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-105537724) |
| 2024-06-03 | 2024年6月3日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-105496599) |
| 2024-06-02 | 每日粵讀：2024年6月3日（音頻在附件） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-105468167) |
| 2024-06-02 | 2024年6月2日 工業革命的發展及未來 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-6yue-ye-105434661) |
### 2024-05

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-05-31 | （國語視頻）獨立候選人小羅伯特·肯尼迪認爲川普判決和司法武器化 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-shi-pin-105320894) |
| 2024-05-31 | 2024年5月31日 川普被紐約法庭判有罪，下面會發生什麽？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-pu-105303943) |
| 2024-05-30 | 每日粵讀：2024年5月31日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-105270136) |
| 2024-05-30 | 每日粵讀：2024年5月30日 （音頻在附件） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-105228411) |
| 2024-05-29 | 川普總統周三中午在法庭外發表講話（國語配音） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zong-wu-105180551) |
| 2024-05-29 | 2024年5月29日 在紐約的川普案件陪審團將決定美國未來 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-de-105166958) |
| 2024-05-27 | 2024年5月27日 美國左派極權傾向；郭文貴案件開審 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-ji-105030319) |
| 2024-05-26 | 每日粵讀：2024年5月27日（音頻在附件） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-104997405) |
| 2024-05-26 | 2024年5月26日 中共黨史著作 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-104991908) |
| 2024-05-25 | 中國人不再仰望美國 | Washington Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-ren-bu-104942023) |
| 2024-05-25 | 聯邦政府多年來秘密知曉喬·拜登在官方訪問中與兒子的中國合作夥伴會面 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lian-bang-zheng-104937573) |
| 2024-05-24 | 2024年5月23日 中共又再次臺海軍演，威脅有多大？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-ci-104888624) |
| 2024-05-23 | 每日粵讀：2024年5月24日（音頻通過附件收聽） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-104825843) |
| 2024-05-23 | 李南央、龔小夏周三時評第三十期：川普紐約“封口費”刑事審判進入尾聲，重要看點 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-gong-104765392) |
| 2024-05-22 | 每日粵讀：2024年5月23日（音頻通過附件收聽） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-104763993) |
| 2024-05-22 | 2024年5月22日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-104727823) |
| 2024-05-21 | 每日粵讀：2024年5月22日（音頻在附件） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-104696904) |
| 2024-05-21 | 川普的審判可能會帮助而不是阻礙他競選白宮 | The Hill | Douglas E. Schoen、 Carly Cooperman 關於2024年總統選舉最緊迫的問題之一是88項重罪指控及其四次不同的審判將對前總統和共和黨 |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-de-shen-104694365) |
| 2024-05-21 | 美國海軍航空兵“藍色天使”的表演 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-hai-jun-104692370) |
| 2024-05-20 | 每日粵讀：2024年5月21日（音頻附件下載） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-104631329) |
| 2024-05-20 | 2024年5月20日 就香港議會無記名投票答觀衆問 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-yi-104598011) |
| 2024-05-19 | 每日粵讀，2024年5月20日（音頻見附件） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-104560719) |
| 2024-05-19 | 2024年5月19日 香港脫離英國時爲什麽沒有全民公投？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-li-104541373) |
| 2024-05-19 | 著名保守派家族成員布倫特·博澤爾因1月6日案件被判近四年監禁 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhu-ming-bao-pai-104540954) |
| 2024-05-18 | 報導：當郭文貴遇到班農 |  |  |  | [link](https://www.motherjones.com/politics/2022/02/guo-wengui-miles-guo-gettr-steve-bannon/) | y | [post](https://www.patreon.com/u80682909/posts/bao-dao-dang-guo-104487085) |
| 2024-05-17 | 紐約川普封口費案：川普的律師在激烈的交叉審訊中將證人科恩駁斥得體無完膚 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-chuan-pu-104462610) |
| 2024-05-17 | 亨特·拜登庭審前金主撤資 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-104460783) |
| 2024-05-17 | 2024年5月17日 川普審判；拜登要辯論；中俄關係 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-pu-104429333) |
| 2024-05-16 | 每日粵讀：2-24年5月17日 （音頻在附件） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-2-104401281) |
| 2024-05-16 | 馬克思主義是思想的大監獄 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ma-ke-si-zhu-yi-104396616) |
| 2024-05-16 | “布什的大腦”談拜登的大腦 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-shi-de-da-nao-104396179) |
| 2024-05-16 | 李南央、龔小夏周三時評第二十九期： |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-gong-104379407) |
| 2024-05-16 | 民主制度道德基礎的喪失 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-zhi-du-104379201) |
| 2024-05-15 | 每日粵讀：2024年5月16日（音頻見附件） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-104333417) |
| 2024-05-15 | 全球出生率急劇下降 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/quan-qiu-chu-lu-104332824) |
| 2024-05-15 | 東亞面臨的人口崩潰：以及它將如何重塑世界政治 |  | 尼古拉斯·埃伯斯塔德 在今後幾十年裡，東亞可能出現現代世界中最戲劇性的人口變化。 該地區所有主要國家——中國、日本、韓國和臺灣——即將進入人口減少時代，也就是說，這些國家的人口將急劇老齡化，並減少數以百萬人計的人口。 根據聯合國經濟社會事務部人口司的預測，2020年至205... |  |  | n | [post](https://www.patreon.com/u80682909/posts/dong-ya-mian-lin-104322551) |
| 2024-05-14 | 每日粵讀，2024年5月15日（音頻見附件） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-104269305) |
| 2024-05-14 | 面對司法戰川普民調一路領先 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mian-dui-si-fa-104268888) |
| 2024-05-14 | 民主黨呼籲換下拜登 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-hu-104268799) |
| 2024-05-14 | 越南的政治動蕩揭示了背離西方轉向中國的趨勢 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-nan-de-zheng-104268710) |
| 2024-05-14 | 檢察官的明星證人：騙子科恩和豔星丹尼爾斯 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jian-cha-guan-de-104246136) |
| 2024-05-13 | 每日閲讀：2024年5月14日（音頻附件下載） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-104200265) |
| 2024-05-13 | 新澤西州參議員鮑勃·梅嫩德斯（Bob Menendez）的審判周一開始 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-ze-xi-zhou-104194601) |
| 2024-05-13 | 民粹主義本身就是民主 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-cui-zhu-yi-104177994) |
| 2024-05-13 | 2024年5月13日：共產黨管治香港，港人是去是留？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-qu-104168995) |
| 2024-05-12 | 共和黨州檢察長啟動對司法部和川普檢察官通信的新調查 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-cha-104138375) |
| 2024-05-12 | 每日粵讀：2024年5月13日（音頻見附件） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-fu-104132216) |
| 2024-05-12 | 2024年5月12日 中國經濟是否能生存下去？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-ji-104109131) |
| 2024-05-11 | 從25年監禁到僅四個月：揭秘加密貨幣億萬富翁CEO之間的最終裁決 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cong-25nian-jian-104054988) |
| 2024-05-11 | 為哈馬斯而瘋狂的女性 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-ha-ma-si-er-104052646) |
| 2024-05-10 | 亞伯拉罕的後裔們——我們像進行宗教戰爭一樣在政治戰場上格鬥 |  | 沃爾特·拉塞爾·米德 （國語視頻） 社會學家彼得·伯格說過，按照民調數據，瑞典是世界上最沒有宗教信仰的國家，印度是最有宗教信仰的國家，而美國則相當於一個由瑞典人統治的印度。至今仍然如此，許多美國知識分子、行政人員、金融界人士，甚至富有創意的精英個人都不參與有組織的宗教活動，... |  |  | n | [post](https://www.patreon.com/u80682909/posts/ya-bo-la-han-de-104029911) |
| 2024-05-10 | 2024年5月10日 川普與拜登選舉局勢；示威學生是什麽人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-pu-103999750) |
| 2024-05-09 | 每日粵讀：2024年5月10日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-103970650) |
| 2024-05-09 | 對習近平來說，宗教就是力量 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-xi-jin-ping-103969595) |
| 2024-05-08 | 每日粵讀：2024年5月9日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-103903435) |
| 2024-05-08 | TikTok就美國政府計劃禁止其應用提起訴訟 — 現在該怎麼辦？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tiktokjiu-mei-fu-103896980) |
| 2024-05-08 | 喬治亞上訴法院將審查川普案件關於地方檢察官資格的決定，進一步推遲了審判 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-zhi-ya-su-103894663) |
| 2024-05-08 | 大選臨近，喬治亞州政府監管組指出2020年選舉计票失誤 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-xuan-lin-jin-103884604) |
| 2024-05-08 | 川普機密文件案審判無限期暫停 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-ji-mi-103873952) |
| 2024-05-08 | 2024年5月8日 美國深層政府與國會 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-fu-103872561) |
| 2024-05-08 | Z世代陷入更深的債務泥潭 |  | Oyin Adedoyin                     年輕的美國人在開始職業生涯時背負著比他們前幾代人更多的信用卡債務。 這種財務負擔可Z世代能會 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zshi-dai-xian-ru-103845065) |
| 2024-05-08 | 粵讀完整版，2024年5月8日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-wan-zheng-103845250) |
| 2024-05-08 | 美國的寡頭統治 |  | 克裡斯托弗·羅奇（Christopher Roach） 我們正處在總統競選年。 對於像我這樣的政治迷 |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-gua-103845014) |
| 2024-05-07 | 梅內德斯和庫埃爾案引發了對國會外國影響的警鐘 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-nei-de-si-he-103820020) |
| 2024-05-07 | 紐約法官對川普的辯護關鍵證人施加禁言令 |  | 華盛頓觀察報首席政治記者Byron York   法官對川普的辯護關鍵證人施加禁言令—— 前總統唐納德·川普的虛假記帳審判現在已經進入第四周。 本報多次指出，最 |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-fa-guan-103808617) |
| 2024-05-06 | 左翼神話的終結 |  | Victor Davis Hanson 粵語視頻：https://youtu.be/VDGQHiIhRyc 當前，在大部分藍州、據稱是精英階層的校園中發生的激進且經常帶有暴力的抗議活動以有毒的方式暴露了左翼的真面目。 然而，出人意料的是，校園裡的瘋狂行為為全國釐清了一些道德... |  |  | n | [post](https://www.patreon.com/u80682909/posts/zuo-yi-shen-hua-103777367) |
| 2024-05-06 | 每日粵讀，2024年5月7日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-yue-du-103777067) |
| 2024-05-06 | 尋找“雙贏 ”的習近平尋找歐洲最薄弱的環節 |  | 邁克爾·謝里丹  中國領導人此訪旨在為歐洲大陸一些不自由的離群者祈福，並削弱跨大西洋關係。  習近平近五年 |  |  | n | [post](https://www.patreon.com/u80682909/posts/xun-zhao-shuang-103756401) |
| 2024-05-06 | 2024年5月6日 解讀川普每個案件的進展 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-du-103737888) |
| 2024-05-06 | 民主黨眾議員Cuellar和他的妻子被控受賄和洗錢罪（國語視頻） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-yi-103709386) |
| 2024-05-05 | 覺醒派CEO導致公司股票大跌 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jue-xing-pai-zhi-103705624) |
| 2024-05-05 | 川普副總統候選人的優缺點：九名有希望者各自的利弊 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-fu-zong-103699720) |
| 2024-05-05 | 小羅伯特·肯尼迪正設法讓拜登退出總統競選（粵語視頻見下面鏈接） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xiao-luo-bo-te-103675348) |
| 2024-05-05 | 2024年5月5日 中國經濟危機？五四運動及其歷史影響 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-ji-103675158) |
| 2024-05-04 | 檢察官承認川普私藏文件案的關鍵證據已被篡改（國語視頻) |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jian-cha-guan-pu-103625949) |
| 2024-05-04 | 大學面臨憤怒的家長的抗議浪潮（國語視頻） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-xue-mian-lin-103617634) |
| 2024-05-03 | 學霸的末路（國語視頻） |  | 沃爾特·羅素·米德（Walter Russell Mead）   如果某人患上總是假裝自己在扮演某個舞臺角色的綜合症，他未必一定要壓抑這種自我懷疑和偽裝的衝動。 |  |  | n | [post](https://www.patreon.com/u80682909/posts/xue-ba-de-mo-lu-103597036) |
| 2024-05-03 | 美國司法部公告：王雁平認罪，判刑之外罰款十四億美元 |  |  |  | [link](https://www.justice.gov/usao-sdny/pr/yvette-wang-pleads-guilty-over-1-billion-fraud-conspiracy) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-si-fa-bu-103580080) |
| 2024-05-03 | 2024年5月3日：美國大學閙文革，對今年的選舉有什麽影響？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-5yue-da-103560333) |
| 2024-05-03 | 郭文貴助手王雁平認罪 |  |  |  | [link](https://www.motherjones.com/politics/2024/05/feds-get-a-guilty-plea-from-aide-to-chinese-mogul-guo-wengui-thats-bad-for-steve-bannon/) | y | [post](https://www.patreon.com/u80682909/posts/guo-wen-gui-zhu-103555591) |
| 2024-05-01 | 多少校園抗議者會變成恐怖分子？記住60年代！ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/duo-shao-xiao-yi-103463838) |
| 2024-05-01 | 哥倫比亞大學抗議者在警方進入校園後被拘留 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ge-lun-bi-ya-da-103463766) |
### 2024-04

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-04-30 | DEI 征服斯坦福大学 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dei-zheng-fu-si-103383213) |
| 2024-04-30 | 隨著民調下滑，拜登尋求媒體幫助 |  | Byron York 星期日帶來了更多的壞消息，CNN的一項新民意調查顯示，在一個全國範圍的對決中，前總統唐納德·川普以6個百分點的優勢領先於喬·拜登，49%對43%，在包括羅伯特·甘迺迪和一些次要的左翼候選人的競選中，川普領先幅度為9個百分點，42%對33%。 民調中一個... |  |  | n | [post](https://www.patreon.com/u80682909/posts/sui-zhu-min-diao-103383020) |
| 2024-04-30 | 人工智能的下一步：專制傾向？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ren-gong-zhi-de-103343141) |
| 2024-04-30 | 義大利總理喬爾吉亞·梅洛尼的溫和革命 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-da-li-zong-li-103341404) |
| 2024-04-30 | “Z世代”會取消美國嗎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zshi-dai-hui-qu-103333493) |
| 2024-04-30 | 川普的英國“人肉炸彈” |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-de-ying-103332862) |
| 2024-04-29 | 拜登正在應對選民對川普首個任期的懷舊情緒 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-zheng-103281655) |
| 2024-04-29 | 2024年4月29日，香港投行大量炒魷魚；馬斯克的新AI技術 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-da-103273029) |
| 2024-04-28 | 巴爾的摩地方報紙報導：前體育教師被控用人工智慧陷害校長 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ba-er-de-mo-di-103244218) |
| 2024-04-28 | 川普身後的女人：美國最令人畏懼且最不為人知的政治操盤手 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-shen-de-103220922) |
| 2024-04-28 | 2024年4月28日 人工智能革命，如何利用？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-ge-103208451) |
| 2024-04-28 | 白宮失敗的政變企圖：驅逐拜登新聞秘書卡琳·珍皮埃爾 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-gong-shi-bai-103203846) |
| 2024-04-28 | 競選征途上的摧毁性的震撼 |  | 羅傑·金波爾   我敢打賭，關於唐納德·川普的考驗和磨難——尤其是考驗——已經寫了至少一百萬字。在這裡，我在《美國偉大》杂志和其他地方也寫了不少。 左派的一些故 |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-xuan-zheng-103202370) |
| 2024-04-27 | 沒有人有權在我的家裡抗議 |  | Erwin Chemerinsky，加州大學伯克利分校法學院院長 作為一名憲法學者和加州大學伯克利分校法學院的院長，我堅決捍衛在公共論壇上發表言論的權利。但在以色列哈馬斯戰爭的激烈辯論中，似乎有些人對哪些場合是公共場合、哪些不是感到混淆。直到最近，我和我的妻子——加州大學伯... |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-you-ren-you-103182293) |
| 2024-04-26 | 網路城市的崛起 |  | 沃爾特·拉塞爾·米德   在非洲，每年約有兩百萬頭角馬從塞倫蓋蒂大草原遷徙到馬賽馬拉，然後再返回，在講述自然界的紀錄片中不難找到各種片段，展示著角馬迎著定期聚集 |  |  | n | [post](https://www.patreon.com/u80682909/posts/wang-lu-cheng-de-103131211) |
| 2024-04-26 | 2024年3月26日：最高法院就川普行政豁免權辯論；TikTok是否能禁？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-fa-103095913) |
| 2024-04-25 | 司法部文件：史蒂夫·班農是10億美元欺詐案的“共謀者” |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/si-fa-bu-wen-shi-103033597) |
| 2024-04-25 | 紐約州立法防止非法佔領私人住宅 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-zhou-li-103004263) |
| 2024-04-23 | 對唐納德·川普的法律戰持續升級 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-tang-na-de-102927717) |
| 2024-04-23 | 當你有了槍砲，為什麼還需要黃油？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dang-ni-you-liao-102926573) |
| 2024-04-23 | 《華爾街日報》報道：耶魯大學抗議活動演變成暴力事件 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ye-102887265) |
| 2024-04-23 | 歐洲如果不重新武裝，北約將自毀 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ou-zhou-ru-guo-102887163) |
| 2024-04-22 | 2024年4月22日 從陌生的世界回顧歷史 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-mo-102831824) |
| 2024-04-22 | 關於美國對話政策的辯論 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guan-yu-mei-guo-102819931) |
| 2024-04-21 | 俄羅斯五種可能的前途 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/e-luo-si-wu-ke-102796989) |
| 2024-04-20 | 眾議院通過了總額為950億美元的外國戰爭法案 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-yi-yuan-e-102745142) |
| 2024-04-20 | 觀點：拜登的《第九條》規則增加了對婦女的歧視 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guan-dian-bai-de-102742436) |
| 2024-04-20 | 福克斯新聞報導：拜登廢除川普時代的《第九條》規定，迴避了女子體育中的跨性別運動員問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fu-ke-si-xin-wen-102742385) |
| 2024-04-20 | 英國《衛報》報導：赴美中國留學生抱怨被審問與驅逐 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-wei-bao-102735358) |
| 2024-04-19 | 《外交事務》雜志長文：俄羅斯五種可能的前途 | Foreign Affairs |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-102683709) |
| 2024-04-19 | 2024年4月19日 美國對華是否會有新制裁？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-102672178) |
| 2024-04-19 | 將以色列與伊朗衝突的經驗教訓應用到台灣 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jiang-yi-se-lie-102650050) |
| 2024-04-19 | 中國外交官正在為TikTok進行游説 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-wai-102649852) |
| 2024-04-19 | 《愛國主義的衰落意味著國家和民族的自殺》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ai-guo-zhu-yi-de-102649529) |
| 2024-04-17 | 最高法院在審理與一月六日起訴有關的司法程序 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-gao-fa-yuan-102565356) |
| 2024-04-17 | 川普正在打憲法保衛戰 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zheng-102565278) |
| 2024-04-17 | 菁英們喜歡「深層政府」，因為他們厭惡美國人民 |  | 马克·卢比奥 唐納德·川普有一種難以置信的能力，可以把他的政治對手引誘成正好是他指控的那种東西。 如果川普說自由派菁英討厭民主，他們就會捏造一個激進的法律理論來阻止他參選。如果川普說民主黨正在政治武器化司法系統，他們就會提出新奇的訴訟，旨在使他破產。如果川普說美国政府中有人... |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-ying-men-xi-102565160) |
| 2024-04-17 | 2024年4月17日 中共的好話與壞事 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-de-102526453) |
| 2024-04-16 | 在伊朗襲擊以色列後，美國如何努力撮合了反擊的脆弱聯盟 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-yi-lang-xi-102498705) |
| 2024-04-16 | 國家公共廣播網將發出批評意見的資深編輯停職 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-jia-gong-bo-102498590) |
| 2024-04-16 | 在川普審判日民調的顯著對比 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-chuan-pu-pan-102495536) |
| 2024-04-16 | 美國政治鐘擺的失靈 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zheng-de-102494374) |
| 2024-04-16 | AP-NORC民意調查：在紐約刑事案件中，7成美國人支持川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ap-norcmin-yi-pu-102494280) |
| 2024-04-15 | 巴西初露專制的徵兆 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ba-xi-chu-lu-zhi-102397172) |
| 2024-04-15 | 拜登非但感受不到我們的痛苦，還嘲諷我們 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-fei-dan-102395228) |
| 2024-04-15 | 2024年4月15日 美國的保守派有沒有作努力？伊朗襲擊之後的國際局勢 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-de-102395356) |
| 2024-04-15 | 《華爾街日報》：嬰兒潮一代買下了大房子，現在他們不願搬家 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-er-102387879) |
| 2024-04-15 | 前聯邦選舉委員會主席：川普在紐約最有力的辯護 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qian-lian-bang-102384351) |
| 2024-04-14 | 保證引發全球範圍戰爭的十種方法 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bao-zheng-yin-fa-102363455) |
| 2024-04-14 | 《紐約時報》民調：四年後，一些選民更加正面地回顧川普的總統任期 | NYT |  |  | [link](https://1ft.io/proxy?q=https%3A%2F%2Fwww.nytimes.com%2F2024%2F04%2F14%2Fus%2Fpolitics%2Fpoll-trump-views.html) | y | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-102362084) |
| 2024-04-14 | 2024年4月14日 美日同盟；伊朗襲擊以色列；拜登政府國際政策 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-ri-102327363) |
| 2024-04-14 | 拜登帶來的危險的世界 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-dai-lai-102322362) |
| 2024-04-14 | 伊朗大批無人機周六晚間襲擊以色列，美國幫助攔截 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-lang-da-pi-wu-102320294) |
| 2024-04-13 | 歐洲學者：中俄未來的衝突 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ou-zhou-xue-zhe-102292353) |
| 2024-04-13 | 美國傳統基金會：政府武器化討論會 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-chuan-ji-102264719) |
| 2024-04-13 | 哈佛大學突然改變政策，下一入學年度將要求標準化測試 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-da-xue-tu-102251292) |
| 2024-04-12 | 《紐約時報》：俄亥俄州參議員萬斯談他爲什麽投票反對繼續支持烏克蘭戰爭 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-102249915) |
| 2024-04-12 | 《華爾街日報》：美國的O.J.辛普森時代 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-de-102235834) |
| 2024-04-12 | 2024年4月12日 日臻成熟的AI技術幫助打破媒體壟斷和封鎖 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-ri-102213640) |
| 2024-04-12 | 不再需要特別檢察官： |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-zai-xu-yao-te-102207449) |
| 2024-04-12 | 中國海軍規劃者從烏克蘭使用無人水面艦艇中學到了什麼 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-hai-wu-102204975) |
| 2024-04-11 | 《金融時報》美國的通脹與政治 | FT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-rong-shi-bao-102151938) |
| 2024-04-10 | 普京與習的邪惡聯盟：西方無法在俄羅斯和中國之間製造分裂 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/pu-jing-yu-xi-de-102104356) |
| 2024-04-10 | 《耶倫在中國：失敗是唯一的選項》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ye-lun-zai-zhong-102093043) |
| 2024-04-10 | 2024年4月10日 馬斯克與巴西法官對壘；川普在美國的案件最新發展 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-ma-102080269) |
| 2024-04-09 | 公共廣播網如何失去了公眾的信任 |  |  |  | [link](https://www.thefp.com/p/npr-editor-how-npr-lost-americas-trust) | y | [post](https://www.patreon.com/u80682909/posts/gong-gong-guang-102046879) |
| 2024-04-09 | 參議院、眾議院和白宮可能喺11月全部易主 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/can-yi-yuan-yi-102032891) |
| 2024-04-09 | 評估俄烏戰爭第三年的中國的烏克蘭政策 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ping-gu-e-wu-di-102032157) |
| 2024-04-08 | 給加拉格爾衆議員的一封公開信 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gei-jia-la-ge-er-101980202) |
| 2024-04-08 | “人口懸崖”即將到來，大學必須做好準備： |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ren-kou-xuan-ya-101972660) |
| 2024-04-08 | 2024年4月8日 耶倫去中國幹什麽？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-ye-101948857) |
| 2024-04-07 | 未成年人中的跨性別主要是一種時尚 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-cheng-nian-101919286) |
| 2024-04-07 | 哈利·波特的作者羅琳：什麽是女性 |  |  |  | [link](https://twitter.com/jk_rowling/status/1776616861888655835?s=46&t=-_2GpG8wfUWSVFbOLEmVNQ) | y | [post](https://www.patreon.com/u80682909/posts/ha-li-bo-te-de-101905118) |
| 2024-04-07 | 《華爾街日報》：一場關於假訊息的十月驚喜即將來臨 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-yi-101881198) |
| 2024-04-06 | 能讀懂這段笑話的人基本上明白了今日的美國政治 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/neng-du-dong-zhe-101840514) |
| 2024-04-06 | 《紐約客》——中國學生在美國的體驗（三） | New Yorker |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-ke-zhong-101824105) |
| 2024-04-06 | 《紐約客》：中國學生的美國體驗 | New Yorker |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-ke-zhong-101821971) |
| 2024-04-05 | 2024年4月5日 美國大選的“十月驚奇” |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-da-101768027) |
| 2024-04-05 | "機器人不帶感情地做到了"：以色列使用AI識別37000個哈馬斯目標。 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ji-qi-ren-bu-dai-101759035) |
| 2024-04-04 | 在75歲時，北約是否已經過時？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-75sui-shi-yi-101733100) |
| 2024-04-04 | 波音公司發生了什麽 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bo-yin-gong-si-101732873) |
| 2024-04-04 | 《經濟學人》文章：習近平正發送著混合訊息給西方的老闆們和投資者 | Economist |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-101732762) |
| 2024-04-03 | 美國正在輸掉與中國的鞋子競賽 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zheng-yu-101659547) |
| 2024-04-03 | 中國仍在崛起  ——不要低估世界第二大經濟體 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-reng-101659261) |
| 2024-04-03 | 2024年4月3日 香港23條會導致什麽政治後果？美國猶太人的處境 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-mo-101634811) |
| 2024-04-02 | Chronicles 雜志文章：烏克蘭戰爭兩年後的反思 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chronicles-za-wu-101601245) |
| 2024-04-02 | 《哈利波特》作者JK Rowling 挑戰蘇格蘭的“仇恨犯罪法”立法 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-li-bo-te-zuo-101563481) |
| 2024-04-02 | 如果“多樣性是我們的優勢”，為什麼我們的軍隊這麼弱？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ru-guo-duo-yang-101562679) |
| 2024-04-01 | 川普副總統選擇進入嚴肅階段 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-fu-zong-101522495) |
| 2024-04-01 | 大多數國家的出生率正在急劇下降，世界尚未準備就緒 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-duo-shu-guo-101510636) |
### 2024-03

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-03-31 | 《華爾街日報》社論：即將來臨的電力危機 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ji-101458995) |
| 2024-03-31 | 我看起來幾歲？（粵語和國語音頻請通過下方附件鏈接收聽） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-kan-qi-lai-ji-101449642) |
| 2024-03-31 | 2024年3月21日 自由亞洲電臺從香港撤離 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-zi-101420079) |
| 2024-03-31 | 復活節的反思（粵語和國語音頻通過附件收聽） |  |  | 【作者簡介】Roger Kimball 是 The New Criterion 雜志的主編以及Encounter Books的出版人. | [link](https://amgreatness.com/2024/03/31/easter-reflections-george-washingtons-farewell-address-in-todays-america/) | y | [post](https://www.patreon.com/u80682909/posts/fu-huo-jie-de-si-101415147) |
| 2024-03-31 | 《外交事务》杂志：新的專制聯盟（粵語、國語音頻見附件） | Foreign Affairs |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-101413209) |
| 2024-03-30 | 國語《縱深信息》節目：民主黨人都到哪裏去了？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-zong-shen-101357437) |
| 2024-03-29 | 《金融時報》：全球恐怖主義正在卷土重來嗎？ | FT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-rong-shi-bao-101337898) |
| 2024-03-29 | 在2024年，數碼是政治之王 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-2024nian-shu-101337182) |
| 2024-03-29 | 大學學位的價值正在下降，但它仍然是一項好投資 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-xue-xue-wei-101269784) |
| 2024-03-28 | 進步主義者已損害了公眾對我們法律體系的信心 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-bu-zhu-yi-yi-101265049) |
| 2024-03-28 | 「說教式的女性」正在破壞拜登的勝選機會 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shuo-jiao-shi-de-101264293) |
| 2024-03-27 | 看起來很像第二次世界大戰 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/kan-qi-lai-hen-101205356) |
| 2024-03-27 | 《時代周刊》：為什麼美國在南中國海對抗中國面臨一個微妙的平衡問題 | Time |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shi-dai-zhou-kan-101205174) |
| 2024-03-27 | 2024年3月28日：Truth Social 上市，川普身價倍增，好人好報？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-pu-101186108) |
| 2024-03-27 | 《華盛頓郵報》：川普的Truth Social在DJT股票首次公開上市中飆升 | Washington Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-pu-101164743) |
| 2024-03-26 | 對川普的起訴成為給他競選的政治禮物 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-chuan-pu-de-101142640) |
| 2024-03-26 | 英國《獨立報》報道：  烏克蘭如何成為伊斯蘭「哈里發國」領袖的藏身地 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-du-li-101071278) |
| 2024-03-25 | Politico： 智能手機如何扭曲了Z世代 | Politico |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/politico-zhi-ji-101071010) |
| 2024-03-25 | 《大西洋理事會》專家：美中之間的衝突可能會持續多年。 | Atlantic Council |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-xi-yang-li-de-101070766) |
| 2024-03-25 | 2024年3月25日 中國經濟是否已經全面休克？國家控制導致經濟熄火。 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-ji-101037757) |
| 2024-03-24 | 《新聞周刊》報道：伊斯蘭國再度崛起 | Newsweek |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-zhou-kan-100993239) |
| 2024-03-24 | 2024年3月24日 香港人：求人不如求自己 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-bu-100976170) |
| 2024-03-24 | 《華爾街日報》報道：在俄羅斯音樂廳的襲擊中死亡人數超過130，嫌疑人被拘留 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-e-100970913) |
| 2024-03-23 | 西方存在道德問題——我們的道德混亂是自取滅亡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-fang-cun-zai-100916259) |
| 2024-03-23 | 前哈佛大學校長薩默斯談哈佛的問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qian-ha-fo-da-sa-100915499) |
| 2024-03-22 | 2024年3月22日 川普案件追蹤，是否能逢凶化吉？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-pu-100866827) |
| 2024-03-21 | 鮑布林斯基：喬·拜登就是出售的「品牌」 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bao-bu-lin-si-ji-100828777) |
| 2024-03-20 | 2024年3月20日 香港23條立法後國際的反應 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-li-100767946) |
| 2024-03-20 | 建議送給監獄中的朋友的第一批書 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/jian-yi-song-gei-100724689) |
| 2024-03-20 | 彼得·納瓦羅從聯邦監獄發出的訊息 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bi-de-na-wa-luo-100723580) |
| 2024-03-19 | 美聯社：香港立法會一致通過另一法律，賦予政府更多權力遏制異議 | AP |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-lian-she-li-100695824) |
| 2024-03-19 | 《經濟學人》 長篇深入分析：中國、俄羅斯和伊朗如何建立了更緊密的聯繫 | Economist |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-100693953) |
| 2024-03-19 | 新的「新語言」 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-de-xin-yu-100680316) |
| 2024-03-18 | 最高法院在言論審查案件中意見分歧 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-gao-fa-yuan-100631564) |
| 2024-03-18 | 2024年3月18日 自由的代價；給監獄中的朋友送什麽書 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-zi-100599899) |
| 2024-03-17 | 拜登對於競選連任的努力感到憤怒和焦慮 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-dui-yu-100554273) |
| 2024-03-17 | 2024年3月17日 探討新的人工智能時代與人類自由的關係 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-de-100536519) |
| 2024-03-17 | 《華爾街日報評論》：誰真正發布了羅伯特·許報告？ | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-fa-100532400) |
| 2024-03-17 | 憲法專家：謊言的氣味 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xian-fa-zhuan-de-100530967) |
| 2024-03-15 | 法庭文件顯示，中國大亨向班農、福克斯新聞和Gettr匯入數百萬美元 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fa-ting-wen-jian-100448513) |
| 2024-03-15 | 2024年3月15日 談談自由市場與馬克思主義理論 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-zi-100423891) |
| 2024-03-15 | 新通脹數字持續讓經濟憂慮處於焦點 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-tong-zhang-100416466) |
| 2024-03-14 | 《華爾街日報》評論：民主黨反川普法律戰的高昂代價 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-pu-100392981) |
| 2024-03-14 | 路透社獨家報道：川普曾授權中央情報局對中國展開秘密影響力行動 | Reuters |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lu-tou-she-du-pu-100355932) |
| 2024-03-13 | 《華爾街日報》評論：美國面臨的威脅：是全球混亂還是“橙色危機”？ | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-de-100333986) |
| 2024-03-13 | 「并非無罪」：特別檢察官羅伯特·許在國會面對激烈抨擊 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bing-fei-wu-zui-100324795) |
| 2024-03-13 | 儘管川普反對，眾議院共和黨還是要禁止TikTok |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-guan-chuan-100324386) |
| 2024-03-13 | 2024年3月13日 習近平啓用唯唯諾諾者；美國芯片業前世今生 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-xi-100295685) |
| 2024-03-12 | 哈佛不再有真理 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-bu-zai-you-100258719) |
| 2024-03-12 | 《國會山報》：D-E-I殺死了拜登的芯片法案 | The Hill |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-shan-bao-100257627) |
| 2024-03-12 | Vance參議員的新提案將揭露拜登對烏克蘭戰爭的真實費用 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/vancecan-yi-yuan-100257296) |
| 2024-03-11 | 《華爾街日報》：拜登的國家安全顧問在混亂的世界中導航 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-de-100193122) |
| 2024-03-11 | 民主的敵人是民主黨的左翼 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-de-di-de-100192990) |
| 2024-03-11 | 2024年3月11日 大陸房地產政策調整，人民房產夢碎 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-da-100162705) |
| 2024-03-11 | 中國房地產危機尚未觸底 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-fang-100156847) |
| 2024-03-10 | 美國國際戰略研究中心CSIS報告：中國在國防工業中發展速度超過美國 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-ji-100116842) |
| 2024-03-10 | 2024年3月10日 美國左禍，趙安吉之死依舊是謎團 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-ji-100100836) |
| 2024-03-10 | 莎士比亞對抗超人類主義者 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/sha-shi-bi-ya-yi-100100514) |
| 2024-03-10 | 2024年競選活動的骯髒小秘密 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-jing-de-100095197) |
| 2024-03-09 | 余傑：美國左禍與自由危機（國語音頻見附件） |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/yu-jie-mei-guo-100078083) |
| 2024-03-09 | 《華爾街日報》發表長篇調查文章揭露趙安吉的死亡內幕 | WSJ |  | 原文鏈接：https://www.wsj.com/real-estate/angela-chao-death-texas-tesla-safety-c435daa0?mod=e2tw | [link](https://www.wsj.com/real-estate/angela-chao-death-texas-tesla-safety-c435daa0?mod=e2tw) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-fa-100043834) |
| 2024-03-08 | 2024年3月8日 拜登國情咨文繼續製造對立與分歧 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-zi-99988134) |
| 2024-03-08 | 國情咨文中看到的是憤怒的拜登 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-qing-zi-wen-99981822) |
| 2024-03-07 | 學校應該裁掉DEI部門 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xue-xiao-ying-99961978) |
| 2024-03-07 | 學校花費巨款推動左翼政策“DEI”（多樣、平等、包容） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xue-xiao-hua-fei-99961843) |
| 2024-03-07 | 尼爾·弗格森：知識分子的背叛 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ni-er-fu-ge-sen-99957222) |
| 2024-03-06 | 拜登不只是老了 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-bu-zhi-99893868) |
| 2024-03-06 | 拜登的最大噩夢：黑人和西班牙裔支持川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-de-zui-99893679) |
| 2024-03-06 | 川普從未失去對共和黨的控制，他只是加強了自己的掌控 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-cong-qu-99893569) |
| 2024-03-06 | 七個通過超級星期二觀察到的與十一月大選有關的現象 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qi-ge-tong-guo-99893457) |
| 2024-03-06 | 2024年3月6日 超級星期二，川普對決拜登無懸念 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-ji-99858242) |
| 2024-03-05 | 《華爾街日報》：美國餐飲業面臨的經濟壓力 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ye-99826225) |
| 2024-03-05 | 《金融時報》報道：決定美國總統競選結果的六個搖擺州 | FT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-rong-shi-bao-99825903) |
| 2024-03-04 | 非洲對中國數字依賴的代價 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fei-zhou-dui-guo-99747853) |
| 2024-03-04 | 美國是否高估了中國的力量？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-shi-fou-99746968) |
| 2024-03-04 | 2024年3月4日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-99745634) |
| 2024-03-04 | 美國聯邦最高法院九比零裁決：州政府無權將川普的名字剔除出選票 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-lian-zui-99745440) |
| 2024-03-03 | 紅色州經濟蓬勃發展 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hong-se-zhou-ji-99656434) |
| 2024-03-03 | 2024年3月3日 歐洲議會指台灣與中國互不隸屬，香港是否亦必須有民選政府？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-3yue-ou-99655326) |
| 2024-03-03 | 錢、權力與迎合中國民族主義的危險 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qian-quan-li-yu-99648653) |
| 2024-03-02 | 基辛格和「緩和」的真正含義：重新打造冷戰戰略應對中國的挑戰 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ji-xin-ge-he-he-99621947) |
| 2024-03-02 | 要扭转美國政治衰敗的並非太遲 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yao-niu-zhuan-de-99611170) |
| 2024-03-02 | 美國的癱瘓與衰落 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-tan-99588620) |
| 2024-03-01 | 粵語版：中央情報局在烏克蘭 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-ban-zhong-99567196) |
| 2024-03-01 | 2024年三月一日 用新技術打破輿論封鎖；川普案件的最新進展 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-san-yue-99528377) |
### 2024-02

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-02-29 | 范妮·威利斯和納森·韋德被指控違反喬治亞州律師道德準則 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fan-ni-wei-li-si-99500395) |
| 2024-02-29 | 在共和黨人質詢中，亨特·拜登表示父親未參與商業交易 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-gong-he-dang-99499902) |
| 2024-02-29 | 大學正在使我們變笨 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-xue-zheng-zai-99470979) |
| 2024-02-29 | 哈維爾·米萊的阿根廷休克療法是一場大賭博 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-wei-er-mi-lai-99468851) |
| 2024-02-29 | 川普的外交政策將與拜登的有所不同 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-de-wai-99467714) |
| 2024-02-29 | 《金融時報》：第二個川普任期在貿易上與第一個有可能的區別 | FT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-rong-shi-bao-99466061) |
| 2024-02-28 | 民主黨的昔日明星成爲川普副總統提名人選之一 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-de-99380611) |
| 2024-02-28 | 奧巴馬時期的中央情報局要求外國情報機構監視川普競選活動 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ao-ba-ma-shi-qi-99381986) |
| 2024-02-28 | 2024年2月29日 香港基本法23條咨詢期結束；川普穩獲黨内提名 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-2yue-ji-99380724) |
| 2024-02-28 | 《華盛頓郵報》經濟繁榮，移民是關鍵 | Washington Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-ji-99374307) |
| 2024-02-27 | 馮·德萊恩的第二任期：走向獨裁的歐洲聯盟？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/feng-de-lai-en-99314474) |
| 2024-02-27 | 拜登家族的躲避犯罪追查的技巧是祖傳的 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-jia-zu-99314272) |
| 2024-02-27 | 《華爾街日報》評論：被禁言後怎麽去索賠？ | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-mo-99311290) |
| 2024-02-27 | MSNBC：强大的國際貨運工會主席為何要拉攏川普？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/msnbc-qiang-da-99308039) |
| 2024-02-26 | 最高法院將裁決科技公司是否能對客戶進行言論審查 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-gao-fa-yuan-99245892) |
| 2024-02-26 | 間諜戰爭：CIA如何秘密幫助烏克蘭對抗普京 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jian-die-zhan-he-99242931) |
| 2024-02-26 | 2024年2月26日 紐約對川普的罰款判決違反憲法第八修正案 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-2yue-pu-99241323) |
| 2024-02-26 | 新一年，新選舉，新通俄門 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-yi-nian-xin-99236080) |
| 2024-02-25 | 用人工智能做的漫畫 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yong-ren-gong-de-99211871) |
| 2024-02-25 | 亨特·拜登展示了他父親已不再控制事態發展 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-99196070) |
| 2024-02-25 | 唐納德·川普如何成為無敵者 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tang-na-de-chuan-99194892) |
| 2024-02-25 | Politico 報道：總統競選的籌款機器正陷入停滯 | Politico |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/politico-bao-dao-99121150) |
| 2024-02-24 | 喬治亞肥皂劇最新劇情：手機證據 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-zhi-ya-fei-99119926) |
| 2024-02-23 | 2024-02-23 美國情報機構深度捲入美國國内政治 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024-02-23-mei-99063564) |
| 2024-02-23 | 《華爾街日報》評論：在 FBI 的垃圾中篩選信息 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-de-99058149) |
| 2024-02-23 | 美國人如何對索羅斯資助的檢察官產生反感 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-ren-ru-99056595) |
| 2024-02-22 | 最近四年大學畢業生中超過一半的人找到的工作都不盡如人意 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-jin-si-nian-99001389) |
| 2024-02-22 | 《外交政策》雜志書評：烏克蘭不是普京的戰爭，而是俄羅斯的戰爭 | Foreign Policy |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-zheng-e-99000353) |
| 2024-02-22 | 美國五角大廈從兩年的烏克蘭戰爭中學到了什麼 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-wu-jiao-98998577) |
| 2024-02-22 | 傑布·布什在《華爾街日報》發文：埃隆·馬斯克和唐納德·川普案件危及法治 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jie-bu-bu-shi-er-98997026) |
| 2024-02-21 | 2024年2月21日 美國卡車司機發起對紐約的抵制 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-2yue-si-98947098) |
| 2024-02-21 | 國務院就新聞審查問題威脅國會 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-wu-yuan-jiu-98946911) |
| 2024-02-21 | 英國《衛報》評論：美國司法部必須撤銷對朱利安·阿桑奇的間諜指控 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-wei-bao-98945507) |
| 2024-02-21 | 烏克蘭已無法取得勝利：重新評估在烏克蘭阿夫迪夫卡事件後的美國援助 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wu-ke-lan-yi-wu-98931075) |
| 2024-02-21 | 《華爾街日報》評論：拜登版本的美國的悲劇 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-de-98930146) |
| 2024-02-20 | 范斯參議員在《金融時報》發文：歐洲必須自立自強於防務 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fan-si-can-yi-fa-98832953) |
| 2024-02-20 | 拜登對特別檢察官報告的荒謬詮釋可能讓他面臨彈劾 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-dui-te-98829666) |
| 2024-02-20 | 《華爾街日報》：華爾街對過熱的經濟數據反應冷淡 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-er-98826894) |
| 2024-02-19 | 聯邦政府官僚機構正在日以繼夜預防川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lian-bang-zheng-98803871) |
| 2024-02-19 | 赫伯特·胡佛總統在今年競選中受到奇怪的關注 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/he-bo-te-hu-fo-98789172) |
| 2024-02-19 | 副總統哈里斯加大競選力度 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fu-zong-tong-ha-98772322) |
| 2024-02-19 | 拜登派系的妄想與虛構的現實 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-pai-xi-98760214) |
| 2024-02-18 | 《Politico》長篇調查報告：拜登弟弟捲入的醫院腐敗案 | Politico |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/politico-chang-98739789) |
| 2024-02-18 | 支援川普的卡車司機因法官判決後拒絕駛往紐約 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhi-yuan-chuan-98726637) |
| 2024-02-18 | 缺乏可信度嚴重損害了美國的威懾力 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/que-fa-ke-xin-du-98700588) |
| 2024-02-18 | 對川普的骯髒判決正在考驗紐約法律體系的正直性 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-chuan-pu-de-98699985) |
| 2024-02-17 | 普通美國人的狀況十分艱難 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-mei-guo-98674891) |
| 2024-02-17 | 為何太空部隊對中國的空中監視感到越來越擔憂 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-he-tai-kong-98673897) |
| 2024-02-17 | 評論：川普真是有著最棒的敵人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ping-lun-chuan-98649797) |
| 2024-02-16 | 紐約法官裁定：川普必須支付3.549億美元的罰款，被判在紐約業務中被禁止三年 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-fa-guan-98627832) |
| 2024-02-16 | 《新聞周刊》評論：Fani Willis 是黑人的恥辱 | Newsweek |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-zhou-kan-98620595) |
| 2024-02-16 | 對美國國家安全的最大威脅 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-mei-guo-guo-98593021) |
| 2024-02-16 | 范妮的「私人關係」破壞了她整個機構 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fan-ni-de-si-ren-98587134) |
| 2024-02-15 | 為什麼你應該結婚 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-ni-98566582) |
| 2024-02-15 | 美國人突然不再相聚 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-ren-tu-98554783) |
| 2024-02-15 | 就業率中的隱性數字 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-ye-lu-zhong-98524674) |
| 2024-02-15 | 爆炸新聞：美國情報界要求盟國監視川普團隊 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bao-zha-xin-wen-98524081) |
| 2024-02-14 | 務必去看Fani Willis 的肥皂劇 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wu-bi-qu-kan-de-98478483) |
| 2024-02-14 | 川普是尼克松無法成為的人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-shi-ni-98460300) |
| 2024-02-13 | 鮑伯林斯基：喬·拜登是家族向外國政府銷售的“品牌” |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bao-bo-lin-si-ji-98430553) |
| 2024-02-13 | 著名記者Greenwald對“通俄門”事件的詳細解讀 |  |  |  | [link](https://www.realclearpolitics.com/video/2024/0) | n | [post](https://www.patreon.com/u80682909/posts/zhu-ming-ji-zhe-98419281) |
| 2024-02-13 | 路透社獨家消息：普京提出在烏克蘭停火遭到美國拒絕 | Reuters |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lu-tou-she-du-xi-98411918) |
| 2024-02-13 | 《華爾街日報》：中國的造船廠已為持久戰做好準備，而美國的則沒有 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-de-98400332) |
| 2024-02-13 | 建制派還是不理解川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jian-zhi-pai-shi-98399583) |
| 2024-02-13 | 拜登絕對不會退選 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-jue-dui-98394354) |
| 2024-02-12 | 《華盛頓郵報》爆炸性消息：川普周四將出席喬治亞的法庭聽證 | Washington Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-xi-98370738) |
| 2024-02-12 | 氣候鷹派新聞報道有秘密夥伴資助 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qi-hou-ying-pai-98366017) |
| 2024-02-12 | 喬治亞川普案件的檢察官可能會被取消資格 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-zhi-ya-pu-98354781) |
| 2024-02-12 | 民主黨可能需要的一套後備計劃 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-ke-98334518) |
| 2024-02-12 | 俄亥俄參議員：國會内部反對川普的陰謀 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/e-hai-e-can-yi-98327203) |
| 2024-02-11 | 2023年底美國銀行業利潤暴跌45% |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023nian-di-mei-98301921) |
| 2024-02-11 | 空置的辦公空間成為華爾街的新鬼魅 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/kong-zhi-de-ban-98296389) |
| 2024-02-11 | 喬·拜登現在唯一能夠贏得勝利的機會就是武器化的司法 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-bai-deng-yi-98273435) |
| 2024-02-10 | 1924年：另一種類型的選舉 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/1924nian-ling-yi-98243062) |
| 2024-02-10 | 就拜登的年齡問題，白宮內部的恐慌、憤怒和指責 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-bai-deng-de-98218554) |
| 2024-02-09 | 《外交事務》雜志：為了避免與中國的衝突，美國需要更清晰的戰略 | Foreign Affairs |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-98187355) |
| 2024-02-09 | 給大家拜年 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/gei-da-jia-bai-98160035) |
| 2024-02-09 | 特別檢察官赫爾：拜登是「年邁記憶糢糊」的人 |  |  |  | [link](https://www.realclearpolitics.com/articles/2024/02/08/special_counsel_hur_biden_elderly_man_with_poor_memory_150467.html) | y | [post](https://www.patreon.com/u80682909/posts/te-bie-jian-cha-98156227) |
| 2024-02-08 | 最高法院看來有意恢復唐納德·川普的選票資格 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-gao-fa-yuan-98130753) |
| 2024-02-08 | 《華爾街日報》報道：特別檢察官認爲拜登有意保留並分享機密材料 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-te-98130165) |
| 2024-02-08 | 塔克·卡爾森采訪俄羅斯總統普京 |  |  |  | [link](https://tuckercarlson.com/the-vladimir-putin-interview/) | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-98123316) |
| 2024-02-08 | 身份政治的墮落 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shen-fen-zheng-98095434) |
| 2024-02-08 | 民主黨黨派法律戰的危險日益上升 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-pai-98091940) |
| 2024-02-07 | 塔克·卡爾森談他對普京的采訪 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-98027516) |
| 2024-02-06 | 部分美國人因租金和物價持續上漲而負擔著信用卡債務 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-fen-mei-guo-98007306) |
| 2024-02-06 | 安東尼·布林肯是不是太和藹可親以至於不能勝任國務卿？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dong-ni-bu-lin-98006993) |
| 2024-02-06 | 他們會用對待川普的方式對待所有人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-men-hui-yong-97968428) |
| 2024-02-06 | 《華爾街日報》評論：精英敞開大門迎接移民引發混亂 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-da-97961980) |
| 2024-02-05 | 2024年選舉的關鍵州 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-xuan-ju-97916739) |
| 2024-02-05 | 高等教育機構凜冬將至 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gao-deng-jiao-yu-97915975) |
| 2024-02-05 | 《美國保守派》雜志報道：烏克蘭軍費貪污案 | American Conservative |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-bao-shou-97893635) |
| 2024-02-05 | MSNBC：拜登和民主黨目前在資金方面佔有重要優勢 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/msnbc-bai-deng-97890400) |
| 2024-02-04 | 川普政府代理國防部長：那些死在約旦的士兵是官僚機構的受害者 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zheng-97866000) |
| 2024-02-04 | 間諜活動與國家政策：改造中央情報局以應對競爭時代 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jian-die-huo-yu-97851048) |
| 2024-02-03 | 多角婚姻：統治階級的最新潮流 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/duo-jiao-hun-yin-97809167) |
| 2024-02-03 | 《金融時報》評論：川普因素仍然困擾著中國市場 | FT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-rong-shi-bao-97775336) |
| 2024-02-03 | 《華盛頓觀察報》：選戰大局觀 | Washington Examiner |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-da-97774675) |
| 2024-02-02 | 路透社報道：美國對伊拉克和敘利亞邊境地區進行空襲 | Reuters |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lu-tou-she-bao-97748885) |
| 2024-02-02 | 范妮·威利斯面臨重重問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fan-ni-wei-li-si-97748458) |
| 2024-02-02 | 2024-02-02 美國如何應對中共二十三條惡法？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024-02-02-mei-e-97720632) |
| 2024-02-02 | 美國的偉大與衰落 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-wei-97714794) |
| 2024-02-02 | BBC报道：香港《基本法》23条立法启动 五宗罪细化国安罪名 | BBC |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bbcbao-dao-xiang-97709074) |
| 2024-02-01 | 公立學校：回到糟糕的過去？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-li-xue-xiao-97668049) |
| 2024-02-01 | 拜登爲什麽不能向中間靠攏？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-wei-shi-97667060) |
| 2024-02-01 | 體制性虛假侵蝕了曾經偉大的機構 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ti-zhi-xing-xu-97638870) |
### 2024-01

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2024-01-31 | 禁止TikTok或乾脆讓北京控制我們的廣播網絡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-zhi-gan-cui-97597025) |
| 2024-01-31 | 政府的左翼官僚如何抵制改革：對尼克松和川普的戰爭 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zheng-fu-de-zuo-97562717) |
| 2024-01-31 | 唐納德·川普的支持率高於過去20年來的任何共和黨總統候選人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tang-na-de-chuan-97557255) |
| 2024-01-30 | 《外交事務》雜志軍事分析：俄羅斯如何制止了烏克蘭的攻勢？ | Foreign Affairs |  | 原文鏈接：https://www.foreignaffairs.com/ukraine/how-russia-stopped-ukraines-momentum | [link](https://www.foreignaffairs.com/ukraine/how-russia-stopped-ukraines-momentum) | y | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-97530034) |
| 2024-01-30 | 《紐約客》長篇實地調查報道：烏克蘭的民主陷入黑暗 | New Yorker |  | 原文鏈接：https://www.newyorker.com/magazine/2024/02/05/ukraines-democracy-in-darkness | [link](https://www.newyorker.com/magazine/2024/02/05/ukraines-democracy-in-darkness) | y | [post](https://www.patreon.com/u80682909/posts/niu-yue-ke-chang-97517015) |
| 2024-01-30 | NBC報道：司法部調查國會議員柯莉·布什競選活動的安全資金使用情況 | NBC |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/nbcbao-dao-si-fa-97514979) |
| 2024-01-30 | 精英階層對抗自由人民 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-ying-jie-zi-97497260) |
| 2024-01-30 | 聯合國巴勒斯坦難民救援與工程署（UNRWA）比你想像的更糟 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lian-he-guo-ba-97484521) |
| 2024-01-29 | 10% 加薩聯合國救援和工程署10%員工與恐怖組織有關聯 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/10-jia-sa-lian-97462212) |
| 2024-01-29 | 「我們的民主」如何變成非民主 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-de-min-ru-97424180) |
| 2024-01-29 | CNN報道：三名美國士兵在約旦遭襲擊喪生 | CNN |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cnnbao-dao-san-97414049) |
| 2024-01-28 | 多元化招聘已經失控 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/duo-yuan-hua-pin-97387154) |
| 2024-01-28 | 為什麼受過大學教育的共和黨人重新支持川普？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-shou-97359787) |
| 2024-01-28 | 邊境安全是2024競選的首要問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bian-jing-quan-97359124) |
| 2024-01-28 | 八國暫停資助聯合國巴勒斯坦難民機構 該機構對此表示震驚 |  |  |  | [link](https://www.rfi.fr/tw/%E4%B8%AD%E5%9C%8B/20240127-%E5%85%AB%E5%9C%8B%E6%9A%AB%E5%81%9C%E8%B3%87%E5%8A%A9%E8%81%AF%E5%90%88%E5%9C%8B%E5%B7%B4%E5%8B%92%E6%96%AF%E5%9D%A6%E9%9B%A3%E6%B0%91%E6%A9%9F%E6%A7%8B-%E8%A9%B2%E6%A9%9F%E6%A7%8B%E5%B0%8D%E6%AD%A4%E8%A1%A8%E7%A4%BA%E9%9C%87%E9%A9%9A) | y | [post](https://www.patreon.com/u80682909/posts/ba-guo-zan-ting-97349716) |
| 2024-01-28 | 美國暫停向聯合國巴勒斯坦難民機構提供資金，以色列稱有員工參與了10月7日襲擊事件 |  |  |  | [link](https://cn.wsj.com/articles/%E7%BE%8E%E5%9C%8B%E6%9A%AB%E5%81%9C%E5%90%91%E8%81%AF%E5%90%88%E5%9C%8B%E5%B7%B4%E5%8B%92%E6%96%AF%E5%9D%A6%E9%9B%A3%E6%B0%91%E6%A9%9F%E6%A7%8B%E6%8F%90%E4%BE%9B%E8%B3%87%E9%87%91-%E4%BB%A5%E8%89%B2%E5%88%97%E7%A8%B1%E6%9C%89%E5%93%A1%E5%B7%A5%E5%8F%83%E8%88%87%E4%BA%8610%E6%9C%887%E6%97%A5%E8%A5%B2%E6%93%8A%E4%BA%8B%E4%BB%B6-46263516) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-zan-ting-97349573) |
| 2024-01-27 | 美國式極權主義 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-shi-ji-97297839) |
| 2024-01-26 | 《外交事務》文章：下一次的全球戰爭 | Foreign Affairs |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-97269168) |
| 2024-01-26 | 拜登的邊境失職迫使艾波特州長出手，引發全國性危機 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-de-bian-97233665) |
| 2024-01-25 | 彭博社報道：川普競選活動的專業化 | Bloomberg |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/peng-bo-she-bao-97204342) |
| 2024-01-25 | 一月六日的「暴動」大謊言正在我們眼前瓦解 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-yue-liu-ri-de-97203401) |
| 2024-01-25 | 對國際法院的審判 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-guo-ji-fa-de-97171746) |
| 2024-01-25 | 尼基·黑利的策略？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ni-ji-hei-li-de-97170176) |
| 2024-01-24 | 《國會山》報道：范尼·威利斯的醜聞會如何影響對川普的審判 | The Hill |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-shan-bao-97131268) |
| 2024-01-24 | 必須正視范妮·威利斯的醜聞 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bi-xu-zheng-shi-97129959) |
| 2024-01-24 | 公立教育的警訊：教育質量的逆轉 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-li-jiao-yu-97113263) |
| 2024-01-23 | 新罕布什爾初選：川普在2024年第二次露面中擊敗妮基·黑利 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-han-bu-shi-97078866) |
| 2024-01-23 | 不僅僅是拜登：民主黨也在衰老 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-jin-jin-shi-97039504) |
| 2024-01-23 | 黑利和川普在新罕布什尔州爭奪共和黨未來 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hei-li-he-chuan-97037952) |
| 2024-01-22 | 《紐約時報》報道：曾經的經濟强國德國現處於停滯 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-96995740) |
| 2024-01-22 | 2024年 - 美國的危險之年 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-mei-guo-96970239) |
| 2024-01-21 | 德桑蒂斯州長的退選演説 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/de-sang-di-si-de-96941929) |
| 2024-01-21 | 佛羅里達州長德桑蒂斯宣佈退選，轉而支持川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fo-luo-li-da-de-96934313) |
| 2024-01-21 | 《經濟學人》報道：美國和伊朗走向戰爭邊緣 | Economist |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-96931727) |
| 2024-01-21 | 凱文·莫里斯：亨特·拜登財務贊助人的多重面貌 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/kai-wen-mo-li-si-96912627) |
| 2024-01-21 | 尼基·黑利彗星的隕落：共和黨捐助者階層如何浪費了另一次選舉 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ni-ji-hei-li-hui-96911953) |
| 2024-01-21 | 耶魯大學學生：耶魯與賓夕法尼亞大學的新聞教育 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ye-lu-da-xue-xue-96906802) |
| 2024-01-20 | 《華盛頓郵報》報道：喬治亞州檢察官的問題 | Washington Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-ya-96888923) |
| 2024-01-20 | 弘揚基督教文明 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hong-yang-ji-du-96888433) |
| 2024-01-20 | 《華爾街日報》報道：黑利的最後希望在於這些選民 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-li-96856788) |
| 2024-01-20 | 也許獲得博士學位太容易了？——抄襲是嚴重問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ye-xu-huo-de-bo-96854607) |
| 2024-01-20 | 臭名昭著的“Zuckbucks”團體再次試圖干涉選舉：這次利用聯邦稅收資金 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chou-ming-zhao-96854168) |
| 2024-01-19 | 有關學校中被禁書籍的真相 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/you-guan-xue-bei-96833312) |
| 2024-01-19 | 民調顯示，川普在New Hampshire的支持率有所上升 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-diao-xian-pu-96832366) |
| 2024-01-19 | 《新聞周刊》文章：俄羅斯如何贏得了對西方制裁的戰爭 | Newsweek |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-zhou-kan-96832127) |
| 2024-01-19 | 英國學者批評阿根廷總統米雷 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-xue-zhe-96815326) |
| 2024-01-19 | 阿根廷新總統米雷在達沃斯世界經濟論壇上的講話 |  |  | 原文鏈接：https://www.weforum.org/agenda/2024/01/special-address-by-javier-milei-president-of-argentina/ | [link](https://www.weforum.org/agenda/2024/01/special-address-by-javier-milei-president-of-argentina/) | y | [post](https://www.patreon.com/u80682909/posts/gen-ting-xin-mi-96795179) |
| 2024-01-18 | 《外交事務》文章：川普已經在重塑地緣政治 | Foreign Affairs |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-96776524) |
| 2024-01-18 | 《紐約時報》評論文章：台灣的和平解決方案正在逐漸消失 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-96776031) |
| 2024-01-18 | 為什麼達沃斯的精英聽起來很愚蠢 |  |  | 原文鏈接：https://www.politico.com/news/magazine/2024/01/17/why-the-davos-smart-set-sounds-dumb-00136249 | [link](https://www.politico.com/news/magazine/2024/01/17/why-the-davos-smart-set-sounds-dumb-00136249) | y | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-da-wo-96775581) |
| 2024-01-18 | 為什麼普通的共和黨選民討厭共和黨但喜愛川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-pu-de-96731444) |
| 2024-01-18 | 一個新的民權議程 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-ge-xin-de-min-96730873) |
| 2024-01-17 | 《華爾街日報》報道：中國在繪製COVID-19病毒序列之後兩星期才通知世界 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-du-96710636) |
| 2024-01-17 | 《華爾街日報》報道：川普獲得更多共和黨頭面人物的支持 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-pu-96695809) |
| 2024-01-17 | 2024-01-17 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2024-01-17-96670109) |
| 2024-01-17 | 拜登總統曾經會見亨特的藝術經紀人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-zong-te-96666976) |
| 2024-01-17 | 新書摘要：《大情報：CIA和FBI如何從冷戰英雄變成深層政府》 |  |  | 原文鏈接：https://amgreatness.com/2024/01/16/excerpt-how-the-great-cultural-revolution-transformed-the-cia-and-fbi/ | [link](https://amgreatness.com/2024/01/16/excerpt-how-the-great-cultural-revolution-transformed-the-cia-and-fbi/) | y | [post](https://www.patreon.com/u80682909/posts/xin-shu-zhai-yao-96664713) |
| 2024-01-16 | 《華爾街日報》評論：被羞辱的達沃斯人 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ru-96602281) |
| 2024-01-16 | 愛荷華黨團會議選舉：三個方向 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ai-he-hua-dang-96601667) |
| 2024-01-15 | 對川普的法律攻擊正在失去動力 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-chuan-pu-de-96563269) |
| 2024-01-15 | 為什麼精英階層害怕民主 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-jing-96527564) |
| 2024-01-15 | '心理戰' 民調和愛荷華州內部黨團選舉 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-li-zhan-min-96527013) |
| 2024-01-10 | 今年1月份應該閱讀的10本書 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-nian-1yue-du-95885329) |
| 2024-01-09 | 過去和現在對自由言論的威脅 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-qu-he-xian-95859817) |
| 2024-01-08 | 推薦長文：處理政客的謊言的藝術 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tui-jian-chang-95854145) |
| 2024-01-07 | 書評：戰爭改變的景觀 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shu-ping-zhan-de-95854549) |
| 2024-01-06 | 誰是真正的叛亂者？（3） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shui-shi-zhen-de-95857108) |
| 2024-01-06 | 誰是真的叛亂者？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shui-shi-zhen-de-95855890) |
| 2024-01-05 | 10月7日後遭遇新現實的自由派猶太人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/10yue-7ri-hou-yu-95920894) |
| 2024-01-05 | 川普在工會中得到的支持 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zai-hui-95920227) |
| 2024-01-04 | 川普總是愛制造戲劇性事件，卻創造出了最無聊的提名競爭 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zong-ai-95851693) |
| 2024-01-04 | 2024年的世界 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-de-shi-95851067) |
| 2024-01-03 | 傳統基金會：美國需要更多彈藥以嚇阻中國 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-tong-ji-xu-95833101) |
| 2024-01-03 | 2024年展望：歐洲右派將取得突破 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-zhan-ou-95832819) |
| 2024-01-03 | 哈佛會一切照舊 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-hui-yi-qie-95786065) |
| 2024-01-02 | 哈佛校長給校董會成員的辭職信（不同於公衆版本） |  |  |  | [link](https://www.cnn.com/2024/01/02/business/harvard-presid) | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-xiao-chang-95753440) |
| 2024-01-02 | 哈佛大學校長辭職 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-da-xue-ci-95749007) |
| 2024-01-02 | 《外交政策》雜志：對中國的五個預測 | Foreign Policy |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-zheng-95725079) |
| 2024-01-02 | 不管你喜不喜歡，2024年是川普年 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-guan-ni-xi-bu-95723929) |
| 2024-01-02 | 2023年的政治贏家和輸家 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023nian-de-zhi-95722543) |
| 2024-01-01 | 比爾·克林頓：第三十六號無名氏 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bi-er-ke-lin-dun-95668901) |
| 2024-01-01 | 2023年對西方來說是一個令人不舒服的年份 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023nian-dui-xi-95668368) |
### 2023-12

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-12-31 | 弗吉尼亞最著名的聖誕裝飾以及新年晚會場地，Homestead of Hotspring |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fu-ji-ni-ya-zui-95623490) |
| 2023-12-31 | 祝大家新年快樂！ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhu-da-jia-xin-95520329) |
| 2023-12-31 | 以拯救之名而毀滅民主：緬因州展示了極端主義者的危險 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-zheng-jiu-zhi-95600937) |
| 2023-12-31 | 特別檢察官史密斯截取川普手機數據是否觸紅綫 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/te-bie-jian-cha-95600228) |
| 2023-12-30 | 影響24年大選的24個數字 |  |  | 原文鏈接：https://www.politico.com/news/2023/12/30/2024-election-numbers-00133327 | [link](https://www.politico.com/news/2023/12/30/2024-election-numbers-00133327) | y | [post](https://www.patreon.com/u80682909/posts/ying-xiang-da-de-95575350) |
| 2023-12-30 | 2023 – 媒體的道德崩潰之年 |  |  | 原文鏈接：https://amac.us/newsline/society/2023-medias-year-of-moral-collapse/ | [link](https://nypost.com/2023/08/09/joe-biden-absolutely-benefited-from-hunters-foreign-business/) | y | [post](https://www.patreon.com/u80682909/posts/2023-mei-ti-de-95542895) |
| 2023-12-30 | 疫情中科學家和公共衛生官員的偏狹 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-qing-zhong-ke-95519006) |
| 2023-12-29 | 阿根廷退出加入金磚國家集團的計劃 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gen-ting-tui-chu-95518673) |
| 2023-12-29 | 拜登政府悄悄調整烏克蘭戰略 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-zheng-95512624) |
| 2023-12-29 | 《紐約時報》控告微軟和OpenAI，指控侵犯版權 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-95487342) |
| 2023-12-29 | 這一年，美國成為香蕉共和國 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhe-yi-nian-mei-95480746) |
| 2023-12-28 | 美國即將引爆的事件 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-ji-jiang-95459022) |
| 2023-12-28 | 突發消息：緬因州成為第二個禁止川普參加2024年初選的州 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tu-fa-xiao-xi-di-95457832) |
| 2023-12-28 | 從脫變性者那裏看到心理治療的害處 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cong-tuo-bian-na-95435186) |
| 2023-12-28 | 《華爾街日報》評論：2023預測的對與錯；2004年的預測 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ce-95432212) |
| 2023-12-28 | 第十期：三場DQ戰爭 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/di-shi-qi-san-95405914) |
| 2023-12-27 | 中國依賴出口的增長模式威脅其貿易關係 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-yi-lai-95405812) |
| 2023-12-27 | 阿根廷新總統解僱了於2023年雇用的5000多名政府雇員 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gen-ting-xin-jie-95405171) |
| 2023-12-26 | 《華爾街日報》長篇獨家報道：普京的得力助手如何除掉普里戈津 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-du-95296703) |
| 2023-12-25 | 聖誕節諷刺短文：索羅斯支持的地方檢察官起訴伊利諾伊州男孩恐嚇竊賊 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/sheng-dan-jie-ci-95296257) |
| 2023-12-25 | 《紐約時報》：農民工曾推動中國經濟崛起，現在他們已失去退路 | NYT |  | 全文請點擊鏈接：https://cn.nytimes.com/china/20231101/china-rural-jobs-migrant-workers/zh-hant/ | [link](http://www.news.cn/politics/leaders/2022-03/31/c_1128520467.htm) | y | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-95264116) |
| 2023-12-24 | 證據表明，民主黨人將在國外推行的“顔色革命”手段用來倒川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zheng-ju-biao-de-95247710) |
| 2023-12-24 | 聖誕節談美國人的信仰問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/sheng-dan-jie-de-95220881) |
| 2023-12-23 | 遠程工作激增後，聯邦政府辦公室目前大部分閒置 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-cheng-gong-95187564) |
| 2023-12-23 | 美國鋼鐵公司（US Steel）的興衰 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-gang-tie-95168686) |
| 2023-12-23 | 給朋友和聽衆的聖誕卡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gei-peng-you-he-95167597) |
| 2023-12-22 | 美國最高法院暫不審理川普在2020年選舉案中的豁免權案件 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zui-gao-95144578) |
| 2023-12-22 | 北溪管道與德國經濟的萎縮 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bei-xi-guan-dao-95143990) |
| 2023-12-22 | 川普爲什麽應該熱愛科羅拉多的判決 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-wei-shi-95111929) |
| 2023-12-21 | 哈佛的捐款持續下降 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-de-juan-xu-95090400) |
| 2023-12-21 | 列寧歸來... |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lie-zhu-gui-lai-95055362) |
| 2023-12-21 | 有證據表明，手機確實讓學生變笨了 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/you-zheng-ju-ji-95053203) |
| 2023-12-20 | 法國通過有爭議的移民法案 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fa-guo-tong-guo-95036513) |
| 2023-12-20 | NBC報道：習近平告訴拜登，北京將統一台灣 | NBC |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/nbcbao-dao-xi-su-95036225) |
| 2023-12-20 | 美國對中國是否有終極目標？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-dui-guo-95019725) |
| 2023-12-20 | ABC報道：拉馬斯瓦米承諾如果川普被取消資格，他自己將退出科羅拉多共和黨初選 | ABC |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/abcbao-dao-la-ma-95009439) |
| 2023-12-19 | 黎智英審判中的證人在大陸或受刑訊逼供 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-zhi-ying-shen-94969938) |
| 2023-12-19 | 美聯社報道：科羅拉多法院裁決，川普沒有資格參選總統 | AP |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-lian-she-bao-94969567) |
| 2023-12-19 | 當《紐約時報》迷失方向時…（二） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dang-niu-yue-shi-94941473) |
| 2023-12-19 | 第九期：共和黨初選走勢；朱利安尼被罰款一億四千五百萬；美國援助烏克蘭的錢哪裏去了？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/di-jiu-qi-gong-94940559) |
| 2023-12-19 | 深入報道：私人金錢是如何干預美國選舉的 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shen-ru-bao-dao-94936661) |
| 2023-12-18 | 《外交政策》雜志文章：烏克蘭的人權問題 | Foreign Policy |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-zheng-94903284) |
| 2023-12-18 | 我們已經超越了虛偽 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-yi-jing-94880125) |
| 2023-12-18 | 美國國務院聲明：香港國家安全法下對黎智英的審判 |  |  | 原文鏈接：https://www.state.gov/trial-of-jimmy-lai-under-the-hong-kong-national-security-law/ | [link](https://www.state.gov/trial-of-jimmy-lai-under-the-hong-kong-national-security-law/) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-wu-94871859) |
| 2023-12-17 | 讀者意見積壓，來不及回復 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/du-zhe-yi-jian-94847021) |
| 2023-12-17 | 全球矚目：香港標誌性的黎智英審判即將開始 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/quan-qiu-zhu-mu-94844758) |
| 2023-12-17 | 當紐約時報迷失方向時…（一） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dang-niu-yue-shi-94842865) |
| 2023-12-17 | 川普應該去競選哈佛大學校長 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-ying-qu-94819742) |
| 2023-12-17 | 埃里克·斯沃爾韋爾和蔑視國會的政治手腕 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ai-li-ke-si-wo-94818135) |
| 2023-12-16 | 《華爾街日報》評論：通往彈劾拜登的道路 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-he-94770126) |
| 2023-12-16 | 美國國會中國特別委員會報告——重新調整對中共的政策的建議 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-hui-94769492) |
| 2023-12-15 | 國會對拜登的彈劾調查聚焦中國交易 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-dui-bai-94747235) |
| 2023-12-15 | 三天內發生的2024年的政治戰爭預演 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/san-tian-nei-fa-94729243) |
| 2023-12-15 | 里根：抉擇時刻 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-gen-jue-ze-ke-94721124) |
| 2023-12-14 | 最高法院受理一起涉及一月六日的案件 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-gao-fa-yuan-94692246) |
| 2023-12-14 | 亨特·拜登對國會的藐視行為具有更廣泛的後果 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-94690506) |
| 2023-12-14 | 《Politico》評論：在共和黨中，最具影響力的反川普論點已經消失 | Politico |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/politico-ping-he-94655339) |
| 2023-12-14 | 《外交事務》長文：非洲的民主危機 | Foreign Affairs |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-94654656) |
| 2023-12-14 | 第八期：國會通過正式啓動對拜登的彈劾調查；川普在華盛頓的案件被聯邦法官暫停 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/di-ba-qi-guo-hui-94653782) |
| 2023-12-13 | 突發：國會221票贊成通過對拜登正式啓動彈劾調查 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tu-fa-guo-hui-qi-94623696) |
| 2023-12-13 | 突發新聞：法官因總統豁免權上訴而暫停川普聯邦選舉案的審理 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tu-fa-xin-wen-fa-94623518) |
| 2023-12-13 | 為什麼有這麼多美國人提早去世？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-you-94593094) |
| 2023-12-12 | 調查報告：莎拉·拜登是誰？喬的弟妹成為外國金錢交易的核心人物 |  |  |  | [link](https://www.realclearinvestigations.com/articles/2023/12/11/who_is_sara_biden_joes_in-law_emerges_as_central_figure_in_foreign_cash_deals_996942.html) | y | [post](https://www.patreon.com/u80682909/posts/diao-cha-bao-gao-94574084) |
| 2023-12-12 | 行為正確，但原因錯誤 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xing-wei-zheng-94572603) |
| 2023-12-12 | 《華盛頓自由燈塔》報道：哈佛大學校長論文剽竊事件 | Free Beacon |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-zi-94539027) |
| 2023-12-12 | 民主黨人：現在是拜登退出選舉的時機 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-ren-94537934) |
| 2023-12-11 | 推薦文章：知識份子的叛變 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tui-jian-wen-zhi-94514323) |
| 2023-12-10 | 《華盛頓時報》評論——共和黨人不應該再支持尼基·黑利 | Washington Times |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-he-94421295) |
| 2023-12-10 | 隨著亨特·拜登被起訴，民主黨面臨一個令人發狂的真相時刻 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/sui-zhu-heng-te-94420845) |
| 2023-12-09 | 三隻瞎老鼠 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/san-zhi-xia-lao-94396036) |
| 2023-12-09 | 賓夕法尼亞大學校長Liz Magill在國會作證數天後辭職 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bin-xi-fa-ni-ya-94395422) |
| 2023-12-09 | 白人和亞裔拿不到教職？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-ren-he-ya-yi-94366255) |
| 2023-12-09 | 高等教育與美國社會的女性化 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gao-deng-jiao-yu-94364379) |
| 2023-12-08 | 中國經濟的前景是破產——創造了那個超級大國的模式正在失敗 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-jing-94307760) |
| 2023-12-08 | Z世代是否正在背離西方文明？ |  |  | 原文鏈接：https://www.spiked-online.com/2023/12/05/is-gen-z-turning-against-western-civilisation/ | [link](https://www.spiked-online.com/2023/12/05/is-gen-z-turning-against-western-civilisation/) | y | [post](https://www.patreon.com/u80682909/posts/zshi-dai-shi-fou-94305668) |
| 2023-12-08 | 大學是如何失落的？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-xue-shi-ru-he-94304393) |
| 2023-12-07 | 《新聞周刊》評論：美國軍隊變得越來越政治化，是時候在最高層進行一些改變了 | Newsweek |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-zhou-kan-94254294) |
| 2023-12-06 | 左派如何通過移民改造美國？國會質詢名校反猶活動 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zuo-pai-ru-he-yi-94230739) |
| 2023-12-06 | 美國國務院主導的新聞審查 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-wu-94187545) |
| 2023-12-05 | 將兩億五千萬美元的家產用於共產革命的美國富豪 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jiang-liang-yi-94160557) |
| 2023-12-05 | 2024年會再度發生騷亂嗎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-hui-zai-94125928) |
| 2023-12-05 | 《華爾街日報》報道：眾議院將就是否展開對總統的彈劾調查進行投票 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-yi-94125276) |
| 2023-12-04 | 衆議院監察委員會發現更多與拜登有關的付款證據 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-yi-yuan-fa-94095326) |
| 2023-12-04 | 民調顯示，憤怒的獨立選民支持川普超過拜登 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-diao-xian-nu-94094619) |
| 2023-12-03 | 別再做夢了——川普的專制看上去越來越難以避免 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/bie-zai-zuo-meng-94013222) |
| 2023-12-03 | 以民主的名義，民主黨人要剝奪候選人的被選舉權 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-min-zhu-de-yi-94007045) |
| 2023-12-03 | 課程對公衆開放：共產主義運動，1848-1948 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ke-cheng-dui-kai-94005500) |
| 2023-12-02 | 川普總統在愛荷華州競選大會上的講話 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zong-ai-93972622) |
| 2023-12-02 | 企業的「醒覺主義」正在式微 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qi-ye-de-xing-yi-93948859) |
| 2023-12-01 | 美中競爭、全球戰略以及中東地區的地位 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-zhong-jing-93929027) |
| 2023-12-01 | 美國國會投票開除來自紐約的議員桑托斯 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-hui-93902228) |
### 2023-11

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-11-30 | 《外交事務》雜志長文：台灣以及阻嚇政策的真正來源 | Foreign Affairs |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-93859625) |
| 2023-11-30 | 《聯邦黨人》報道：國會監察委員會公開拜登案件調查資料 | Federalist |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lian-bang-dang-93858355) |
| 2023-11-30 | 歐洲的舊世界之死——極右勢力的崛起 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ou-zhou-de-jiu-93815475) |
| 2023-11-30 | 《華爾街日報》社論：亨利·基辛格的世纪 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-li-93811338) |
| 2023-11-29 | 周三晚時事分析：拜登案和川普案新進展 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhou-san-wan-shi-93790215) |
| 2023-11-29 | 亨特·拜登的藝術品買家曾呼籲釋放她的外甥孫女 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-93781680) |
| 2023-11-28 | Erasing Tibet |  | 之一嘉洛，在西藏當了二十年的教育社會學家，於2015年至2020年間參觀了大約50所寄宿制幼兒園，並實時目睹了這一正在發生的悲劇。越來越多的藏族兒童在與父母建立有意義的關係方面感到困難。放學期間，兒童經常避免與父母和其他家庭成員互動。他們之間只說普通話。寄宿學校不僅在學生和藏族文化之間設立了障礙，而且在學生和他們自己的家庭之間也設立了障礙。 | 原文鏈接：https://www.foreignaffairs.com/tibet/erasing-tibet | [link](https://www.foreignaffairs.com/tibet/erasing-tibet) | y | [post](https://www.patreon.com/u80682909/posts/erasing-tibet-93719717) |
| 2023-11-28 | 出版業未來的爭奪戰 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chu-ban-ye-wei-93718584) |
| 2023-11-28 | 2024大選：最有可能翻轉的五個參議院席位 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024da-xuan-zui-93716624) |
| 2023-11-28 | 拜登團隊的大型假訊息宣傳活動 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-tuan-de-93679124) |
| 2023-11-27 | 彭博社重頭文章：在第二輪冷戰中，美國冒著扮演蘇聯角色的風險 | Bloomberg |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/peng-bo-she-tou-93652423) |
| 2023-11-27 | 《華爾街日報》：聽一聽共和黨内支持與反對川普的對話 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-yi-93650613) |
| 2023-11-27 | 媒體的“川普末日”鬼故事 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ti-de-chuan-93618904) |
| 2023-11-27 | 《紐約郵報》：弗洛伊德（Floyd）案件中被判刑的警察在監獄中幾乎喪命 | NY Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-93613703) |
| 2023-11-26 | 買房子？永遠沒有恰當的時機 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mai-fang-zi-yong-93590448) |
| 2023-11-26 | 第二個川普任期將會有何不同，以及為什麼？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/di-er-ge-chuan-93589972) |
| 2023-11-26 | “看不見的手”在制裁迪士尼 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/kan-bu-jian-de-93558611) |
| 2023-11-26 | 卡馬拉·哈里斯對加文·紐森：即將爆發的民主黨內戰 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qia-ma-la-ha-li-93554229) |
| 2023-11-26 | 《華爾街日報》：美國借款人接近信用額度的上限 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-e-93536297) |
| 2023-11-25 | 歐洲能再次成爲西方嗎？ |  |  | 原文鏈接：https://www.realclearpolitics.com/articles/2023/11/23/can_europe_become_western_again_150110.html | [link](https://www.realclearpolitics.com/articles/2023/11/23/can_europe_become_western_again_150110.html) | y | [post](https://www.patreon.com/u80682909/posts/ou-zhou-neng-zai-93535977) |
| 2023-11-25 | 《每日野獸》報道：秘密巨額捐助者：MAGA運動的“神經中心” | Daily Beast |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-ye-shou-e-93530878) |
| 2023-11-25 | 對歷史的錯誤認識導致對烏克蘭局勢的錯誤政策 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-li-shi-de-wu-93509212) |
| 2023-11-25 | 全球的左翼潮流是否正在後退？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/quan-qiu-de-zuo-93508334) |
| 2023-11-25 | Politico報道：拜登大選民調持續惡化，而川普的全國民調高於過去 | Politico |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/politicobao-dao-93507133) |
| 2023-11-24 | 黑色星期五大銷售，零售商預計今年購物者減少支出 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hei-se-xing-qi-93489519) |
| 2023-11-24 | 英國《衛報》評論：荷蘭低估了極右派 - 格爾特·威爾德斯的勝利是結果 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-wei-bao-93456134) |
| 2023-11-24 | 《華爾街日報》：民調顯示，選民認為美國夢正在消失 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-93455516) |
| 2023-11-24 | 引導左派的情感 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yin-dao-zuo-pai-93451315) |
| 2023-11-23 | 感恩節晚餐的飯桌上不要吵架 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gan-en-jie-wan-93398745) |
| 2023-11-22 | 每周時事節目：“阿根廷川普”當選震驚世界（國語） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-zhou-shi-shi-93379766) |
| 2023-11-22 | 2023-11-22 美國的亞洲政策，香港處在什麽地位？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-22-mei-93341403) |
| 2023-11-22 | 川普迄今以來做的正確選擇 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-qi-jin-93336061) |
| 2023-11-22 | 傑克·米勒的教育基金會 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jie-ke-mi-le-de-93335078) |
| 2023-11-21 | 《外交事務》長文：美國亞洲政策的範式轉變 | Foreign Affairs |  | 原文鏈接：https://www.foreignaffairs.com/asia/paradigm-shift-americas-asia-policy | [link](https://www.foreignaffairs.com/asia/paradigm-shift-americas-asia-policy) | y | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-93316758) |
| 2023-11-21 | 以色列內閣批准與哈馬斯的停火協議，其中包括釋放約50名人質 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-se-lie-nei-ge-93315216) |
| 2023-11-21 | 《外交事務》長文：以色列的未來戰略 | Foreign Affairs |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-93285711) |
| 2023-11-21 | 馬斯克狀告自由派機構 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ma-si-ke-zhuang-93283090) |
| 2023-11-20 | 《華爾街日報》評論：西方的靈魂之戰 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-xi-93252500) |
| 2023-11-20 | 《新聞周刊》評論：拜登無法連任 | Newsweek |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-zhou-kan-93219907) |
| 2023-11-20 | 《觀察家》：哈維爾·米雷在阿根廷的勝利對美國意味著什麼？ | 觀察家 |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guan-cha-jia-ha-93212269) |
| 2023-11-19 | 阿根廷總統大選，胡安·米萊承諾「急劇」變革 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gen-ting-zong-da-93193690) |
| 2023-11-19 | 1月6日影片爆炸性內容 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/1yue-6ri-ying-93159983) |
| 2023-11-19 | Z世代父母的教育失敗 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zshi-dai-fu-mu-93156339) |
| 2023-11-18 | 《國會山報》：共和黨開始在線發布1月6日影片 | The Hill |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-shan-bao-93140365) |
| 2023-11-18 | 《新聞周刊》評論：烏克蘭看起來已不再是一個民主國家 | Newsweek |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-zhou-kan-93111178) |
| 2023-11-18 | 重定義烏克蘭的成功 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-ding-yi-wu-93110556) |
| 2023-11-18 | 我們真的應該停止為雞尾酒裝飾配料嗎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-zhen-de-93106864) |
| 2023-11-17 | 《華盛頓自由燈塔》報道：加州的中國非法生物實驗室 | Free Beacon |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-zi-93088104) |
| 2023-11-17 | 環保回收概念對人類的威脅 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/huan-bao-hui-gai-93087593) |
| 2023-11-17 | 《紐約時報》：拜登與中國習近平的權力平衡出現微妙變化 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-93051723) |
| 2023-11-16 | 《華爾街日報》：儘管所有通脹都感覺糟糕，但住房通脹最糟 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-du-93033103) |
| 2023-11-16 | 我們爲何如此嚴重地誤判了俄羅斯？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-wei-he-ru-93032448) |
| 2023-11-16 | 中國的富人正在利用完全陌生的人將現金偷偷帶出國 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-de-fu-92997123) |
| 2023-11-16 | BBC報道：拜登-習近平會晤中的五個看點 | BBC |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bbcbao-dao-bai-92996414) |
| 2023-11-16 | CNN：拜登與習近平峰會的收穫，達到原本的低期望 | CNN |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cnn-bai-deng-yu-92993612) |
| 2023-11-16 | 哈佛大學是如何與哈馬斯勾扯上的 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-da-xue-shi-92991369) |
| 2023-11-15 | 拜習會，各自手中的牌；司法界的黑人女性 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-xi-hui-ge-zi-92975910) |
| 2023-11-15 | 拜習會之前拜登與習近平的講話（根據白宮發佈稿翻譯） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-xi-hui-zhi-92968469) |
| 2023-11-15 | Politico：拜登尋求在全球危機中緩和與習近平的關係 | Politico |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/politico-bai-xun-92966948) |
| 2023-11-14 | 執法與犯罪：實話實説 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhi-fa-yu-fan-92912364) |
| 2023-11-14 | 陸克文（Kevin Rudd）談拜習會 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lu-ke-wen-kevin-92903317) |
| 2023-11-14 | 《紐約郵報》報道：聯邦政府疫苗令將遭到挑戰 | NY Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-92876268) |
| 2023-11-14 | 我們在滑向一個更糟的社會... |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-zai-hua-92873812) |
| 2023-11-13 | 哈馬斯的最後一戰 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-ma-si-de-zui-92844140) |
| 2023-11-13 | 誰會為美國打仗？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shui-hui-wei-mei-92840540) |
| 2023-11-13 | 《華爾街日報》報道：拜登正在失去黑人選民及其原因 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-qu-92839670) |
| 2023-11-13 | 《華爾街日報》評論：安撫習近平無法改變中國的行為 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-fu-92810089) |
| 2023-11-13 | 《華爾街日報》報道：哈馬斯使用加密貨幣從伊朗獲得資金 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ha-92802106) |
| 2023-11-12 | CNN：超過1600名哈佛大學猶太校友威脅因校内反猶問題而撤回捐款 | CNN |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cnn-chao-guo-ha-92771115) |
| 2023-11-12 | 亨特案件的檢察官大衛·韋斯（David Weiss）不是否認的否認 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-jian-de-92770551) |
| 2023-11-12 | 《亞洲時報》：習近平在與拜登會面時持有四張王牌 | Asia Times |  | 原文鏈接：https://asiatimes.com/2023/11/xi-holds-four-aces-as-he-meets-biden/ | [link](https://asiatimes.com/2023/11/xi-holds-four-aces-as-he-meets-biden/) | y | [post](https://www.patreon.com/u80682909/posts/ya-zhou-shi-bao-92745475) |
| 2023-11-11 | 美國眾議院對亨特·拜登發出具有轉折性的傳票 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zhong-yi-92730463) |
| 2023-11-11 | 辯論介紹：民主黨溫和派在一些重要問題上的觀點 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bian-lun-jie-min-92729928) |
| 2023-11-11 | 《華爾街日報》：馬斯克想象中的未來 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ma-92698778) |
| 2023-11-11 | CNN：拜登有麻煩了 | CNN |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cnn-bai-deng-you-92696830) |
| 2023-11-11 | 沒有底綫的媒體 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-you-di-xian-92695740) |
| 2023-11-10 | 結束所謂“多樣性、公平、包容”（Diversity, Equity, Inclusion）的運動 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jie-shu-suo-wei-92675375) |
| 2023-11-10 | 西方主流媒體雇用參與哈馬斯恐怖襲擊的記者 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-fang-zhu-liu-92673861) |
| 2023-11-10 | 《紐約時報》中文版文章：中國經濟為押注房地產付出代價 | NYT |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-92639656) |
| 2023-11-10 | 美國國會中國委員會向拜登提交政治犯名單 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-hui-92638581) |
| 2023-11-09 | 邁阿密共和黨辯論五大看點 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mai-mi-gong-he-92615765) |
| 2023-11-09 | 學校在學生人數減少的同時教師薪資飆升 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xue-xiao-zai-xue-92613824) |
| 2023-11-08 | 民主黨内的倒拜登運動與川普在紐約的庭審 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-nei-92560497) |
| 2023-11-08 | 巴拉克·奧巴馬：不可承受之輕浮 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ba-la-ke-ao-ba-92546828) |
| 2023-11-07 | Politico雜志長篇報道：新揭露的證據與喬·拜登對亨特的説法有矛盾 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/politicoza-zhi-92477688) |
| 2023-11-07 | 美國大學如何孕育了取消文化 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-da-xue-92459415) |
| 2023-11-07 | 令人難以置信的共和黨總統參選人的減少 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ling-ren-nan-yi-92456231) |
| 2023-11-06 | 蓋洛普民意測驗：美國人對烏克蘭戰爭在六點問題上的看法 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gai-luo-pu-min-92428419) |
| 2023-11-06 | 《華盛頓時報》分析文章：川普領先拜登的三個原因 | Washington Times |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-xi-92427943) |
| 2023-11-06 | 《紐約時報》評論：喬·拜登已經陷入困境 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-92394589) |
| 2023-11-06 | 奧巴馬前競選經理、白宮顧問David Axelrod 認爲拜登應該考慮退選 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ao-ba-ma-qian-li-92388813) |
| 2023-11-05 | 西方是否準備好迎接第三次世界大戰？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-fang-shi-fou-92368531) |
| 2023-11-05 | 麥克·約翰遜已經取代川普被媒體看作頭號敵人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mai-ke-yue-han-92361686) |
| 2023-11-05 | 《紐約時報》：拜登落後的原因，以及他如何能夠扭轉局面 | NYT |  | 原文鏈接：https://1ft.io/proxy?q=https%3A%2F%2Fwww.nytimes.com%2F2023%2F11%2F05%2Fupshot%2Fpolls-biden-trump-2024.html | [link](https://1ft.io/proxy?q=https%3A%2F%2Fwww.nytimes.com%2F2023%2F11%2F05%2Fupshot%2Fpolls-biden-trump-2024.html) | y | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-92334861) |
| 2023-11-05 | 2023-11-05 美國國會提議制裁49名與國安法有關的香港官員 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-05-mei-92332824) |
| 2023-11-05 | 新興的共和黨工人階級多數派 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-xing-de-gong-92326568) |
| 2023-11-05 | 拜登應該對哈馬斯的態度：不釋放人質，就不停火 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-ying-ha-92325233) |
| 2023-11-04 | 加沙、烏克蘭和我們尋求宣洩的渴望 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jia-sha-wu-ke-he-92303985) |
| 2023-11-04 | 《華爾街日報》：格倫·楊金能否在弗吉尼亞再次創造奇跡？ | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ge-92279236) |
| 2023-11-04 | 對中國的批評者譴責拜登邀請香港參加APEC |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-zhong-guo-de-92276739) |
| 2023-11-03 | 杯葛方程式：保守派如何去抑制左翼企業文化 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bei-ge-fang-shi-92253463) |
| 2023-11-03 | 《彭博通訊社》：蘋果在中國的困境成為焦點，前途堪憂 | Bloomberg |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/peng-bo-tong-xun-92219377) |
| 2023-11-03 | 沒有嬰兒的世界 |  |  | 原文鏈接：https://www.thefp.com/p/a-world-without-babies | [link](https://www.thefp.com/p/a-world-without-babies) | y | [post](https://www.patreon.com/u80682909/posts/mei-you-ying-er-92217589) |
| 2023-11-03 | 加沙戰爭中的超現實與病態 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jia-sha-zhan-de-92215942) |
| 2023-11-02 | 對比三十年代的牛津與今日的哈佛 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-bi-san-shi-92194015) |
| 2023-11-02 | 班克曼-弗里德（Sam Bankman-Fried）因七項刑事欺詐罪名被判有罪 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ban-ke-man-fu-li-92193502) |
| 2023-11-02 | 澤倫斯基：想象的時間也許在他一邊，但現實時間卻不在 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ze-lun-si-ji-de-92153616) |
| 2023-11-02 | 拜登家族的私人銀行 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-jia-zu-92151789) |
| 2023-11-01 | 左翼爲何支持哈馬斯？大選最新選情 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zuo-yi-wei-he-ha-92131295) |
| 2023-11-01 | 《華爾街日報》：弗吉尼亞2023年的議會選舉是明年大選的先聲 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-fu-92131210) |
| 2023-11-01 | 《紐約郵報》誰是康奈爾大學威脅猶太學生的帕特里克·戴？ | NY Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-92090994) |
| 2023-11-01 | 習近平掩蓋中國的脆弱，希望我們會上當 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-jin-ping-yan-92084578) |
| 2023-11-01 | 美國的取捨：以色列、烏克蘭，以及無法回避的中國問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-qu-yi-92083824) |
### 2023-10

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-10-31 | 《華爾街日報》：左派在以色列問題上嚴重分裂 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-yi-92057294) |
| 2023-10-31 | 猶太人開始認識到左派的大背叛 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/you-tai-ren-kai-92008910) |
| 2023-10-31 | 喬·拜登可能取代希拉里成為電子郵件醜聞之王 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-bai-deng-ke-92008047) |
| 2023-10-31 | 《華盛頓時報》報道：民調顯示川普對手的缺陷 | Washington Times |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-pu-92006636) |
| 2023-10-30 | 伊隆·馬斯克是誰？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-long-ma-si-ke-91981467) |
| 2023-10-30 | 中東問題：是治療性的解決，還是悲劇性的話語？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-dong-wen-91935110) |
| 2023-10-30 | 單方面的戰爭規則 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dan-fang-mian-de-91933659) |
| 2023-10-29 | 中國外交部長稱在舊金山的習-拜登會議不會“順利進行” |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-wai-bu-91909918) |
| 2023-10-29 | 不惜一切代價打到抓住川普或不許他説話違反了美國的原則 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-xi-yi-qie-dai-91909573) |
| 2023-10-29 | 進步主義是如何傷害以色列的 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-bu-zhu-yi-ru-91874821) |
| 2023-10-29 | CNN：我們對眾議院議長麥克·約翰遜（Mike Johnson）及其對政府資金要求的了解 | CNN |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cnn-wo-men-dui-91873269) |
| 2023-10-28 | 耶路撒冷郵報：以色列國防軍如何在加沙對哈馬斯採取游擊戰術 | Jerusalem Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ye-lu-sa-leng-yi-91855884) |
| 2023-10-28 | CBS報道：美國前副總統邁克·彭斯退出2024年總統競選 | CBS |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cbsbao-dao-mei-91855379) |
| 2023-10-28 | 「非殖民化」的危險 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fei-zhi-min-hua-91824339) |
| 2023-10-28 | 前現代的多樣性與文明的統一 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qian-xian-dai-de-91822183) |
| 2023-10-27 | “外交神童“沙利文的失败 |  |  | 原文鏈接：https://www.tabletmag.com/sections/news/articles/george-kennan-who-wasnt-jake-sullivan | [link](https://www.tabletmag.com/sections/news/articles/george-kennan-who-wasnt-jake-sullivan) | y | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shen-li-91786394) |
| 2023-10-27 | BBC評論：李克強之死對習近平而言為何是危險 | BBC |  |  | [link](https://www.bbc.com/news/world-asia-china-67236049?xtor=AL-72-%5Bpartner%5D-%5Bbbc.news.twitter%5D-%5Bheadline%5D-%5Bnews%5D-%5Bbizdev%5D-%5Bisapi%5D&at_ptr_name=twitter&at_link_id=15C86422-74AF-11EE-8407-6F3E681DE14E&at_campaign_type=owned&at_format=link&at_link_type=web_link&at_link_origin=BBCNews&at_medium=social&at_campaign=Social_Flow&at_bbc_team=editorial) | y | [post](https://www.patreon.com/u80682909/posts/bbcping-lun-li-91764058) |
| 2023-10-27 | 國際媒體報道李克强逝世的標題與鏈接 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-ji-mei-ti-li-91762406) |
| 2023-10-26 | NBC深入報道：哈馬斯的資金從何而來？ |  |  |  | [link](https://www.nbcnews.com/news/world/gaza-plagued-poverty-hamas-no-shortage-cash-come-rcna121099?cid=sm_npd_nn_tw_ma&taid=653a62db01f0ab000173a1c6) | y | [post](https://www.patreon.com/u80682909/posts/nbcshen-ru-bao-91735004) |
| 2023-10-26 | 《新聞周刊》評論：阿拉伯反猶太主義的悲劇 | Newsweek |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-zhou-kan-91734010) |
| 2023-10-26 | 美國大學和城市正變成貧民窟 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-da-xue-91700511) |
| 2023-10-26 | 緬因州槍擊案，22人死亡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mian-yin-zhou-ji-91699229) |
| 2023-10-25 | 點評國會新議長 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dian-ping-guo-yi-91681679) |
| 2023-10-25 | 約翰遜當選為第118屆國會剩餘任期的議長 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-han-xun-dang-91681063) |
| 2023-10-25 | 馬斯克：我們正在悄無聲息地走向第三次世界大戰 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ma-si-ke-wo-men-91636637) |
| 2023-10-25 | 《國會山報》報道：議長候選人麥克·約翰遜是誰？ | The Hill |  | 原文鏈接：https://thehill.com/homenews/house/4268677-mike-johnson-gop-house-speaker-race/ | [link](https://thehill.com/homenews/house/4268677-mike-johnson-gop-house-speaker-race/) | y | [post](https://www.patreon.com/u80682909/posts/guo-hui-shan-bao-91636199) |
| 2023-10-24 | 我們製造的惡魔 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-zhi-zao-e-91610233) |
| 2023-10-24 | 唐納德·川普：交易的藝術（國語版） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tang-na-de-chuan-91607721) |
| 2023-10-24 | 關於以色列與哈馬斯的代溝問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guan-yu-yi-se-yu-91573310) |
| 2023-10-24 | 校園對西方文明的危害 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xiao-yuan-dui-xi-91572540) |
| 2023-10-23 | RCP調查報告：電動汽車插座的成本和物流的困境 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/rcpdiao-cha-bao-91549686) |
| 2023-10-23 | "肖文未謀殺喬治·弗洛伊德" |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xiao-wen-wei-mou-91508559) |
| 2023-10-23 | 大學的弊病及治療方法 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-xue-de-bi-ji-91507451) |
| 2023-10-22 | 以色列陷入了西方負罪感的困境 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-se-lie-xian-91484030) |
| 2023-10-22 | 一位作家給左翼猶太同胞的一封信 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-wei-zuo-jia-91478299) |
| 2023-10-22 | 書評：馬丁·巴倫的《權力的碰撞》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shu-ping-ma-ding-91477265) |
| 2023-10-22 | 自戀加劇了國會的功能障礙 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zi-lian-jia-ju-91448373) |
| 2023-10-21 | CNN報道：大學捐助的多米諾骨牌效應 | CNN |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cnnbao-dao-da-de-91428500) |
| 2023-10-21 | 《紐約郵報》報道：國會發現支票記錄，喬·拜登從弟弟處獲取20萬美元 | NY Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-91427705) |
| 2023-10-21 | BBC 報道：揭開哈馬斯高層人物的面紗 | BBC |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bbc-bao-dao-jie-91396802) |
| 2023-10-20 | 司法部法律的公然政治化：兩起罪行的判決的比較（第一部分） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/si-fa-bu-fa-lu-91378134) |
| 2023-10-20 | 拜登要國會撥款一千零五十億美元用於烏克蘭、以色列、印太、邊境 |  |  |  | [link](https://time.com/6326234/biden-oval-office-address-israel-ukraine-funding/) | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-yao-guo-91338419) |
| 2023-10-20 | RCP報道：拜登講話將烏克蘭和以色列掛鉤 |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/10/20/different_wars_same_global_battle_for_democracy_biden_links_ukraine_and_israel_149935.html) | y | [post](https://www.patreon.com/u80682909/posts/rcpbao-dao-bai-91337271) |
| 2023-10-19 | 恢復校園的道德清晰明朗度 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hui-fu-xiao-yuan-91313169) |
| 2023-10-19 | 一個以色列人的戰爭故事 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-ge-yi-se-lie-91297493) |
| 2023-10-19 | 陀思妥耶夫斯基知道：它可能發生在這裡（Dostoevsky Knew: It Can Happen Here ） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tuo-si-tuo-ye-fu-91276709) |
| 2023-10-19 | 對川普的禁言令應該被撤銷 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-chuan-pu-de-91275135) |
| 2023-10-19 | 白宮内以色列的敵人 |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/10/19/before_joining_biden_administration_white_house_staf) | n | [post](https://www.patreon.com/u80682909/posts/bai-gong-nei-yi-91274349) |
| 2023-10-18 | 走向極端主義的長征 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zou-xiang-ji-zhu-91256031) |
| 2023-10-18 | 《國會山》報：衆議院共和黨人仍未能選出新議長 | The Hill |  |  | [link](https://thehill.com/homenews/house/426262) | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-shan-bao-91243709) |
| 2023-10-18 | 川普總統在《新聞周刊》發文，闡述中東政策（中英文對照） |  |  |  | [link](https://www.newsweek.com/donald-trump-bidens-weakness-incompetence-strengthened-iran-hamas-opinion-1835513) | y | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zong-fa-91213520) |
| 2023-10-17 | 捐助者的反抗是否能拯救美國大學？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/juan-zhu-zhe-de-91191211) |
| 2023-10-17 | 弗吉尼亞州政府推動的學生補習計劃 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fu-ji-ni-ya-zhou-91152716) |
| 2023-10-17 | 為什麼猶太人不肯讓自己被殺？ |  |  |  | [link](https://www.spiked-online.com/2023/10/16/why-wont-the-jews-just-let-themselves-be-killed/) | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-you-91146768) |
| 2023-10-17 | 《華爾街日報》社論：對伊朗緩政策的失敗 | WSJ |  |  | [link](https://www.wsj.com/articles/app) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-yi-91144648) |
| 2023-10-16 | Iddo Netanyahu：《約尼的最後一戰·恩德培救援行動，1976》，粵語 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/iddo-netanyahu-91119612) |
| 2023-10-16 | 哈馬斯消失後留下的廢墟：美國的中東政策已經崩潰 |  |  |  | [link](https://amgreatness.com/2023/10/16/our-post-hamas-wreckage/) | n | [post](https://www.patreon.com/u80682909/posts/ha-ma-si-xiao-de-91079860) |
| 2023-10-16 | 川普正在崛起 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zheng-91077928) |
| 2023-10-15 | 以巴衝突的歷史根源 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-ba-chong-tu-91056137) |
| 2023-10-15 | 維克多·雨果：九三年，第三卷（完） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-ke-duo-yu-di-91050213) |
| 2023-10-15 | 福克斯新聞：哈佛大學350名教授寫公開信譴責哈馬斯屠殺 |  |  |  | [link](https://www.foxnews.com/us/hundreds-harvard-faculty-sign-) | n | [post](https://www.patreon.com/u80682909/posts/fu-ke-si-xin-wen-91038130) |
| 2023-10-15 | 法學教授：新證據不利於拜登為保留文件辯護 |  |  |  | [link](https://thehill.com/opinion/criminal-justice/4254963-new-evidence-may-des) | n | [post](https://www.patreon.com/u80682909/posts/fa-xue-jiao-shou-91023502) |
| 2023-10-15 | 左派的殘酷 |  |  | 原文鏈接：https://www.washingtonexaminer.com/restoring-america/patriotism-unity/the-cruelty-of-the-left | [link](https://www.washingtonexaminer.com/restoring-america/patriotism-unity/the-cruelty-of-the-left) | y | [post](https://www.patreon.com/u80682909/posts/zuo-pai-de-can-91018834) |
| 2023-10-15 | 左派和穆斯林極端分子之間的可怕聯盟 |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/10/15/the_sick_alliance_between_the_left_and_muslim_extremists_149901.html) | y | [post](https://www.patreon.com/u80682909/posts/zuo-pai-he-mu-si-91017696) |
| 2023-10-14 | 維克多·雨果：九三年，第二卷 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-ke-duo-yu-di-90996239) |
| 2023-10-14 | 伊朗對奧巴馬與拜登政府的滲透 |  |  |  | [link](https://www.heritage.org/middle-east/commen) | n | [post](https://www.patreon.com/u80682909/posts/yi-lang-dui-ao-90995125) |
| 2023-10-14 | 美國社會與選舉面面觀 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-she-hui-90968444) |
| 2023-10-14 | 一位以色列和平主義者的心聲 |  |  |  | [link](https://www.thefp.com/p/daniel-pearl-cousin-h) | n | [post](https://www.patreon.com/u80682909/posts/yi-wei-yi-se-lie-90963247) |
| 2023-10-13 | 維克多·雨果：九三年，第一卷 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-ke-duo-yu-di-90936887) |
| 2023-10-13 | 鮑勃·梅嫩德茲是華盛頓的病症 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bao-bo-mei-nen-90899083) |
| 2023-10-13 | 《自由報》報道：年輕猶太人為“全球聖戰日”做好準備 | 自由報 |  | 原文鏈接：https://www.thefp.com/p/young-jews-brace-for-a-day-of-global-jihad | [link](https://www.thefp.com/p/young-jews-brace-for-a-day-of-global-jihad) | y | [post](https://www.patreon.com/u80682909/posts/zi-you-bao-bao-90896534) |
| 2023-10-13 | 哈馬斯和道德的明確性 |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/10/13/hamas_and_amoral_clarity_149) | n | [post](https://www.patreon.com/u80682909/posts/ha-ma-si-he-dao-90896020) |
| 2023-10-12 | Politico分析報道：中國對哈馬斯發出的軟訊息是其大戰略的一部分 |  |  |  | [link](https://www.politico.com/news/2023/10/11/israel-hamas-china-middle-east-policy-00120995) | n | [post](https://www.patreon.com/u80682909/posts/politicofen-xi-90876529) |
| 2023-10-12 | 大學校園裏的懦弱與責任 |  |  | 原文鏈接：https://www.thefp.com/p/campus-cowardice-and-where-the-buck | [link](https://www.thefp.com/p/campus-cowardice-and-where-the-buck) | y | [post](https://www.patreon.com/u80682909/posts/da-xue-xiao-yuan-90872760) |
| 2023-10-12 | 《國會山報》突發新聞報道：史蒂夫·斯卡利斯退出競選眾議院議長 | The Hill |  |  | [link](https://thehill.com/homenews/house/4253448-steve-scalise-drops-out-speakers) | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-shan-bao-90871981) |
| 2023-10-12 | 以色列是如何被突襲的 |  |  |  | [link](https://www.thefp.com/p/how-israel-got-ambushed) | n | [post](https://www.patreon.com/u80682909/posts/yi-se-lie-shi-ru-90836657) |
| 2023-10-12 | 下一位議長必須兌現承諾，徹查一月六日 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xia-yi-wei-yi-bi-90835845) |
| 2023-10-11 | 哈佛大學是美國的恥辱 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-da-xue-shi-90813488) |
| 2023-10-11 | 斯卡里斯獲得共和黨競選議長提名 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/si-qia-li-si-huo-90808381) |
| 2023-10-11 | 國會監察委員會發帖：拜登與兒子兄弟的兩萬九千份電郵 |  |  |  | [link](https://twitt) | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-jian-cha-90773112) |
| 2023-10-11 | 白宮已經被極端分子劫持 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-gong-yi-jing-90772332) |
| 2023-10-11 | 大屠殺場景：來自被哈馬斯摧毀的以色列城鎮 |  |  |  | [link](https://www.msn.com/en-us/news/worl) | n | [post](https://www.patreon.com/u80682909/posts/da-tu-sha-chang-90771617) |
| 2023-10-10 | 《華爾街日報》評論：這不是你父親時代的小偷 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-bu-90747038) |
| 2023-10-10 | 他們就是那種人 |  |  |  | [link](https://www.thefp.com/p/w) | n | [post](https://www.patreon.com/u80682909/posts/ta-men-jiu-shi-90746201) |
| 2023-10-10 | 以色列政府：哈馬斯恐怖襲擊死亡人數過千 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-se-lie-zheng-90745562) |
| 2023-10-10 | 圍繞著前伊朗特使羅布·馬利的疑團：「國務院最嚴重的醜聞」 |  |  |  | [link](https://nypost.com/2023/10/09/suspended-) | n | [post](https://www.patreon.com/u80682909/posts/wei-rao-zhu-qian-90708385) |
| 2023-10-10 | 就以色列為生存而戰的反思 |  |  |  | [link](https://amgreatne) | n | [post](https://www.patreon.com/u80682909/posts/jiu-yi-se-lie-er-90707437) |
| 2023-10-09 | 為什麼會有人為哈馬斯的大屠殺辯護？ |  |  |  | [link](https://themessenger.com/opinion/hamas-israel-att) | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-hui-90683474) |
| 2023-10-09 | 哈佛大學31個組織指責以色列對哈馬斯襲擊“完全負責” |  |  |  | [link](https://nypost.com/2023/10/09/thirty-one-harvard-o) | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-da-xue-zu-90682930) |
| 2023-10-09 | 哈馬斯在策劃毀滅性攻擊時如何欺騙以色列 |  |  |  | [link](https://www.reuters.com/world/middle-east/how-israel-was-duped-hamas-planned-devastating-assault-2023-10-08/?stream=top) | y | [post](https://www.patreon.com/u80682909/posts/ha-ma-si-zai-ce-90650848) |
| 2023-10-09 | 為哈馬斯歡呼的西方左派 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-ha-ma-si-hu-90643369) |
| 2023-10-09 | 《華爾街日報》報道：伊朗幫助策劃了哈馬斯的襲擊 | WSJ |  |  | [link](https://www.wsj.com/world/middle-east/iran-israel-hamas-strike-) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-yi-90640579) |
| 2023-10-08 | 哈馬斯襲擊與拜登政府的政策失誤 |  |  |  | [link](https://twitter.com/VDHanson/status/1710741034320417027) | n | [post](https://www.patreon.com/u80682909/posts/ha-ma-si-xi-ji-90607346) |
| 2023-10-08 | 《華爾街日報》社論：戰爭再次回到中東 | WSJ |  |  | [link](https://www.wsj.com/articles/israel-gaza-hamas-attack-war-benjamin-netanyahu-joe-biden-ed215bdd?mod=opinion_lead_pos1) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ci-90580441) |
| 2023-10-08 | 美國對以色列的背叛 |  |  | 原文鏈接：https://www.tabletmag.com/sections/israel-middle-east/articles/americas-betrayal-of-israel | [link](https://www.tabletmag.com/sections/israel-middle-east/articles/americas-betrayal-of-israel) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-dui-yi-90578998) |
| 2023-10-07 | 《Politico》專家采訪：談哈馬斯對以色列的突襲 | Politico |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/politico-zhuan-90562253) |
| 2023-10-07 | 《華爾街日報》報道：哈馬斯攻擊後以色列開始思考：這是怎麼發生的？ | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ha-90560176) |
| 2023-10-07 | 以色列總理内塔尼亞胡對全國人民的講話 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-se-lie-zong-90526540) |
| 2023-10-07 | 《華爾街日報》書評：湯瑪斯·索威爾對“社會正義”問題的看法 | WSJ |  |  | [link](https://www.wsj.com/articles/thomas-sowell-on-the-trouble-with-social-justice-race-economics-b) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ma-90526264) |
| 2023-10-07 | 你應該相信民意調查還是特別選舉？看弗吉尼亞 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ni-ying-gai-xin-90524037) |
| 2023-10-06 | 路透社報道：美國限制與42家中國企業的貿易 | Reuters |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lu-tou-she-bao-90496647) |
| 2023-10-06 | 全球通貨膨脹高峰的解剖 |  |  |  | [link](https://www.project-syndicate.org/commentary/inflatio) | n | [post](https://www.patreon.com/u80682909/posts/quan-qiu-tong-de-90495914) |
| 2023-10-06 | Politico報道：川普支持吉姆·喬丹當下一任眾議院議長 | Politico |  |  | [link](https://www.politico.com/news/2023/10/06/trump-endorses-jim-jordan-as-next-house-speaker-00120312) | n | [post](https://www.patreon.com/u80682909/posts/politicobao-dao-90460285) |
| 2023-10-06 | 《華爾街日報》評論：蓋茨等人：一個老掉牙的故事 | WSJ |  |  | [link](https://www.wsj.com/articles/gaetz-co-a) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ci-90458758) |
| 2023-10-05 | 霸權的結束不代表美國的結束 |  |  |  | [link](https://www.realclearworld.com/articles/2023/10) | n | [post](https://www.patreon.com/u80682909/posts/ba-quan-de-jie-90434904) |
| 2023-10-05 | 彭博社報道：美國加强在亞洲的情報工作 | Bloomberg |  |  | [link](https://www) | n | [post](https://www.patreon.com/u80682909/posts/peng-bo-she-bao-90382628) |
| 2023-10-05 | 調查記者赫什：拍馬屁和撒謊的米利將軍 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/diao-cha-ji-zhe-90379683) |
| 2023-10-05 | RCP報道：麥卡錫被罷免暴露出川普陣營中的裂痕 |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/10/05/mccarthy_mutiny_reveals_crack) | n | [post](https://www.patreon.com/u80682909/posts/rcpbao-dao-mai-90378198) |
| 2023-10-04 | 洛杉磯的「地獄房客」 |  |  |  | [link](https://nypost.com/2023/10/04/airbnb-guest-from-hell-refu) | n | [post](https://www.patreon.com/u80682909/posts/luo-shan-ji-de-90347107) |
| 2023-10-04 | 哈耶克是誰？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-ye-ke-shi-90345143) |
| 2023-10-04 | 阿塞拜疆在卡拉巴赫勝利引發摩爾多瓦地區可能的暴力 |  |  |  | [link](https://jamestown.org/program/bakus-) | n | [post](https://www.patreon.com/u80682909/posts/sai-bai-jiang-la-90304121) |
| 2023-10-04 | 《華爾街日報》：麥卡錫被罷免之後國會的下一步 | WSJ |  |  | [link](https://www.wsj.com/politics/what-happens-next-in-th) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-xi-90302129) |
| 2023-10-03 | 《外交事務》重磅長文：中國經濟奇跡的結束 | Foreign Affairs |  | 【原文鏈接：https://www.foreignaffairs.com/china/end-china-economic-miracle-beijing-washington】 | [link](https://www.foreignaffairs.com/china/end-china-economic-miracle-beijing-washington) | y | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-90282340) |
| 2023-10-03 | 新聞報道：麥卡錫成為美國歷史上首位被罷免的眾議院議長 |  |  |  | [link](https://rollcall.com/2023/10/03/mccarthy-becomes-first-speaker) | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-bao-dao-90281608) |
| 2023-10-03 | 《外交事務》：中國經濟的崩潰由誰引起？（三篇之三） | Foreign Affairs |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-shi-wu-90250217) |
| 2023-10-02 | 塔克·卡爾森：談川普今天在紐約的庭審 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-90219881) |
| 2023-10-02 | 美國的荷馬：歷史學家帕克曼 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-he-ma-90215672) |
| 2023-10-02 | 運作失靈的超級大國：分裂的美國能夠遏制中國和俄羅斯嗎？ |  |  | 原文鏈接：https://www.foreignaffairs.com/united-states/robert-gates-america-china-russia-dysfunctional-superpower | [link](https://www.foreignaffairs.com/united-states/robert-gates-america-china-russia-dysfunctional-superpower) | y | [post](https://www.patreon.com/u80682909/posts/yun-zuo-shi-ling-90187824) |
| 2023-10-01 | 2024總統大選是否會引發暴力？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024zong-tong-da-90168465) |
| 2023-10-01 | 拉響火警阻礙投票的議員被調查 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/la-xiang-huo-zu-90160913) |
| 2023-10-01 | 民主黨的違法陰謀以排除川普於2024年的選票 |  |  | 原文鏈接：https://www.washingtontimes.com/news/2023/sep/29/democrats-lawless-game-to-remove-trump-from-2024-b/ | [link](https://www.washingtontimes.com/news/2023/sep/29/democrats-lawless-game-to-remove-trump-from-2024-b/) | y | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-de-90133549) |
| 2023-10-01 | 他們無論如何都會投票給喬·拜登 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-men-wu-lun-ru-90132070) |
### 2023-09

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-09-30 | 為什麼奧威爾的著作仍然有生命力 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-ao-er-90110613) |
| 2023-09-30 | 傳統基金會文章：中國經濟崩潰的警示 |  |  | 原文鏈接：https://www.heritage.org/asia/commentary/chinas-economic-collapse-carries-warning-about-our-own-future | [link](https://www.heritage.org/asia/commentary/chinas-economic-collapse-carries-warning-about-our-own-future) | y | [post](https://www.patreon.com/u80682909/posts/chuan-tong-ji-ji-90110036) |
| 2023-09-30 | 又一輪對亞美尼亞人的種族清洗 |  |  |  | [link](https://compactmag.com/article/the-second-armenian-) | n | [post](https://www.patreon.com/u80682909/posts/you-yi-lun-dui-90093744) |
| 2023-09-30 | 米利將軍的遺產 |  |  |  | [link](https://twitter.co) | n | [post](https://www.patreon.com/u80682909/posts/mi-li-jiang-jun-90089532) |
| 2023-09-30 | 2024：托爾斯泰對陣川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024-tuo-er-si-90081233) |
| 2023-09-29 | 洛杉磯小學中的同性戀、變性人教育 |  |  |  | [link](https://www.city-jou) | n | [post](https://www.patreon.com/u80682909/posts/luo-shan-ji-xiao-90058376) |
| 2023-09-29 | 美國是否能與中國的一帶一路倡議競爭？ |  |  |  | [link](https://responsiblestatecraft.org/us-china-ind) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-shi-fou-90057815) |
| 2023-09-29 | 真理和科學：諾貝爾獎得主對學生的建議 |  |  |  | [link](https://www.re) | n | [post](https://www.patreon.com/u80682909/posts/zhen-li-he-ke-er-90057345) |
| 2023-09-29 | 共和黨内的大佬支持弗吉尼亞州長楊金參選 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-nei-90028989) |
| 2023-09-28 | 中國留美學生的三十年 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-liu-de-90003222) |
| 2023-09-28 | 烏克蘭的複雜局勢 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wu-ke-lan-de-fu-90003080) |
| 2023-09-28 | Megyn Kelly 的節目對共和黨候選人第二次辯論的分析 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/megyn-kelly-de-90001481) |
| 2023-09-28 | 川普總統在密西根對汽車工人講話 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zong-mi-89970202) |
| 2023-09-28 | 共和黨總統候選人提名七位競爭第二次辯論 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-hou-89969871) |
| 2023-09-27 | 新聞回放：國會披露獲得了七百頁證據顯示拜登家族腐敗 |  |  |  | [link](https://nypost.co) | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-hui-fang-89949663) |
| 2023-09-27 | 來自中國的匯款以喬·拜登的威爾明頓住宅作為受益人地址 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lai-zi-zhong-guo-89945132) |
| 2023-09-27 | 《希特勒之春》？ |  |  |  | [link](https://amgreatness.com/2) | n | [post](https://www.patreon.com/u80682909/posts/xi-te-le-zhi-89918744) |
| 2023-09-27 | 金里奇：今晚電視辯論或將成爲選舉轉折點 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-li-qi-jin-ju-89917422) |
| 2023-09-26 | 調查記者西莫·赫什：一年來關於北溪管道（Nord Stream）的謊言 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/diao-cha-ji-zhe-89896767) |
| 2023-09-26 | 政府對亞馬遜的新攻擊可能會導致這家商業巨頭完全重組 |  |  |  | [link](https://www.politico.com/news/202) | n | [post](https://www.patreon.com/u80682909/posts/zheng-fu-dui-ya-89895952) |
| 2023-09-26 | 《華爾街日報》評論：基於規則的國際秩序正悄悄地解體 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ji-89861581) |
| 2023-09-25 | 《時代》雜志長篇報道：相信自己會長生不老的男人 | Time |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shi-dai-za-zhi-89840512) |
| 2023-09-25 | 民意調查顯示：起訴川普在選民中起了反作用 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-yi-diao-cha-89816207) |
| 2023-09-24 | 《閉門造車：中情局的CHAOS行動是什麼？》 |  |  |  | [link](https://sofrep.com) | n | [post](https://www.patreon.com/u80682909/posts/bi-men-zao-che-89785689) |
| 2023-09-24 | CNN報道：中國停止出口兩種與晶片生產相關的鎵和鍺 | CNN |  |  | [link](https://www.cnn.com/2023/09/21/economy/china-chip-material-exports-drop-intl-h) | n | [post](https://www.patreon.com/u80682909/posts/cnnbao-dao-zhong-89785155) |
| 2023-09-24 | 最新民調：拜登落後川普九個百分點 |  |  | 原文鏈接：https://abcnews.go.com/Politics/troubles-biden-age-reelection-campaign-poll/story?id=103436611 | [link](https://abcnews.go.com/Politics/troubles-biden-age-reelection-campaign-poll/story?id=103436611) | y | [post](https://www.patreon.com/u80682909/posts/zui-xin-min-diao-89757059) |
| 2023-09-24 | 巴爾的摩市四成的公立學校中沒有一名學生數學及格 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ba-er-de-mo-shi-89756250) |
| 2023-09-24 | 疫情與言論自由 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/yi-qing-yu-yan-89755078) |
| 2023-09-23 | 共和黨總統候選人Ramaswamy談他的中國政策 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-hou-89739622) |
| 2023-09-23 | 《國會山》報：六個影響2024年總統大選的女人 | The Hill |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-shan-bao-89716965) |
| 2023-09-23 | 下一次共和黨革命的内幕 |  |  |  | [link](https://www.politico.com/news/magazine/2023/09/19/project-2025-) | n | [post](https://www.patreon.com/u80682909/posts/xia-yi-ci-gong-89713385) |
| 2023-09-22 | 犯罪率與恥辱感的關聯 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fan-zui-lu-yu-ru-89697108) |
| 2023-09-22 | 新澤西州民主黨籍參議員梅嫩德茲被控腐敗罪 |  |  |  | [link](https://www.nbcnewyork.com/investigations/nj-sen-bob-menendez-and-wife-indicted-on-) | n | [post](https://www.patreon.com/u80682909/posts/xin-ze-xi-zhou-89696231) |
| 2023-09-22 | 轉發：趙樂際是否被清洗？ |  |  |  | [link](https://ipkmedia.com/250119/) | n | [post](https://www.patreon.com/u80682909/posts/zhuan-fa-zhao-le-89672445) |
| 2023-09-22 | 即使是最專制的政權也無法壓制獨立思考 |  |  | 原文鏈接：https://www.nytimes.com/2023/09/21/opinion/china-underground-historians.html?searchResultPosition=1 | [link](https://www.nytimes.com/2023/09/21/opinion/china-underground-historians.html?searchResultPosition=1) | y | [post](https://www.patreon.com/u80682909/posts/ji-shi-shi-zui-89667697) |
| 2023-09-22 | 政府造成的邊境災難 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zheng-fu-zao-de-89665206) |
| 2023-09-22 | 被亞馬遜抹去的男人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bei-ya-ma-xun-mo-89664601) |
| 2023-09-21 | Covid新警告：非理性壓倒理性 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/covidxin-jing-li-89641889) |
| 2023-09-20 | RealClearPolitics報道：共和黨參議員塔布維爾阻擋軍事晉升 | RealClearPolitics |  |  | [link](https://www.realclearpoliti) | n | [post](https://www.patreon.com/u80682909/posts/realclearpolitic-89583482) |
| 2023-09-20 | 左右兩派的母親爭戰2024年大選戰場 |  |  |  | [link](https://www.usatoday.com/story/news/politics/2023/09/19/moms-) | n | [post](https://www.patreon.com/u80682909/posts/zuo-you-liang-de-89556841) |
| 2023-09-19 | 《Asia Times》報道：中國經濟是否像九十年代初的日本一樣不確定？ | Asia Times |  |  | [link](https://asiatimes.c) | n | [post](https://www.patreon.com/u80682909/posts/asia-times-bao-89536774) |
| 2023-09-19 | 看著厭食症女孩在網絡上死去… |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/kan-zhu-yan-shi-89536425) |
| 2023-09-19 | 拜登如何嚴密地保住自己 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-ru-he-89526563) |
| 2023-09-19 | 《華盛頓郵報》報道：民主黨內部對拜登的擔憂不斷增加 | Washington Post |  |  | [link](https://www.washingtonpost.com/nation/2023/09/18/biden-dem) | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-bu-89507237) |
| 2023-09-18 | 刷屏一代人的孤獨 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shua-ping-yi-dai-89431631) |
| 2023-09-18 | 你的汽車裡是否藏著間諜？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ni-de-qi-che-li-89451122) |
| 2023-09-18 | 福克斯突發新聞：亨特·拜登告國稅局 |  |  | 原文鏈接：https://www.foxnews.com/politics/hunter-biden-sues-irs-alleges-agents-tried-target-embarrass-him | [link](https://www.foxnews.com/politics/hunter-biden-sues-irs-alleges-agents-tried-target-embarrass-him) | y | [post](https://www.patreon.com/u80682909/posts/fu-ke-si-tu-fa-89450023) |
| 2023-09-18 | 中國的人口定時炸彈、腐敗和債務將導致經濟崩潰 |  |  |  | [link](https://nypost.com/2023/09/16/chinas-populat) | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-de-ren-89448652) |
| 2023-09-17 | 不肯去約會的男人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-ken-qu-yue-de-89430705) |
| 2023-09-17 | 價值32萬億美元的通往毀滅的道路 |  |  |  | [link](https://amgreatness.com/2023/09/16/paving-a-32-trillion-) | n | [post](https://www.patreon.com/u80682909/posts/jia-zhi-32wan-yi-89429832) |
| 2023-09-17 | 又一輪口罩狂熱 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/you-yi-lun-kou-89401186) |
| 2023-09-16 | 大學排名的急轉直下 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/da-xue-pai-ming-89386351) |
| 2023-09-16 | 川普的領先優勢能有多大？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-de-ling-89371427) |
| 2023-09-16 | 歷史很重要 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-shi-hen-zhong-89364520) |
| 2023-09-16 | 身份的可塑性：評奧利·倫敦的《性別瘋狂》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shen-fen-de-ke-89362257) |
| 2023-09-16 | 亨特·拜登和新聞業的死亡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-89361649) |
| 2023-09-15 | 德桑蒂斯的競選發生了什麼？ |  |  |  | [link](https://www.realclearpol) | n | [post](https://www.patreon.com/u80682909/posts/de-sang-di-si-de-89345034) |
| 2023-09-15 | 中國在拉美：門羅主義正在消失 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-zai-la-89325541) |
| 2023-09-15 | 外界聽不到的氣候異見人士 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jie-ting-bu-89324858) |
| 2023-09-15 | 2023-09-15 民主黨内部呼聲要拜登退選 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-09-15-min-89317893) |
| 2023-09-15 | 中國經濟：進入停滯時代 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-jing-89314035) |
| 2023-09-15 | 《底特律自由報》報道：美國汽車工會大罷工 | Detroit Free Press |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/di-te-lu-zi-you-89312861) |
| 2023-09-14 | Megyn Kelly 采訪前總統川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/megyn-kelly-cai-89291803) |
| 2023-09-14 | 《華爾街日報》報道：亨特·拜登被控非法擁有槍支罪 | WSJ |  | 原文鏈接：https://www.wsj.com/politics/hunter-biden-indicted-on-gun-charges-5d6bdcaf?mod=hp_lead_pos1 | [link](https://www.wsj.com/politics/hunter-biden-indicted-on-gun-charges-5d6bdcaf?mod=hp_lead_pos1) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-te-89281463) |
| 2023-09-14 | 書評：克里斯托弗·魯福（Christopher Rufo）的新書令人印象深刻 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shu-ping-ke-li-89261818) |
| 2023-09-14 | 衆議院彈劾調查中的五個事實 |  |  | 原文鏈接：https://themessenger.com/opinion/five-facts-that-compel-the-houses-biden-impeachment-inquiry | [link](https://themessenger.com/opinion/five-facts-that-compel-the-houses-biden-impeachment-inquiry) | y | [post](https://www.patreon.com/u80682909/posts/zhong-yi-yuan-he-89259947) |
| 2023-09-13 | 地緣政治在發生翻天覆地的轉變，美國卻在睡夢中 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/di-yuan-zheng-fa-89238882) |
| 2023-09-13 | 麥卡錫議長，證據在哪裡？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mai-qia-xi-yi-ju-89231324) |
| 2023-09-13 | AI總統候選人的曙光：認識Chat2024的“克隆候選人” |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/09/13/dawn_of_the_ai_presidential_) | n | [post](https://www.patreon.com/u80682909/posts/aizong-tong-hou-89230796) |
| 2023-09-13 | 《華盛頓郵報》著名左翼記者：拜登總統不應再次競選2024年 | Washington Post |  |  | [link](https://webcache.googleuser) | y | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-yi-89209920) |
| 2023-09-12 | 中情局内部揭發：美國情報機構掩蓋新冠病毒來源 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-qing-ju-bu-89189602) |
| 2023-09-12 | 《華爾街日報》評論：彈劾喬·拜登 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-he-89158264) |
| 2023-09-12 | 佛羅里達新學院的一場公民權災難 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fo-luo-li-da-xin-89156166) |
| 2023-09-12 | 憤怒的他們已經精疲力竭：汽車工人準備罷工 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fen-nu-de-ta-men-89154847) |
| 2023-09-11 | 我們在法庭上擊敗了政府對科學的審查 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-zai-fa-ji-89137761) |
| 2023-09-11 | 中國經濟的真正問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-jing-89136859) |
| 2023-09-11 | 文化戰爭中不能沒有電影 |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/0) | n | [post](https://www.patreon.com/u80682909/posts/wen-hua-zhan-bu-89101991) |
| 2023-09-11 | 22年來的「永不忘記」，拜登總統卻在911事件紀念日時身在... 阿拉斯加 |  |  |  | [link](https://nypost.com/2023) | n | [post](https://www.patreon.com/u80682909/posts/22nian-lai-de-bu-89100399) |
| 2023-09-10 | 《華盛頓時報》報道：弗吉尼亞州長特赦在校董會上抗議的男子 | Washington Times |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-fu-89075175) |
| 2023-09-10 | 跨性別兒童的狂熱需停止 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/kua-xing-bie-er-89053042) |
| 2023-09-10 | 令人擔憂的喬治亞大陪審團 |  |  |  | [link](https://thehill.com/opinion/criminal-justice/4194898) | n | [post](https://www.patreon.com/u80682909/posts/ling-ren-dan-you-89052407) |
| 2023-09-09 | 中國官方媒體讚揚ESG：與我們的社會信用體系非常相似！ |  |  |  | [link](https://www.breitbart.com/nati) | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-guan-89033830) |
| 2023-09-09 | 威斯康星州大法官提供2020選舉受干預的證詞 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-si-kang-xing-89009671) |
| 2023-09-08 | 《華爾街日報》報道：購物越來越不令人愉快 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-wu-88992424) |
| 2023-09-08 | 相信邁克·加拉格爾議員的說法 |  |  |  | [link](https://www.realcleardefense.co) | n | [post](https://www.patreon.com/u80682909/posts/xiang-xin-mai-ke-88992003) |
| 2023-09-08 | 聯邦政府在2015年就收到了關於亨特·拜登商業交易的報告 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lian-bang-zheng-88991756) |
| 2023-09-08 | 反文化革命已經來臨 |  |  |  | [link](https://sashastone.subst) | n | [post](https://www.patreon.com/u80682909/posts/fan-wen-hua-ge-88961474) |
| 2023-09-07 | 美國的職業道德正在消失 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-zhi-88343490) |
| 2023-09-07 | 《華盛頓時報》社論：拜登對石油的打壓增強了金磚國家的競爭力 | Washington Times |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-de-88942788) |
| 2023-09-07 | 崩潰的英國：出了什麼問題？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/beng-kui-de-ying-88942339) |
| 2023-09-07 | 拯救工人，拯救美國 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zheng-jiu-gong-88894350) |
| 2023-09-06 | 喬治亞州的州務卿：我无法阻止川普参加选举 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-zhi-ya-zhou-88893790) |
| 2023-09-06 | 2023-09-06 談《習近平的結局》一文 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-09-06-tan-88859887) |
| 2023-09-06 | 《紐約郵報》報道：哈佛大學被評為2023年言論自由最差的學校 | NY Post |  |  | [link](https://nypost.com/2023/09/06/harvard) | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-88853760) |
| 2023-09-06 | 爲了發表，我在氣候變化論文中刻意省略了完整的真相 |  |  |  | [link](https://www.thefp.com/p/i-overhyped-climate-change-to-get-published) | n | [post](https://www.patreon.com/u80682909/posts/wei-liao-fa-biao-88853157) |
| 2023-09-06 | 對兒童的政治剝削：聯合國正在利用“兒童權利”來推動精英的綠色議程 |  |  |  | [link](https://www.spiked-online.com/2023/09/05/the-political-exploitation-of-children) | n | [post](https://www.patreon.com/u80682909/posts/dui-er-tong-de-88852248) |
| 2023-09-05 | 習近平的結局（一，粵語） |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/xi-jin-ping-de-88837535) |
| 2023-09-05 | 在對中國的高科技戰中，拜登正在失利 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-dui-zhong-de-88805470) |
| 2023-09-05 | CBS報道：彼得·納瓦羅（Peter Navarro）因藐視國會指控即將開審 | CBS |  |  | [link](https://www.cbsnews.com/news/peter-) | n | [post](https://www.patreon.com/u80682909/posts/cbsbao-dao-bi-de-88803418) |
| 2023-09-05 | 對拜登的彈劾調查逐漸浮現 |  |  |  | [link](https://thespec) | n | [post](https://www.patreon.com/u80682909/posts/dui-bai-deng-de-88802932) |
| 2023-09-05 | 匈牙利總理奧爾班認爲起訴川普是共產黨的做法 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xiong-ya-li-zong-88801811) |
| 2023-09-05 | 程翔：認識中共對香港和西方的滲透 |  |  |  | [link](https://thechasernews.co.uk/%e4%be%86%e8%ab%96%ef%bd%9c%e8%aa%8d%e8%ad%98%e4%b8%ad%e5%85%b1%e5%b0%8d%e9%a6%99%e6%b8%af%e5%92%8c%e8%a5%bf%e6%96%b9%e7%9a%84%e6%bb%b2%e9%80%8f/) | y | [post](https://www.patreon.com/u80682909/posts/cheng-xiang-ren-88798376) |
| 2023-09-04 | 左派對我們的國家做了什麽 |  |  |  | [link](https://amgreatness.com/2023/09/04/what-the-left-di) | n | [post](https://www.patreon.com/u80682909/posts/zuo-pai-dui-wo-88770806) |
| 2023-09-04 | 「脆弱的男性氣概」是否正是我們的男性問題所在？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cui-ruo-de-nan-88752735) |
| 2023-09-04 | 2023-09-24 對組織香港議會有幾多意見 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-09-24-dui-88751863) |
| 2023-09-04 | 薩萊娜·齊托（Salena Zito）：民主黨小心：這些黑人選民厭倦了，正在尋找政治歸屬 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/sa-lai-nuo-qi-88747779) |
| 2023-09-04 | 《華爾街日報》：2023年最重要的選舉將考驗搖擺州選民，以及格倫·楊金的影響力 | WSJ |  |  | [link](https://www.wsj) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-de-88732276) |
| 2023-09-03 | Moms for Liberty（自由媽媽組織）：「我們不與政府共同教養子女」 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/moms-for-liberty-88728733) |
| 2023-09-03 | 「非暴力犯罪」是一個謬誤：即使所謂的輕微違法行為通常都伴隨著暴力的威脅 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fei-bao-li-fan-88728019) |
| 2023-09-03 | 2023-09-01 袁弓夷推薦痛風藥；龔小夏講美國的誕生 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-09-01-yuan-88701756) |
| 2023-09-03 | 袁弓夷推薦的痛風藥 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-tui-88698544) |
| 2023-09-02 | 北約的最新成員國對基督徒引述聖經進行起訴並一路升級 |  |  |  | [link](https://thefederalist.com/2023/09/01/n) | n | [post](https://www.patreon.com/u80682909/posts/bei-yue-de-zui-88674436) |
| 2023-09-02 | 格倫·楊金（Glenn Youngkin）的使命：阻止弗吉尼亞州成為伊利諾伊州 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ge-lun-yang-jin-88673851) |
| 2023-09-02 | 法官表示：川普在佛爾頓縣的審判將會被電視轉播和直播 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fa-guan-biao-shi-88653166) |
| 2023-09-02 | 左派正在抹去歷史 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zuo-pai-zheng-mo-88652691) |
| 2023-09-02 | 美國歷史上最長的罷工 |  |  |  | [link](https://time.com/630) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-li-shi-88652349) |
| 2023-09-01 | 企業研究所報告：中國對南非經濟的陰影 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qi-ye-yan-jiu-ji-88629432) |
| 2023-09-01 | 安·蘭德《阿特拉斯聳聳肩》第二部，第二章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-88580255) |
| 2023-09-01 | 媒體一個接一個的虛假報道，從不後悔 |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/09/01/) | n | [post](https://www.patreon.com/u80682909/posts/mei-ti-yi-ge-jie-88601065) |
| 2023-09-01 | 不要践踏你自己的孩子 |  |  |  | [link](https://thefederalist.com/2023/08/31/dont-tre) | n | [post](https://www.patreon.com/u80682909/posts/bu-yao-jian-ta-88598829) |
| 2023-09-01 | 八旬老人和寡头富豪 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ba-xun-lao-ren-88598064) |
### 2023-08

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-08-31 | 《經濟學人》雜志：喬·拜登的連任之路岌岌可危 | Economist |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-88580078) |
| 2023-08-31 | 中國如何成為新核能之王，以及美國如何試圖東山再起 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-ru-he-88579328) |
| 2023-08-31 | 安·蘭德《阿特拉斯聳聳肩》第二部，第一章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-88534939) |
| 2023-08-31 | 西方未能說服第三世界國家支持烏克蘭 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xi-fang-wei-neng-88538327) |
| 2023-08-31 | 儘管媒體一路掩蓋，美國人對喬·拜登的腐敗行為變得越來越警惕 |  |  |  | [link](https://nypost.com/2023/08/30/americans) | n | [post](https://www.patreon.com/u80682909/posts/jin-guan-mei-ti-88537494) |
| 2023-08-31 | 為什麼學校不告訴美國年輕人什麽是邪惡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-xue-e-88534795) |
| 2023-08-30 | 美國議員談關於烏克蘭戰爭 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-yi-yuan-88499785) |
| 2023-08-30 | 以政治刑事犯罪化的方式起訴川普正威脅著每個人的權利 |  |  |  | [link](https://thehil) | n | [post](https://www.patreon.com/u80682909/posts/yi-zheng-zhi-shi-88499334) |
| 2023-08-30 | 2023-08-30 中共如何定義人民 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-08-30-zhong-88495205) |
| 2023-08-30 | 塔克·卡爾森專訪匈牙利總理奧爾班 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-88480543) |
| 2023-08-30 | 如果拜登退出競選，會怎麼樣？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ru-guo-bai-deng-88479345) |
| 2023-08-30 | 最新發現的拜登證據 — 他使用化名發送的5,400封電子郵件 |  |  |  | [link](https://nypost.com/2023/08/29/biden-sent-5400-secr) | n | [post](https://www.patreon.com/u80682909/posts/zui-xin-fa-xian-88478704) |
| 2023-08-29 | 《時代》雜志報道：許多美國家長對他們的孩子在學校的表現毫不知情 | Time |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shi-dai-za-zhi-88445108) |
| 2023-08-29 | 參考讀物：《共產黨宣言》 |  |  | 《共產黨宣言》繁體版鏈接：http://scholar.fju.edu.tw/%E8%AA%B2%E7%A8%8B%E5%A4%A7%E7%B6%B1/upload/064051/handout/961/D-3903-13769-.pdf | [link](http://scholar.fju.edu.tw/%E8%AA%B2%E7%A8%8B%E5%A4%A7%E7%B6%B1/upload/064051/handout/961/D-3903-13769-.pdf) | y | [post](https://www.patreon.com/u80682909/posts/can-kao-du-wu-88443139) |
| 2023-08-29 | 有理性的人不要戴口罩 |  |  | 原文鏈接：https://www.city-journal.org/article/no-masks-please-were-rational | [link](https://www.city-journal.org/article/no-masks-please-were-rational) | y | [post](https://www.patreon.com/u80682909/posts/you-li-xing-de-88424664) |
| 2023-08-29 | 覺醒主義的美國外交：在全球和國內都不是百分之百受歡迎 |  |  |  | [link](https://www.realclearinvestigations.com/articles/2023/08/29/woke_diplomacy_is_not_americas_most_popular_export_975361.html) | y | [post](https://www.patreon.com/u80682909/posts/jue-xing-zhu-yi-88424129) |
| 2023-08-28 | 共和黨總統提名候選人Vivek Ramaswamy：我在外交政策上的現實主義和復興主義 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-ti-88408706) |
| 2023-08-28 | 2023-08-28 美國國務院警告中國，不得威脅香港民主人士及家屬 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-08-28-mei-88404731) |
| 2023-08-28 | 安·蘭德《阿特拉斯聳聳肩》第一部，第十章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-88344735) |
| 2023-08-28 | 我們時代的重大危機 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-shi-dai-88349593) |
| 2023-08-27 | 川普要給Vivek的頭銜：負責沼澤排水的專員 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-yao-gei-88344576) |
| 2023-08-27 | 安·蘭德《阿特拉斯聳聳肩》第一部，第九章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-88343748) |
| 2023-08-27 | 2023-08-27 袁弓夷接受美國之音采訪談香港議會 |  |  | 專訪鏈接：https://www.youtube.com/watch?v=w22IbJISxQ4 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-08-27-yuan-88342900) |
| 2023-08-27 | 《華爾街日報》報道：為什麼部落主義佔據了我們的政治？ | WSJ |  |  | [link](https://www.wsj.com/politics/why-tribalis) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-mo-88321905) |
| 2023-08-26 | 對「覺醒派資本主義」的戰爭即將蔓延至歐盟 |  |  | 原文鏈接：https://www.politico.eu/article/nigel-farage-bank-coutts-woke-capitalism-right-left-wing-european-union/ | [link](https://www.politico.eu/article/nigel-farage-bank-coutts-woke-capitalism-right-left-wing-european-union/) | y | [post](https://www.patreon.com/u80682909/posts/dui-jue-xing-pai-88306938) |
| 2023-08-26 | 安·蘭德《阿特拉斯聳聳肩》第一部，第八章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-88306002) |
| 2023-08-26 | 金磚國家作用何在？ |  |  |  | [link](https://www.project-syndicate.org/commentary/brics-summit-divergent-interests-undermine-impact-by-ana-palacio-2023-08) | y | [post](https://www.patreon.com/u80682909/posts/jin-zhuan-guo-he-88305883) |
| 2023-08-26 | 保守主義流行文化正經歷一個高峰時刻 |  |  |  | [link](https://thehill.com/homenews/state-watch/4169941-conservative-pop-cultu) | n | [post](https://www.patreon.com/u80682909/posts/bao-shou-zhu-yi-88305494) |
| 2023-08-26 | 美國國務院針對香港政府恐嚇騷然民主人士的聲明 |  |  |  | [link](https://lnks.gd/l/eyJhbGciOiJIUzI1NiJ9.eyJidWxsZXRpbl9saW5rX2lkIjoxMDAsInVyaSI6ImJwMjpjbGljayIsInVybCI6Imh0dHBzOi8vd3d3LnN0YXRlLmdvdi9ob25nLWtvbmctYXV0aG9yaXRpZXMtb25nb2luZy1oYXJhc3NtZW50LWNhbXBhaWduLyIsImJ1bGxldGluX2lkIjoiMjAyMzA4MjYuODE2OTI5MDEifQ.m2ebI3n0fYcJ3N8n9oqE23KlpNoFJztP3ceiHNqXLgI/s/62695856/br/224856249792-l) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-wu-88279862) |
| 2023-08-25 | 以平等之名的野蠻行為： 一位奧斯汀的醫生進行“非二元制”生殖器手術 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-ping-deng-zhi-88258023) |
| 2023-08-25 | 安·蘭德《阿特拉斯聳聳肩》第一部，第七章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-88152983) |
| 2023-08-25 | 2023-08-25 香港議會投票流程；川普自首；普裏戈津被殺 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-08-25-xiang-88237770) |
| 2023-08-25 | 拉馬斯瓦米是首場共和黨辯論的贏家 |  |  |  | [link](https://www.washingtontimes.com/news/2023/aug/24/ramaswamy-walks-away-as-winner-of-first-gop-debate/) | y | [post](https://www.patreon.com/u80682909/posts/la-ma-si-wa-mi-88231422) |
| 2023-08-25 | 法律分析：對川普的指控就是詐騙 |  |  |  | [link](https://americanmind.org/salvo/the-charge-is-the-fraud/) | n | [post](https://www.patreon.com/u80682909/posts/fa-lu-fen-xi-dui-88230722) |
| 2023-08-24 | 中國的工業政策失敗了。美國政客會注意到了嗎？ |  |  |  | [link](https://reason.com/2023/08/21/chinas-industrial-policy-is) | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-de-ye-88208052) |
| 2023-08-24 | 共和黨總統候選人第一場辯論觀察 |  |  |  | [link](https://www.washingtonexaminer.com/opinion/trump-wins-desantis-struggles-haley-shines-and-) | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-hou-88207009) |
| 2023-08-24 | 為何眾議院別無選擇，只能對拜登總統發起彈劾調查？ |  |  |  | [link](https://themessenger.com/opinion/why-the) | n | [post](https://www.patreon.com/u80682909/posts/wei-he-zhong-yi-88206231) |
| 2023-08-24 | 共和黨2024總統提名參選人第一次辯論 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-ti-88180852) |
| 2023-08-24 | GOP八位候選人在密爾瓦基進行辯論 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gopba-wei-hou-mi-88179939) |
| 2023-08-23 | 塔克·卡爾森采訪川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-88164422) |
| 2023-08-23 | 安·蘭德《阿特拉斯聳聳肩》第一部，第五章《德安孔尼亞家族的巔峰》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-87916562) |
| 2023-08-23 | 普京消滅了瓦格納的頭目普里戈津？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/pu-jing-xiao-mie-88152794) |
| 2023-08-23 | 2023-08-23 種族歧視及選舉 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-08-23-zhong-88152662) |
| 2023-08-23 | 共和黨第一場辯論：幕布拉開 |  |  | Vivek Ramaswamy：冉冉升起的謎： | [link](https://www.realclearpolitics.com/articles/2023/08/23/gop_debate_no_1_the_curtain_rises_149659.html?callback=in&code=ODU4ZWRIMWETOWQWNC0ZMZVHLWI3ZJETNDKWMTJIY2EWZDY4&state=3d8aae1193a04d05a75a09b48529c139) | y | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-di-88129891) |
| 2023-08-22 | 八名共和黨總統提名參選人有資格參加周三晚的辯論 |  |  |  | [link](https://thehill.com/homenews/campaign/4163981-8-republican-presidential-candidat) | n | [post](https://www.patreon.com/u80682909/posts/ba-ming-gong-he-88112354) |
| 2023-08-22 | 越來越多的州對中國的限制反映了美國對中國的不信任深度 |  |  |  | [link](https://www.nytimes.com/2023/08/21/us/politics/china-restrictions-distrust.h) | n | [post](https://www.patreon.com/u80682909/posts/yue-lai-yue-duo-88111951) |
| 2023-08-22 | 安·蘭德《阿特拉斯聳聳肩》第一部，第四章《堅定不移的推動者》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-87916201) |
| 2023-08-22 | 觀察共和黨初選辯論的五大關鍵事項 |  |  | 原文鏈接：https://www.newsweek.com/republican-primary-debate-key-things-watch-1821455 | [link](https://www.newsweek.com/republican-primary-debate-key-things-watch-1821455) | y | [post](https://www.patreon.com/u80682909/posts/guan-cha-gong-he-88080664) |
| 2023-08-22 | 偉大的美國城市之死亡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-da-de-mei-si-88075202) |
| 2023-08-22 | 《外交政策雜志》文章：幾乎沒有什麼值得中美之間發動戰爭 | Foreign Policy |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-zheng-88074480) |
| 2023-08-21 | 安·蘭德《阿特拉斯聳聳肩》第一部，第三章《天上地下》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-87916107) |
| 2023-08-21 | 密蘇里州控告拜登政府案最新進展 |  |  |  | [link](https://www.tabletmag.com/sections/news/articles/disinfo-has-its-day-in-court-jenin-youne) | n | [post](https://www.patreon.com/u80682909/posts/mi-su-li-zhou-fu-88044759) |
| 2023-08-21 | 中國：經濟放緩震撼全球，對美國是好消息？ |  |  |  | [link](https://theweek.com/economy/1025874/china-a-slowdown-sends-tremors-worldwide) | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-jing-88031316) |
| 2023-08-21 | 夏威夷的綠色議程及其決策導致該州歷史上最致命的火災 |  |  |  | [link](https://www.dailysignal.com/2023/08/18/hawaiis-green-age) | n | [post](https://www.patreon.com/u80682909/posts/xia-wei-yi-de-lu-88028095) |
| 2023-08-21 | 2023-08-21 香港議會辯論打擂臺；中國經濟無挽救藥方 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-08-21-xiang-88027098) |
| 2023-08-21 | 五個跡象顯示喬·拜登不會在2024年參加競選 |  |  |  | [link](https://www.foxnews.com/opinion/5-indications-joe-bid) | n | [post](https://www.patreon.com/u80682909/posts/wu-ge-ji-xiang-88022114) |
| 2023-08-20 | 民調：五分之二的美國人認為與中國有可能直接衝突 |  |  |  | [link](https://responsiblestatecraft.org/2023/08/18/poll-two-in-five-am) | n | [post](https://www.patreon.com/u80682909/posts/min-diao-wu-fen-88004611) |
| 2023-08-20 | 民主黨人的巴基斯坦金主 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-ren-88004306) |
| 2023-08-20 | 安·蘭德《阿特拉斯聳聳肩》第一部，第二章《鎖鏈》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-87915940) |
| 2023-08-20 | 《紐約時報雜志》：年輕、自由、非白人共和黨人的崛起？ | NYT Magazine |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-87980126) |
| 2023-08-20 | 2023-08-20 習近平思想？香港當局經常會錯意 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-08-20-xi-si-87979571) |
| 2023-08-20 | 長篇報道：亨特·拜登的律師曾經威脅要總統作證 |  |  |  | [link](https://www.politi) | n | [post](https://www.patreon.com/u80682909/posts/chang-pian-bao-87975953) |
| 2023-08-19 | 美中角色互換的設想 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-zhong-jiao-87956167) |
| 2023-08-19 | 安·蘭德：《阿特拉斯聳聳肩》第一部，第一章《主題》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lan-de-te-la-si-87915571) |
| 2023-08-19 | 在多年被逐出主流後，保守的基督教教育在疫情後重生 |  |  |  | [link](https://www.realclearinvestigations.com/articles/2023/08/17/after_years_in_the_wilderness_conservative_christian_education_is_being_born_again_post-pandemic_973263.html) | y | [post](https://www.patreon.com/u80682909/posts/zai-duo-nian-bei-87935029) |
| 2023-08-18 | 川普將不參加首場共和黨辯論，代之以與塔克·卡爾森進行線上訪談 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-jiang-87919013) |
| 2023-08-18 | 美國的民主制度正在出現裂痕。這些力量有助於解釋其中的原因。 |  |  |  | [link](https://www.washingtonpost.com/politics/2023/08/18/american-democracy-polit) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-min-87914873) |
| 2023-08-18 | 塔克·卡爾森采訪37歲的共和黨總統參選人Vivek Ramaswamy |  |  |  | [link](https://twitter.com/TuckerCarlson/status/1692282708397863374T) | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-87895820) |
| 2023-08-18 | 喬·拜登的秘密化名與亨特的烏克蘭生意 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-bai-deng-de-87895598) |
| 2023-08-18 | 2023-08-18 美國兩黨生死決鬥，内戰還是革命？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-08-18-mei-87892171) |
| 2023-08-18 | 中國式的“西方文明“ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-shi-de-87886996) |
| 2023-08-18 | 國稅局：新舊都一樣 |  |  |  | [link](https://www.wsj.com/articles/irs) | n | [post](https://www.patreon.com/u80682909/posts/guo-shui-ju-xin-87886118) |
| 2023-08-18 | 檢控程序中的布爾什維克主義 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jian-kong-cheng-87885071) |
| 2023-08-18 | 黃仁宇：萬歷十五年（國語） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/huang-ren-yu-wan-87734940) |
| 2023-08-17 | 最新消息：喬·拜登是否有一個化名的電子郵件帳戶，他在這個帳戶上與亨特進行了溝通？ |  |  |  | [link](https://townhall.com/tipsheet/kat) | n | [post](https://www.patreon.com/u80682909/posts/zui-xin-xiao-xi-87866986) |
| 2023-08-17 | 彭博社消息：中國恆大集團在紐約申請破產保護 | Bloomberg |  |  | [link](https://www.bloo) | n | [post](https://www.patreon.com/u80682909/posts/peng-bo-she-xiao-87866706) |
| 2023-08-17 | 不斷增加的警告：拜登可能因對紅色中國的綠色依賴而讓美國蒙受損失 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-duan-zeng-jia-87848780) |
| 2023-08-17 | 鷹派的夏天 |  |  |  | [link](https://seymourhe) | n | [post](https://www.patreon.com/u80682909/posts/ying-pai-de-xia-87837040) |
| 2023-08-17 | 拜登的團隊想要來一場革命 |  |  |  | [link](https://www.washingtonpost.com/opinions/202) | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-de-tuan-87835417) |
| 2023-08-16 | 奧巴馬因素：大衛·薩穆爾斯與大衛·加羅的對話 |  |  |  | [link](https://www.tabletmag.com/sections/arts) | n | [post](https://www.patreon.com/u80682909/posts/ao-ba-ma-yin-su-87816121) |
| 2023-08-16 | 必讀文章：奧巴馬因素 |  |  | 原文鏈接：https://www.tabletmag.com/contributors/david-samuels | [link](https://www.tabletmag.com/contributors/david-samuels) | y | [post](https://www.patreon.com/u80682909/posts/bi-du-wen-zhang-87814081) |
| 2023-08-16 | 去美元化的真實代價 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qu-mei-yuan-hua-87812360) |
| 2023-08-16 | 深入聆聽《列治文以北的富人》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shen-ru-ling-lie-87796455) |
| 2023-08-16 | 2023-08-16 中共反間諜法，顧頭不顧尾 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-08-16-zhong-87789011) |
| 2023-08-16 | Aldous Huxley 著：《美麗新世界》國語版 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/aldous-huxley-li-87731622) |
| 2023-08-16 | 拜登收款「超過5,000萬美元」 |  |  |  | [link](https://dailycaller.com/2023/08/14/nor) | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-shou-5-87781655) |
| 2023-08-16 | 現在到了禁止電動車的時候嗎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xian-zai-dao-jin-87781322) |
| 2023-08-15 | Aldous Huxley 著：《美麗新世界》十三至十八章（完） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/aldous-huxley-li-87731434) |
| 2023-08-15 | 英國經濟的緩慢衰退 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-jing-ji-87758060) |
| 2023-08-15 | 拜登之外民主黨裏還有誰能去競選總統？ |  |  |  | [link](https://www.th) | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-zhi-wai-87755522) |
| 2023-08-15 | 中東再次成為西亞 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-dong-zai-87731270) |
| 2023-08-15 | 拜登對烏克蘭缺乏戰略可能將川普重新送回白宮 |  |  |  | [link](https://thehill.com/opinion/campa) | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-dui-wu-87729800) |
| 2023-08-15 | 誰會入獄，拜登還是川普？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shui-hui-ru-yu-87728286) |
| 2023-08-15 | 佐治亞州起訴川普及其18名盟友，指控干涉選舉案件 — 前總統的第四項刑事起訴 |  |  |  | [link](https://www.cbsnews.com/news/trump-charges-fulton-count) | n | [post](https://www.patreon.com/u80682909/posts/zuo-zhi-ya-zhou-87727855) |
| 2023-08-14 | 美國自殺率去年創歷史新高 |  |  |  | [link](https://apn) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zi-sha-87709087) |
| 2023-08-14 | Aldous Huxley 著：《美麗新世界》七至十二章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/aldous-huxley-li-87708520) |
| 2023-08-14 | 《日本經濟新聞》：外國對華投資降至有史以來最低水平 | Nikkei |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ri-ben-jing-ji-87690033) |
| 2023-08-14 | 2023-08-14 習近平是否有能力將中國經濟拉出困境？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-08-14-xi-li-87683537) |
| 2023-08-14 | 香港知名民主派活動人士部分獲得撤銷2019年抗議案件的定罪 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xiang-gang-zhi-87676371) |
| 2023-08-14 | 司法正義的缺席：對唐納德·川普的迫害 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/si-fa-zheng-yi-87675395) |
| 2023-08-14 | 喬·拜登在與真相賽跑 |  |  |  | [link](https://amgrea) | n | [post](https://www.patreon.com/u80682909/posts/qiao-bai-deng-yu-87674183) |
| 2023-08-13 | Aldous Huxley 著：《美麗新世界》一至六章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/aldous-huxley-li-87648955) |
| 2023-08-13 | 2023-08-13 袁弓夷是否會控告滙豐？中國經濟危機 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-08-13-yuan-87631101) |
| 2023-08-13 | 美國推動沙特-以色列協議與中國有直接關係 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-tui-dong-87625220) |
| 2023-08-12 | 維維克·拉馬斯瓦米迅速崛起的謎團 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-wei-ke-la-ma-87610241) |
| 2023-08-12 | “誰丟掉了烏克蘭”—— 重寫歷史的努力正在實時進行 |  |  |  | [link](https://www.theamericanconser) | n | [post](https://www.patreon.com/u80682909/posts/shui-diu-diao-wu-87609968) |
| 2023-08-12 | 前國會警察局長揭露七項爆炸性內容，瓦解了民主黨關於1月6日事件的論述 |  |  |  | [link](https://thefederalist.com/2023/08/11/7-revelati) | n | [post](https://www.patreon.com/u80682909/posts/qian-guo-hui-cha-87595172) |
| 2023-08-12 | 維吉尼亞州的共和黨是否在復興？ |  |  |  | [link](https://www.wsj.com/articles/republican-gop-virginia-) | n | [post](https://www.patreon.com/u80682909/posts/wei-ji-ni-ya-de-87594024) |
| 2023-08-11 | 亨特的新特別檢察官也需要被調查 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-de-xin-87569126) |
| 2023-08-11 | CBS新聞：加蘭任命大衛·韋斯特監督亨特·拜登調查 | CBS |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cbsxin-wen-jia-87568727) |
| 2023-08-11 | 拜登禁止美國某些科技投資於中國大陸和香港 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-jin-zhi-87534441) |
| 2023-08-11 | 《經濟學人》文章：拜登的中國戰略不可行 | Economist |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-ji-xue-ren-87533472) |
| 2023-08-10 | 一月六日聯邦調查局的綫人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-yue-liu-ri-ju-87515575) |
| 2023-08-10 | 塔克·卡爾森采訪一月六日國會警察負責人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-87514051) |
| 2023-08-10 | 技術統治的國家形式：中國與西方的共同命運 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ji-shu-tong-zhi-87490881) |
| 2023-08-10 | 英國《衛報》：中國不再是世界增長的引擎 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-wei-bao-87488886) |
| 2023-08-10 | 是醜聞還是微不足道的小事？ |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/08/10/from_scandal_to_no) | n | [post](https://www.patreon.com/u80682909/posts/shi-chou-wen-shi-87486242) |
| 2023-08-09 | 俄烏戰爭的迷霧 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/e-wu-zhan-zheng-87463625) |
| 2023-08-09 | 銀行記錄顯示：拜登家族從外國獲得至少兩千萬美元 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yin-xing-ji-lu-87461661) |
| 2023-08-09 | 美國現在是一個僵屍國家 |  |  |  | [link](https://unherd.com/2023/08/america-is-now-a-zombie-state/) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-xian-zai-87428601) |
| 2023-08-08 | 間諜活動的新走向 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jian-die-huo-de-87411674) |
| 2023-08-08 | 非常值得一讀的文章：美國需要一場反革命運動 |  |  |  | [link](https://www.city-journal.org/article/bring-on-the-counterrevolution) | n | [post](https://www.patreon.com/u80682909/posts/fei-chang-zhi-de-87384181) |
| 2023-08-08 | 哈佛法學教授德肖維茨：華盛頓無法產生公正審判川普的陪審團 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-fo-fa-xue-de-87374575) |
| 2023-08-07 | 《華爾街日報》：美國房地產的避風港變得危險，大約1兆美元即將到期 | WSJ |  |  | [link](https://www.wsj.com/articles/a-real-estate-haven-turns-perilous-with-roughly-1-trillion-coming) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-di-87357125) |
| 2023-08-07 | 安東尼·福奇的欺騙行為 |  |  |  | [link](https://www.thefp.c) | n | [post](https://www.patreon.com/u80682909/posts/dong-ni-fu-qi-de-87355572) |
| 2023-08-07 | 2023-08-07 解釋香港議會的組織 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-08-07-jie-87328593) |
| 2023-08-07 | 美國的再造 |  |  |  | [link](https://amgreatness.com/2023/08/07/t) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-zai-87325017) |
| 2023-08-06 | 警惕台灣選舉出現危機 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jing-ti-tai-wan-87299556) |
| 2023-08-06 | 哈耶克：通向奴役之路，第十三至第十五章，結論與導言 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-ye-ke-tong-nu-87137770) |
| 2023-08-06 | 《華爾街日報》報道袁弓夷家人被恐嚇 | WSJ |  |  | [link](https://www.wsj.com/articles/police-pursuit-of-u-s-based-activist-embroils-family-in-hong-kong-31ae1248) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-yi-87280508) |
| 2023-08-06 | 為何中國對烏克蘭戰爭的發展至關重要 |  |  |  | [link](https://www.msn.com/en-us/new) | n | [post](https://www.patreon.com/u80682909/posts/wei-he-zhong-guo-87277371) |
| 2023-08-06 | 連謊言也是受保護的言論：新的川普起訴破壞了第一修正案 |  |  |  | [link](https://thehill.com/opinion/criminal-justice/4137650-even-lies-are-protect) | n | [post](https://www.patreon.com/u80682909/posts/lian-huang-yan-87274485) |
| 2023-08-05 | 雇傭軍的興起 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gu-yong-jun-de-87256054) |
| 2023-08-05 | 美國人厭倦了向烏克蘭送錢 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-ren-yan-87255719) |
| 2023-08-05 | 教育：如何摧毀和重新征服 |  |  |  | [link](https://tomkling) | n | [post](https://www.patreon.com/u80682909/posts/jiao-yu-ru-he-he-87232631) |
| 2023-08-05 | 民主黨總統競爭參選人羅伯特·肯尼迪發文：如何復興美國的中產階級 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-can-87230599) |
| 2023-08-04 | 哈耶克：通向奴役之路，第十至第十二章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-ye-ke-tong-nu-87137591) |
| 2023-08-04 | 中國最新的問題：人們不想去 |  |  |  | [link](https://w) | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-zui-de-87190395) |
| 2023-08-04 | 2023-08-04 袁弓夷家人在香港再次遭到國安処威脅；香港議會組織新進展 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-08-04-yuan-87188364) |
| 2023-08-04 | 哈耶克：通往奴役之路 第七至第九章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-ye-ke-tong-nu-87076186) |
| 2023-08-03 | 國會監督與責任委員會公佈有關拜登腐敗案的證詞 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-jian-du-87142699) |
| 2023-08-03 | 索爾仁尼琴《古拉格群島》 (粵語) 第七部 斯大林死後, 並後記 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-87132514) |
| 2023-08-03 | 美式「審判秀」：對川普的起訴代表的是權力的遊戲，而不是為了司法的利益 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-shi-shen-pan-87130395) |
| 2023-08-03 | 假如我們才是壞人？ |  |  |  | [link](https://dnyuz.com/2023/08/02/what-if-were-the-) | n | [post](https://www.patreon.com/u80682909/posts/jia-ru-wo-men-87127010) |
| 2023-08-03 | 哈耶克：通向奴役之路，第四至第六章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-ye-ke-tong-nu-87071382) |
| 2023-08-02 | 法律指控是川普的火箭燃料 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fa-lu-zhi-kong-87102603) |
| 2023-08-02 | 2023-08-02 北京洪災；川普再次被起訴 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-08-02-bei-87093582) |
| 2023-08-02 | 索爾仁尼琴《古拉格群島》 (粵語) 第六部 流放 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-87072871) |
| 2023-08-02 | 自由亞洲電臺報道：香港年輕選民登記斷崖式下跌 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zi-you-ya-zhou-87070078) |
| 2023-08-02 | 民調：如果拜登受賄，大多數人表示他必須下台。 |  |  |  | [link](https://issu) | n | [post](https://www.patreon.com/u80682909/posts/min-diao-ru-guo-87068846) |
| 2023-08-02 | 哈耶克：通往奴役之路 1-3 章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ha-ye-ke-tong-nu-87067875) |
| 2023-08-02 | 川普總統在《新聞周刊》發表文章 |  |  |  | [link](https://www.newsweek.com/donald-trump-real-victim-russiagate-hoax-wasnt-me-it-was-american-people-opinio) | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zong-fa-87066800) |
| 2023-08-01 | 特朗普因1月6日事件被起訴 |  |  |  | [link](https://thehill.com/) | n | [post](https://www.patreon.com/u80682909/posts/te-lang-pu-yin-87046679) |
| 2023-08-01 | 索爾仁尼琴《古拉格群島》 (粵語) 第五部 苦役刑 , 第7章-第12章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-87017809) |
| 2023-08-01 | 羅伯特·萊特希澤如何改變了美國貿易政策 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/luo-bo-te-lai-te-87010639) |
| 2023-08-01 | 《華爾街日報》：德文·阿奇爾的證詞引發的問題 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-de-87009548) |
| 2023-08-01 | 黑筆掩蓋的欺騙：FBI的濫權與《華盛頓郵報》的瀆職 |  |  |  | [link](https://www.realclearinvestigations.com/articles/2023/0) | n | [post](https://www.patreon.com/u80682909/posts/hei-bi-yan-gai-87008131) |
### 2023-07

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-07-31 | 亨特·拜登前商業夥伴就拜登受賄問題向國會作證 |  |  |  | [link](https://nypost.com/2023) | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-86982161) |
| 2023-07-31 | 中國從給拜登的好處中得到了什麽？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-cong-86981342) |
| 2023-07-31 | 2023-07-31 香港議會籌備進程匯報 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-31-xiang-86948355) |
| 2023-07-31 | 索爾仁尼琴《古拉格群島》 (粵語) 第五部 苦役刑 , 第1章-第6章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86944878) |
| 2023-07-31 | 全球煮沸？荒唐！ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/quan-qiu-zhu-fei-86942587) |
| 2023-07-31 | 拜登總統任期的不可持續性 |  |  |  | [link](https://amgreatness.com/) | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-zong-qi-86942090) |
| 2023-07-30 | 科技巨頭與金錢如何推動學校的“覺醒” |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ke-ji-ju-tou-yu-86912205) |
| 2023-07-30 | 司法部試圖妨礙證人去國會作證 |  |  |  | [link](https://nypost.com/20) | n | [post](https://www.patreon.com/u80682909/posts/si-fa-bu-shi-tu-86910766) |
| 2023-07-30 | 2023-07-30 人民授權才是政府的基礎；亨特·拜登案件解釋 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-30-ren-86894283) |
| 2023-07-30 | 超越國家主義思維 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chao-yue-guo-jia-86889736) |
| 2023-07-30 | 川普再次大力爭取勞工階級的選票 |  |  |  | [link](https://www.c-span.org/video/?529529-1/fmr-pres-trump-holds-rally-erie-pa) | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zai-ci-86888705) |
| 2023-07-30 | 喬·拜登帶著亨特的「甜蜜」認罪協議走向被彈劾之路 |  |  |  | [link](https://nypost.com/2023/07/29/joe-biden-walk) | n | [post](https://www.patreon.com/u80682909/posts/qiao-bai-deng-te-86888040) |
| 2023-07-29 | 索爾仁尼琴《古拉格群島》 (粵語) 第四部 靈魂與鐵絲網 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86870994) |
| 2023-07-29 | 墓碑：中國六十年代大饑荒紀實 （粵語 第十一部分，完） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mu-bei-zhong-guo-86848551) |
| 2023-07-29 | 索爾仁尼琴《古拉格群島》 (粵語) 第三部 劳动消灭营, 第21章-第22章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86850147) |
| 2023-07-29 | 多家銀行提交了超過170份對拜登家族的可疑活動報告 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/duo-jia-yin-xing-86845190) |
| 2023-07-28 | 成立香港議宣言會的法理根據：聯合國人權 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/cheng-li-xiang-86799884) |
| 2023-07-28 | 索爾仁尼琴《古拉格群島》 (粵語) 第三部 劳动消灭营, 第16章-第20章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86797519) |
| 2023-07-28 | 聯合國世界人權宣言 |  |  | 原文鏈接：https://www.un.org/zh/about-us/universal-declaration-of-human-rights | [link](https://www.un.org/zh/about-us/universal-declaration-of-human-rights) | y | [post](https://www.patreon.com/u80682909/posts/lian-he-guo-shi-86794185) |
| 2023-07-28 | 多元性、平等性和包容性（D.E.I.）計劃正在妨礙教育自由 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/duo-yuan-xing-he-86793187) |
| 2023-07-28 | 2024年總統大選的不確定因素 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-zong-da-86792605) |
| 2023-07-27 | 亨特·拜登法庭記錄曝光：承認從中國拿錢 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-86775206) |
| 2023-07-27 | 一位因言論被解雇的記者的自述 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-wei-yin-yan-86774814) |
| 2023-07-27 | 《華爾街日報》：新冠實驗室洩漏的欺騙 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-de-86739019) |
| 2023-07-27 | 白宮就亨特的商業交易改口 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-gong-jiu-te-86738445) |
| 2023-07-26 | 索爾仁尼琴《古拉格群島》 (粵語) 第三部 劳动消灭营, 第11章-第15章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86721426) |
| 2023-07-26 | 真相炸彈：從繪畫到中國金錢，白宮對亨特·拜登的說法逐漸解體 |  |  |  | [link](https://justt) | n | [post](https://www.patreon.com/u80682909/posts/zhen-xiang-zha-86717797) |
| 2023-07-26 | 亨特·拜登的認罪協議被法官否決 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-86703787) |
| 2023-07-26 | 索爾仁尼琴《古拉格群島》 (粵語) 第三部 劳动消灭营, 第6章-第10章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86689017) |
| 2023-07-26 | 拜登對特朗普不懈的法律戰或將招致反效果 |  |  |  | [link](https://tippinsights.com/bidens-relentless-lawfare-again) | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-dui-te-86687240) |
| 2023-07-26 | 媒體巨頭CNN權鬥内幕 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ti-ju-tou-mu-86686565) |
| 2023-07-25 | 美國流行文化的啟示錄 |  |  |  | [link](https://unherd.com/2023/07/) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-liu-xing-86669628) |
| 2023-07-25 | 索爾仁尼琴《古拉格群島》 (粵語) 第三部 勞動消滅營, 第1章-第5章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86644419) |
| 2023-07-25 | 中国萎缩、印度登顶：人口结构大洗牌将如何重塑世界 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-wei-du-86635393) |
| 2023-07-25 | 《1735 計劃：導言》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/1735-ji-hua-dao-86635208) |
| 2023-07-25 | 「抓川普」騷操作 |  |  |  | [link](https://thespectator.com/topic/operation-get-trump/) | n | [post](https://www.patreon.com/u80682909/posts/zhua-chuan-pu-86634223) |
| 2023-07-25 | 亨特·拜登的畫賣給誰 |  |  |  | [link](https://www.theguardian.com/commentisfree/2023/jul/24/the-pentagon-doesnt-need-886bn) | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-86616774) |
| 2023-07-25 | 五角大廈不需要 8860 億美元。我反對這個浪費龐大的國防預算。 |  |  |  | [link](https://www.theguardian.com/commentisfree/2) | n | [post](https://www.patreon.com/u80682909/posts/wu-jiao-da-sha-86616412) |
| 2023-07-24 | 亨特·拜登和“深層政府” |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-86600045) |
| 2023-07-24 | 英國《衛報》報道：袁弓夷在香港的家人被拘留 |  |  |  | [link](https://www.theguardian.com/world/2023/jul/24/daughter-hong-kong-activist-elmer-yuen-detained-national-security-police) | y | [post](https://www.patreon.com/u80682909/posts/ying-guo-wei-bao-86585323) |
| 2023-07-24 | 索爾仁尼琴《古拉格群島》 (粵語) 第二部 永恒的運動第1章-第4章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86581832) |
| 2023-07-24 | 美國教育的失敗：象牙塔的倒塌 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-jiao-yu-86576423) |
| 2023-07-24 | 《紐約郵報》關於拜登受賄案的最新報道 | NY Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-86576011) |
| 2023-07-23 | 中國在阿富汗的影響力 |  |  |  | [link](https://www.hudso) | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-zai-fu-86557282) |
| 2023-07-23 | 奧本海默：電影背後的人物 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ao-ben-hai-mo-de-86556746) |
| 2023-07-23 | 索爾仁尼琴《古拉格群島》 (粵語) 第一部監獄工業 第12章 監禁 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86542013) |
| 2023-07-23 | 索爾仁尼琴《古拉格群島》（粵語）第一部監獄工業 第11章 處以「最高措施」 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86540850) |
| 2023-07-23 | 索爾仁尼琴《古拉格群島》(粵語）第一部監獄工業 第10章 法律成熟了 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86540769) |
| 2023-07-23 | 索爾仁尼琴《古拉格群島》（粵語）第一部監獄工業 第9章 法律在壯大 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86540706) |
| 2023-07-23 | 2023-07-23 打破信息封鎖 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-23-da-po-86532399) |
| 2023-07-23 | 氣候變化的女巫審判——質疑氣候變化現在成為最極端的異端行為。 |  |  |  | [link](https://w) | n | [post](https://www.patreon.com/u80682909/posts/qi-hou-bian-hua-86528493) |
| 2023-07-23 | 精英階層對財富的戰爭 |  |  |  | [link](https://thespectator.com/topic/war-wealt) | n | [post](https://www.patreon.com/u80682909/posts/jing-ying-jie-fu-86527419) |
| 2023-07-22 | 外交政策不應考慮CEO們的意見，因爲依賴中國的CEO是人質。 | Foreign Policy |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-jiao-zheng-86513190) |
| 2023-07-22 | 「棘手問題」：紐約時報覺得「錯誤訊息」不見得要受到言論保護 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ji-shou-wen-ti-86489640) |
| 2023-07-22 | 全球主義的失敗 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/quan-qiu-zhu-yi-86485924) |
| 2023-07-22 | 索爾仁尼琴《古拉格群島》（粵語）第一部監獄工業, 第8章: 繈褓中的法律 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86483507) |
| 2023-07-21 | 2023-07-21 國安法何去何從 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-21-guo-86442596) |
| 2023-07-21 | 索爾仁尼琴《古拉格群島》（粵語）第一部監獄工業, 第7章: 在機器間 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86437502) |
| 2023-07-21 | 秘密錄音和被迫支付：來自FBI線人備忘錄的拜登-布里斯馬（Burisma）十大轟動新聞 |  |  | 原文鏈接：https://justthenews.com/politics-policy/top-10-biden-burisma-bombshells-fbi-source-doc | [link](https://justthenews.com/politics-policy/top-10-biden-burisma-bombshells-fbi-source-doc) | y | [post](https://www.patreon.com/u80682909/posts/mi-mi-lu-yin-he-86436982) |
| 2023-07-21 | 索爾仁尼琴《古拉格群島》（粵語）第一部監獄工業, 第6章: 那個春天 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86436975) |
| 2023-07-21 | 關於拜登1000萬美元的烏克蘭賄賂計劃的材料足以支持彈劾總統 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guan-yu-bai-deng-86436254) |
| 2023-07-21 | 聯邦調查局已經失去公眾的信任 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lian-bang-diao-86435803) |
| 2023-07-20 | 人性的哀悼：人工智能如何融入日益抬頭的反人類主義 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ren-xing-de-ai-86410936) |
| 2023-07-20 | 稅務局舉報人表示，在為期五年對亨特·拜登的調查中他感到受干預 |  |  |  | [link](https://www.cbsnews.com/news/hunter-biden-irs-whistleb) | n | [post](https://www.patreon.com/u80682909/posts/shui-wu-ju-ju-qi-86409737) |
| 2023-07-19 | 2024年選舉競選活動的混亂 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-xuan-ju-86354192) |
| 2023-07-19 | 索爾仁尼琴《古拉格群島》（粵語）第一部監獄工業, 第5章最初的監室一最初的愛 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86340386) |
| 2023-07-19 | 美國的「觉醒」军队使我们陷入了极度缺乏准备的危险境地 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-jue-86331806) |
| 2023-07-19 | 與中國的美元外交是一條死路 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yu-zhong-guo-de-86330917) |
| 2023-07-18 | 亨利·亞當斯和教育危機 ： 著名歷史學家如何預見我們的文明困境 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-li-ya-dang-86313347) |
| 2023-07-18 | 川普聲明：司法部要以與一月六日有關的罪名起訴他 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-sheng-86312206) |
| 2023-07-18 | 「無黨派」對於主要政黨來說是一種威脅，他們的攻擊正證明這一點 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wu-dang-pai-dui-86312090) |
| 2023-07-18 | 國語版：喬治·奧威爾的《動物莊園》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-ban-qiao-85995842) |
| 2023-07-18 | 喬治·奧威爾《動物莊園》粤语版 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-zhi-ao-wei-85995273) |
| 2023-07-18 | 索爾仁尼琴《古拉格群島》（粤语）第一部監獄工業 , 第4章:藍滾邊 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86287827) |
| 2023-07-18 | 殺死資本主義的新型大公司 |  |  |  | [link](https://t) | n | [post](https://www.patreon.com/u80682909/posts/sha-si-zi-ben-yi-86279408) |
| 2023-07-18 | 美國都市困境：家庭消失，學校縮小 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-du-shi-86278653) |
| 2023-07-18 | 第三方候選人真的能夠阻撓拜登嗎？ |  |  |  | [link](https://www.vox.com/2024-ele) | n | [post](https://www.patreon.com/u80682909/posts/di-san-fang-hou-86278231) |
| 2023-07-17 | 如何在iPad或者iPhone上查找本網頁的分類 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ru-he-zai-zhe-ye-86259718) |
| 2023-07-17 | 加拿大試圖吸引厭倦美國移民系統的美國H-1B簽證持有者 |  |  |  | [link](https://www.wsj.com/articles/canada-woos-american-h-1b-visa-hol) | n | [post](https://www.patreon.com/u80682909/posts/jia-na-da-shi-tu-86244353) |
| 2023-07-17 | 2023-07-17 誰下令懸賞八人？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-17-shui-86230789) |
| 2023-07-17 | 不斷攀升的死亡人數能够改變烏克蘭的想法嗎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bu-duan-pan-de-86223989) |
| 2023-07-17 | 我們是否忘記了俄羅斯的戰爭方式？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-shi-fou-e-86223353) |
| 2023-07-17 | 索爾仁尼琴《古拉格群島》（粵語）第一部監獄工業  第3章 侦查 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86221492) |
| 2023-07-16 | 索爾仁尼琴《古拉格群島》（粵語）第一部監獄工業 第2章: 我國下水管道的歷史 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86157334) |
| 2023-07-16 | 2023-07-16 中國社會危機；六四學生領袖與香港占中青年 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-16-zhong-86180453) |
| 2023-07-16 | 中國的“四不”青年：不戀愛、不結婚、不買樓、不生子 |  |  | 原文鏈接：https://asiatimes.com/2023/07/youths-desperate-four-no-attitude-worries-china/ | [link](https://asiatimes.com/2023/07/youths-desperate-four-no-attitude-worries-china/) | y | [post](https://www.patreon.com/u80682909/posts/zhong-guo-de-si-86176039) |
| 2023-07-16 | CNN：美國氣候特使克里對北京進行象徵性的訪問 | CNN |  |  | [link](https://www.cnn.com/2023/07/15/china/us-china-kerry-beijing-cl) | n | [post](https://www.patreon.com/u80682909/posts/cnn-mei-guo-qi-86175447) |
| 2023-07-16 | 2024年選舉中金錢競賽的五個要點 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-xuan-ju-86174629) |
| 2023-07-15 | 中國“帝師”王滬寧 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-di-shi-86155478) |
| 2023-07-15 | 2024美國總統大選分析：第三黨 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024mei-guo-zong-86133764) |
| 2023-07-14 | 張崑陽：中國外交政策的令人擔憂演變 |  |  |  | [link](https://www.aspistrategist.org.au/the-dis) | n | [post](https://www.patreon.com/u80682909/posts/zhang-kun-yang-86119716) |
| 2023-07-14 | 2023-07-14 中國失業問題嚴峻 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-14-zhong-86093140) |
| 2023-07-14 | 民主黨內部的左翼與中間派 |  |  |  | [link](https://www.liberalpatriot.com) | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-nei-86085704) |
| 2023-07-14 | 華爾街日報：塔克·卡爾森創辦新媒體公司 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ta-86085272) |
| 2023-07-13 | 索爾仁尼琴《古拉格群島》（粵語）第一部監獄工業, 第1章 逮捕 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/suo-er-ren-ni-gu-86044461) |
| 2023-07-13 | 在黨派政治鬥爭之中，揭露了關於新冠病毒起源的文章 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-dang-pai-zhi-86034324) |
| 2023-07-13 | 國會共和黨人對壘FBI的肥皂劇 |  |  |  | [link](https://www.washingtonexaminer.co) | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-gong-he-86033322) |
| 2023-07-12 | 我的性別焦慮研究遭到審查，但我不會退縮。 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-de-xing-bie-86013110) |
| 2023-07-12 | 美聯社報道：美國中小學生學業持續走低 | AP |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-lian-she-bao-86012513) |
| 2023-07-12 | Arthur Koestler 《中午的黑暗》第四章（粵語）：語法虛構 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/arthur-koestler-85908191) |
| 2023-07-12 | 2023-07-12 爲什麽香港目前的議會是偽議會 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-12-wei-85985802) |
| 2023-07-12 | 好萊塢如何自我毀滅 |  |  |  | [link](https://sashastone.substack.com/p/) | n | [post](https://www.patreon.com/u80682909/posts/hao-lai-wu-ru-he-85982112) |
| 2023-07-12 | 中立的神話：各國將不得不在美國和中國之間作出選擇 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-li-de-shen-85979780) |
| 2023-07-12 | 國會中國委員會呼籲美國職棒大聯盟和美國企業停止對中國强迫勞動行為的補貼 |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/07/12/china_commission_t) | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-zhong-hu-85979165) |
| 2023-07-11 | Arthur Koestler 《中午的黑暗》第三章（粵語）：第三次提審 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/arthur-koestler-85907802) |
| 2023-07-11 | Arthur Koestler《中午的黑暗》（國語）第二章：第二次提審 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/arthur-koestler-85907329) |
| 2023-07-11 | Arthur Koestler 中午的黑暗第二章（粵語）：第二次提審 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/arthur-koestler-85907144) |
| 2023-07-11 | 药房中的凶杀案 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yao-fang-zhong-85956921) |
| 2023-07-11 | 拜登政府的氣候政策削弱美國對中國的競爭力 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-zheng-85956499) |
| 2023-07-11 | 《紐約郵報》：“失踪”的拜登腐敗證人盧夫特博士（Dr. Gal Luft,）面臨聯邦指控 | NY Post |  |  | [link](https://nypost.com/2023/07/10/missing-biden-corruptio) | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-85927283) |
| 2023-07-11 | 北約峰會五件大事 |  |  |  | [link](https://www.msn.com/e) | n | [post](https://www.patreon.com/u80682909/posts/bei-yue-feng-hui-85926586) |
| 2023-07-10 | Arthur Koestler《中午的黑暗》（國語）第一章：第一次提審 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/arthur-koestler-85901463) |
| 2023-07-10 | 亞裔美國人會退出民主黨嗎？ |  |  |  | [link](https://www.libe) | n | [post](https://www.patreon.com/u80682909/posts/ya-yi-mei-guo-ma-85894742) |
| 2023-07-10 | 《紐約時報》：中國是如何深陷債務困境的 | NYT |  |  | [link](https://cn.nytimes.com/chin) | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-85894081) |
| 2023-07-10 | 2023-07-10 美國福利社會問題；香港人來美生存 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-10-mei-85877882) |
| 2023-07-10 | 為什麼烏克蘭對於加入北約的要求對西方來說是一個如此深遠的困境 |  |  |  | [link](https://www.cnn.com/2023/07/10/politi) | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-wu-ke-85871273) |
| 2023-07-10 | 2023年荷蘭小姐由一名男子奪冠 |  |  |  | [link](https://ho) | n | [post](https://www.patreon.com/u80682909/posts/2023nian-he-lan-85870504) |
| 2023-07-09 | Never-Trumper：希望川普很快遭遇他的滑鐵盧 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/never-trumper-xi-85843693) |
| 2023-07-09 | 羅伯特·亨尼基（Robert Henneke）評論：疫苗辯論揭示出美國人渴望文明討論 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/luo-bo-te-heng-85849187) |
| 2023-07-09 | 犯罪與民主黨的再度審視：民主黨困境的根本原因 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fan-zui-yu-min-85848146) |
| 2023-07-09 | 拜登什麼時候退出選舉是最佳時機？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-shi-mo-85842517) |
| 2023-07-09 | 美國軍事招募危機：即使是退伍軍人也不希望自己的孩子加入 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-jun-shi-85830464) |
| 2023-07-09 | 2023-07-09 中國大抓間諜；耶倫訪華放軟身段 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-09-zhong-85827184) |
| 2023-07-09 | 《紐約時報》關於凱盛融英被指進行間諜活動的報道 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-85823913) |
| 2023-07-09 | 結束拜登在白宮不穩定的統治的發展路綫圖 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jie-shu-bai-deng-85822817) |
| 2023-07-09 | 耶倫訪華：四天裏見了誰談了什麼沒談什麼？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ye-lun-fang-hua-85821128) |
| 2023-07-08 | 最熱的兩天？千萬別相信！ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-re-de-liang-85803936) |
| 2023-07-08 | 一種經濟理論的死亡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yi-zhong-jing-ji-85803704) |
| 2023-07-08 | 集束炸彈是否會改變烏克蘭的戰局？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ji-shu-zha-dan-85802793) |
| 2023-07-08 | 荷蘭聯合政府因移民問題而瓦解 |  |  |  | [link](https://www.politico.eu/article/dutch-government-pm-mark-rutte-in-crisis-over-asylum-meas) | n | [post](https://www.patreon.com/u80682909/posts/he-lan-lian-he-85802285) |
| 2023-07-08 | 《紐約郵報》社論：媒體的沉默 | NY Post |  |  | [link](https://nypost.com/2023/07/06/media-silence-on-gal-lufts-biden-revelati) | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-85781496) |
| 2023-07-08 | 調查報告：黑石集團如何控制美國房地產？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/diao-cha-bao-gao-85781085) |
| 2023-07-08 | 民主黨人觀點：拜登的年齡是他的財富 |  |  |  | [link](https://www.salon.com/2023/07/07/joe-biden-quiet-success-goes-much-further-than-bidenomics/) | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-ren-85780412) |
| 2023-07-07 | 人事即權力：為何中國在聯合國中取得成功 |  |  |  | [link](https://www.heritage.org/global-politics/commen) | n | [post](https://www.patreon.com/u80682909/posts/ren-shi-ji-quan-85752940) |
| 2023-07-07 | 北約、中國、維爾紐斯峰會 |  |  |  | [link](https://) | n | [post](https://www.patreon.com/u80682909/posts/bei-yue-zhong-er-85752445) |
| 2023-07-07 | 2023-07-07 高盛唱衰中國銀行；回答香港議會問題 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-07-gao-85736315) |
| 2023-07-07 | 路透社：中國無法打破高盛報告中指出的三元悖論（不可能的三角） | Reuters |  |  | [link](https://www.reute) | n | [post](https://www.patreon.com/u80682909/posts/lu-tou-she-zhong-85731996) |
| 2023-07-07 | 英國每日郵報：拜登將向烏克蘭發送數千枚集束炸彈 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-mei-ri-85730870) |
| 2023-07-07 | CNN：四個使珍妮特·耶倫更難修復中美關係的因素 | CNN |  |  | [link](https://www.cnn.com/2023/07/06/economy/us-china-j) | n | [post](https://www.patreon.com/u80682909/posts/cnn-si-ge-shi-ni-85730144) |
| 2023-07-07 | 《華爾街日報》：亨特·拜登的抹黑策略 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-te-85729528) |
| 2023-07-07 | 為什麼歐洲發生暴亂？ |  |  |  | [link](https://12ft.io/) | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-ou-fa-85729099) |
| 2023-07-06 | 全球化浪潮下的傑克遜革命：2016年美國大選的思考 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/quan-qiu-hua-xia-85710911) |
| 2023-07-06 | 川普的群衆基礎 |  |  |  | [link](https://41jellis.medi) | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-de-qun-85710363) |
| 2023-07-06 | 喬治.奧威爾著《1984》（粵語音頻） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-zhi-ao-wei-85708136) |
| 2023-07-06 | 迄今為止的共和黨内大選競爭形勢 |  |  |  | [link](https://www.washingtonexaminer.com/opinion/t) | n | [post](https://www.patreon.com/u80682909/posts/qi-jin-wei-zhi-85676639) |
| 2023-07-05 | 穆勒的《論自由》—— 國語版 |  |  |  | [link](https://www.99csw.com/book/1581/index.htm) | n | [post](https://www.patreon.com/u80682909/posts/mu-le-de-lun-zi-85659476) |
| 2023-07-05 | 穆勒的《論自由》—— 粵語版 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mu-le-de-lun-zi-85657969) |
| 2023-07-05 | 美國公民身份：信念與血緣之間的平衡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-gong-min-85657699) |
| 2023-07-05 | 美國警方無法找到白宮古柯鹼的嫌疑人 |  |  |  | [link](https://www.politico.com/news/2023/07/05/white-house-cocaine-culprit-unlikely-t) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-jing-wu-85652363) |
| 2023-07-05 | 越南和美國是否朝著戰略夥伴關係邁進？ |  |  |  | [link](https://nationalinterest.org/) | n | [post](https://www.patreon.com/u80682909/posts/yue-nan-he-mei-85647835) |
| 2023-07-05 | 2023-07-05 耶倫訪華要達到什麽目的？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-05-ye-da-85628644) |
| 2023-07-05 | 耶倫中國行：五大關鍵問題 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ye-lun-zhong-guo-85622690) |
| 2023-07-05 | 2024年競選的五大資訊 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-jing-de-85621949) |
| 2023-07-04 | 參議院排名：最有可能翻轉的五個席位 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/can-yi-yuan-pai-85573001) |
| 2023-07-04 | 獨立日，我們慶祝什麽 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/du-li-ri-wo-men-85594105) |
| 2023-07-04 | 美國聯邦法官裁決拜登政府違憲 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-lian-fa-85593204) |
| 2023-07-04 | 論美國的愛國主義 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lun-mei-guo-de-85570893) |
| 2023-07-04 | 當法國燃燒時，極右派崛起 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dang-fa-guo-ran-85569006) |
| 2023-07-04 | 袁弓夷公開聲明 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-kai-85568441) |
| 2023-07-03 | 星條旗仍然飄揚 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xing-tiao-qi-ran-85550392) |
| 2023-07-03 | 文化存亡之戰 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wen-hua-cun-wang-85546277) |
| 2023-07-03 | 路透社：美國、英國、澳大利亞政府均譴責香港當局通緝民主活動人士 | Reuters |  |  | [link](https://www.reuters.com/world/china/hong-kong-police-issue-arrest-warrants-eight-activists-2023-07-03/) | y | [post](https://www.patreon.com/u80682909/posts/lu-tou-she-mei-85544716) |
| 2023-07-03 | 試聽：乔治·奥威尔著：《1984》——第一章，第 1节（上）（本节分三次录音） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/shi-ting-qiao-ao-85479532) |
| 2023-07-03 | 獨立日，美國的創立者對於中國喬·拜登會有何看法？ |  |  |  | [link](https://johnkassnews.com/on-independence-day-what-would-americas-founders-think-of-china-j) | n | [post](https://www.patreon.com/u80682909/posts/du-li-ri-mei-guo-85522125) |
| 2023-07-03 | 2023-07-02 香港警方通緝八人；中國經濟 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-07-02-xiang-85521858) |
| 2023-07-03 | BBC 報道：香港警察懸賞通緝八名香港民主人士 | BBC |  |  | [link](https://twitter.com/Sasha_Gong/status/1675845744442441728) | y | [post](https://www.patreon.com/u80682909/posts/bbc-bao-dao-gang-85515928) |
| 2023-07-03 | 國際媒體報道香港警方通緝民主活動人士 |  |  | CNN報道：https://www.cnn.com/2023/07/03/china/hong-kong-national-security-police-bounty-intl-hnk/index.html | [link](https://www.cnn.com/2023/07/03/china/hong-kong-national-security-police-bounty-intl-hnk/index.html) | y | [post](https://www.patreon.com/u80682909/posts/guo-ji-mei-ti-qi-85514548) |
| 2023-07-02 | 思想專制比錯誤言論更具傷害性 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/si-xiang-zhuan-85496284) |
| 2023-07-02 | 香港議會選舉法草擬咨詢文件 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xiang-gang-yi-ju-85472513) |
| 2023-07-02 | 如果拜登（Biden）而不是特朗普（Trump）入獄，會發生什麼？ |  |  |  | [link](https://thehill.com/opinion/white-house/4073814-what) | n | [post](https://www.patreon.com/u80682909/posts/ru-guo-bai-deng-85464444) |
| 2023-07-02 | ABC報道法國騷亂 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/abcbao-dao-fa-85463959) |
| 2023-07-01 | 《新聞周刊》評論：瓦格納集團的「政變」是普京所策劃，而西方則上當了 | Newsweek |  |  | [link](https://www.newsweek.com/wagner-coup-was-sta) | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-zhou-kan-85450912) |
| 2023-07-01 | 美國頂級外交官和將領被困在參議院的煉獄中 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-ding-ji-85448267) |
| 2023-07-01 | 為什麼今年夏天找不到地方修汽車？ |  |  |  | [link](https://www.wsj.com/articles/car-repair-shortage-service-e1e06b0f?mod=hp_lead_pos7) | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-jin-85444473) |
| 2023-07-01 | 分析 \| 美中關系：一份魯莽報告如何增加與中國爆發危機的可能性 |  |  |  | [link](https://responsiblestatecraft.org) | n | [post](https://www.patreon.com/u80682909/posts/fen-xi-mei-zhong-85429397) |
| 2023-07-01 | 英國金融時報：匯豐銀行被指在養老金爭議中支持中國 |  |  |  | [link](https://www.ft.com/content/8e29) | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-jin-shi-85417381) |
| 2023-07-01 | 英國衛報：中國已經背棄對香港的承諾 |  |  |  | [link](https://www.telegraph.co.uk/news/2023/07/01/twenty-six-years-since-t) | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-wei-bao-85415973) |
### 2023-06

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-06-30 | 最高法院支持不願為同性伴侶創建婚禮公告網站的網頁設計師 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-gao-fa-yuan-85400358) |
| 2023-06-30 | 香港國安法三周年，美國國會中國特別委員會連續發推 |  |  |  | [link](https://twitter.com/committeeonccp) | n | [post](https://www.patreon.com/u80682909/posts/xiang-gang-guo-85397161) |
| 2023-06-30 | 新時代的美臺關系（摘要） |  |  |  | [link](https://www.cfr.org/task-force-report/us-taiwan-relations-in-a-new-era) | n | [post](https://www.patreon.com/u80682909/posts/xin-shi-dai-de-85396006) |
| 2023-06-30 | 烏克蘭戰爭：前方的黑暗 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wu-ke-lan-zhan-85392789) |
| 2023-06-30 | 《紐約郵報》：平權行動對所有種族的人都是不公平的 | NY Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-85391943) |
| 2023-06-30 | 2023-06-30 美國最高法院裁決招生不得歧視 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-06-30-mei-85365421) |
| 2023-06-30 | 最高法院關於哈佛的裁決的重要性 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-gao-fa-yuan-85358475) |
| 2023-06-30 | 中國：樂觀時代的終結 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-le-shi-85357545) |
| 2023-06-30 | 盧比奧參議員：後冷戰共識已經結束，接下來將是什麼？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lu-bi-ao-can-yi-85356630) |
| 2023-06-29 | 美國聯邦最高法院關於大學入學種族平權的裁決 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-lian-zui-85331954) |
| 2023-06-29 | 《華爾街日報》：最高法院判決後各方反應 | WSJ |  |  | [link](https://www.wsj.com/articles/suprem) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-fa-85324556) |
| 2023-06-29 | 突發：美國最高法院裁決大學入學不得加入種族標準 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tu-fa-mei-guo-fa-85307013) |
| 2023-06-29 | 國際社會再次譴責監禁黎智英 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-ji-she-hui-85304061) |
| 2023-06-29 | 《華爾街日報》中國間諜氣球使用了美國設備 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-qi-85302201) |
| 2023-06-29 | 直面邪惡：對抗美國核心價值的退化 |  | 金里奇 Newt Gingrich, 前衆議院共和黨議長】 當我得知紐約市年度變裝皇后遊行的一群活動人士高呼「我們要 |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhi-mian-xie-e-85301654) |
| 2023-06-28 | 最高法院明天（29日）上午將判決亞裔訴哈佛案 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zui-gao-fa-yuan-85283070) |
| 2023-06-28 | CBS新聞：國稅局吹哨人說他被阻止調查“大人物” | CBS |  |  | [link](https://www.cbsnews.com/news/hunter-biden-investigation-irs-whistleblower-gary-shapley-says-he-was-stopped-from-pursuing-leads/) | y | [post](https://www.patreon.com/u80682909/posts/cbsxin-wen-guo-85265964) |
| 2023-06-28 | 耶魯大學的意識形態回音室 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ye-lu-da-xue-de-85258287) |
| 2023-06-28 | 2023-06-28 司法部長講大話，國會議員提議彈劾 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-28-si-fa-85255248) |
| 2023-06-28 | 塔克·卡爾森：為民主進行的戰爭導致專制 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-85249943) |
| 2023-06-28 | 美國新聞業的悲哀現狀 |  |  |  | [link](https://www.re) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-xin-wen-85249410) |
| 2023-06-28 | 《華爾街日報》：應該把亨特·拜登的認罪協議丟進垃圾桶 | WSJ |  | 原文鏈接：https://www.wsj.com/articles/throw-hunters-plea-in-the-trash-irs-justice-sabotage-shapley-4ae9aef0 | [link](https://www.wsj.com/articles/throw-hunters-plea-in-the-trash-irs-justice-sabotage-shapley-4ae9aef0) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-ba-85248655) |
| 2023-06-28 | 美國貿易代表戴琪能在企業的逆流中取得勝利嗎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-mao-yi-85246803) |
| 2023-06-27 | 歐洲正在迅速向右轉 | https://www.spectator.co.uk/article/europe-is-rapidly-shifting-to-the-right |  | 原文：https://www.spectator.co.uk/article/europe-is-rapidly-shifting-to-the-right/ | [link](https://www.spectator.co.uk/article/europe-is-rapidly-shifting-to-the-right/) | y | [post](https://www.patreon.com/u80682909/posts/ou-zhou-zheng-su-85230645) |
| 2023-06-27 | 國會山報：一艘美國的鐵達尼號和一座中國的冰山 | The Hill |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-shan-bao-85230045) |
| 2023-06-27 | Daily Beast：中國富豪王健林的大起大落 | Daily Beast |  | 原文鏈接：https://archive.is/xbfVF | [link](https://archive.is/xbfVF) | y | [post](https://www.patreon.com/u80682909/posts/daily-beast-guo-85221794) |
| 2023-06-27 | 美國中學辯論隊：如何給學生洗腦 |  |  |  | [link](https://www.thefp.com/p/judges-r) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zhong-ru-85196983) |
| 2023-06-27 | 《華爾街日報》：亨特·拜登案件有新證據 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-te-85194463) |
| 2023-06-26 | 震撼克里姆林的二十四小時 |  |  |  | [link](https://www.project-s) | n | [post](https://www.patreon.com/u80682909/posts/zhen-han-ke-li-85169628) |
| 2023-06-26 | 亞洲的人口結構成長之痛 |  |  |  | [link](https://www.eastasiaforum.org/2023/06/2) | n | [post](https://www.patreon.com/u80682909/posts/ya-zhou-de-ren-85167102) |
| 2023-06-26 | 2023-06-26 美中俄各大國統統出狀況 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-06-26-mei-e-85149044) |
| 2023-06-26 | 瓦格納叛亂事件——另类分析與觀點 |  | 克裡斯·德文郡·埃利斯（Chris Devo... |  |  | n | [post](https://www.patreon.com/u80682909/posts/wa-ge-na-pan-shi-85147862) |
| 2023-06-26 | 《華盛頓郵報》專欄：普京的羞辱 | Washington Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-pu-85140649) |
| 2023-06-26 | 民主黨總統競選人肯尼迪挑戰拜登對外政策 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-ren-85139611) |
| 2023-06-25 | 美國最可能導致與北京開戰的十大中國鷹派 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zui-ke-85121590) |
| 2023-06-25 | 《紐約郵報》：特朗普在2020年的選舉失利是政府內部勾結的結果 | NY Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-85115821) |
| 2023-06-25 | 麥卡錫議長支持取消過去的國會對川普總統的彈劾 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mai-qia-xi-yi-qu-85112475) |
| 2023-06-25 | 2023-06-25 談俄國兵變 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-25-tan-e-85097483) |
| 2023-06-25 | 《紐約時報》著名記者：亨特·拜登事件會幫助美國人戒毒 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-85092917) |
| 2023-06-25 | 美聯社：普裏戈津的背景 | AP |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-lian-she-pu-85091870) |
| 2023-06-24 | 《華盛頓郵報》：美國官員擔心俄國失控 | Washington Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-e-85078247) |
| 2023-06-24 | 瓦格納的叛亂以一個不確定的協議結束 |  | 艾莉森... |  |  | n | [post](https://www.patreon.com/u80682909/posts/wa-ge-na-de-pan-85068543) |
| 2023-06-24 | 照片證實亨特·拜登威脅趙學軍時在父親家中 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhao-pian-zheng-85052072) |
| 2023-06-24 | 《紐約時報》關於俄羅斯局勢的最新報道 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-85051064) |
| 2023-06-23 | CNN報道亨特·拜登案件，主流媒體變調？ |  |  |  | [link](https://baike.baidu.hk/) | n | [post](https://www.patreon.com/u80682909/posts/cnnbao-dao-heng-85034506) |
| 2023-06-23 | 新公佈的證詞顯示，國稅局在調查亨特·拜登時做法不當 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-gong-bu-de-85029909) |
| 2023-06-23 | 美國保守主義的歷史人物 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-bao-shou-85029180) |
| 2023-06-23 | 2023-06-23 拜登說習近平是獨裁者 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-06-23-bai-85010777) |
| 2023-06-23 | 塔克·卡爾森最新視頻：羅伯特·肯尼迪在贏 |  |  |  | [link](https://twitter.com/TuckerCarlson/status/1672014260480) | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-85005794) |
| 2023-06-23 | 《華爾街日報》：亨特·拜登的認罪協議中被揭露有問題 | WSJ |  |  | [link](https://www.wsj.com/ar) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-te-85003747) |
| 2023-06-23 | 亞洲周刊發表哈佛學者文章評布林肯訪華 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ya-zhou-zhou-kan-84986661) |
| 2023-06-22 | 傑弗裡·薩克斯，精英中的叛教者 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jie-fu-li-sa-ke-84981444) |
| 2023-06-22 | 為何美國學校的公民測驗成績下降 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-he-mei-guo-84956744) |
| 2023-06-22 | 美國中學生的閱讀和數學成績暴跌 |  |  |  | [link](https://www.axios.com/2023/06/21/schools-students-reading-math) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zhong-de-84956026) |
| 2023-06-21 | 美國人對中俄關係的認識 |  |  |  | [link](https://ww) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-ren-dui-84932858) |
| 2023-06-21 | 《華盛頓郵報》：美國總統父親和努力奮鬥的兒子之間的複雜關係 | Washington Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-fu-84929284) |
| 2023-06-21 | 2023-06-21 布林肯上北京，拜登政府不脫勾 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-21-bu-fu-84921627) |
| 2023-06-21 | 格蕾塔和對工人階級的綠色戰爭 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ge-lei-ta-he-dui-84905672) |
| 2023-06-21 | 《紐約郵報》：亨特·拜登案顯示美國司法滑落 | NY Post |  |  | [link](https://nypost.com/2023/06/20/hunter-bidens-plea-deal-is-pro) | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-84904225) |
| 2023-06-20 | 塔克·卡爾森評亨特·拜登 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-84885265) |
| 2023-06-20 | 亨特·拜登同意在聯邦稅務調查中認罪 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/heng-te-bai-deng-84864454) |
| 2023-06-20 | 《華爾街日報》報道：中國在古巴計劃建立新訓練基地 | WSJ |  |  | [link](https://www.wsj.com/articles/beijing-plans-a-ne) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-gu-84859282) |
| 2023-06-20 | 《華盛頓郵報》談布林肯訪華 | Washington Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-bu-84853498) |
| 2023-06-20 | 對言論自由的全球戰爭 |  |  |  | [link](https://) | n | [post](https://www.patreon.com/u80682909/posts/dui-yan-lun-zi-84852504) |
| 2023-06-20 | 拜登主義對華政策：美國的屈辱 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-zhu-yi-84850820) |
| 2023-06-19 | 拜登巨額財產來源不明 |  |  |  | [link](https://thefederalist.com/2023/06/19/how-did-bide) | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-ju-e-bu-84831082) |
| 2023-06-19 | CBS報道：布林肯訪華的主要看點 | CBS |  |  | [link](https://www.cbsnews.com/ne) | n | [post](https://www.patreon.com/u80682909/posts/cbsbao-dao-bu-de-84827187) |
| 2023-06-19 | 烏克蘭與美國之間難以解開的死結 |  |  |  | [link](https://amgreatness.com/2023/06/1) | n | [post](https://www.patreon.com/u80682909/posts/wu-ke-lan-yu-mei-84815401) |
| 2023-06-19 | 路透社：香港新的雙幣種港幣/人民幣股票計數器是什麼？ | Reuters |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lu-tou-she-xiang-84804745) |
| 2023-06-19 | 2023-06-19 亞投行内的共產黨組織 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-19-ya-de-84804234) |
| 2023-06-19 | 《華爾街日報》：三藩市混亂的根本原因 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-de-84796572) |
| 2023-06-18 | 美國聯邦政府欠了誰的債？ |  |  |  | [link](https://www.pgpf.org/blog/2023/05/the-federal-government-has-borro) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-lian-fu-84779994) |
| 2023-06-18 | 《紐約時報》專欄：自由派小心 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-84760513) |
| 2023-06-18 | Costco 顧客購物預示美國經濟衰退？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/costco-gu-ke-gou-84759472) |
| 2023-06-18 | 2023-06-18 美國法律不平等？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-18-mei-84756331) |
| 2023-06-18 | 歐洲如何對待跨性別兒童 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ou-zhou-ru-he-er-84751653) |
| 2023-06-18 | 《紐約郵報社論》：COVID-19來自中國實驗室已經勿容置疑 | NY Post |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-84750327) |
| 2023-06-18 | 美國對政府統治共識的撕裂 |  |  |  | [link](https://amgreatness.com/2023/06/17/tearing-apart-the-governing-consensus/) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-dui-fu-84749896) |
| 2023-06-17 | 身份崇拜如何佔據了美國 |  |  |  | [link](https://) | n | [post](https://www.patreon.com/u80682909/posts/shen-fen-chong-84720536) |
| 2023-06-17 | 中國經濟的困境比任何人預想的都要嚴重 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-jing-84710551) |
| 2023-06-17 | 越戰時期的揭密者丹尼爾·埃爾斯伯格92歲去世 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-zhan-shi-qi-84709275) |
| 2023-06-17 | 對美國公立學校教育的三個大誤解 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-mei-guo-gong-84693530) |
| 2023-06-16 | 川普總統就塔克·卡爾森分析他被捕原因的視頻的聲明 |  |  |  | [link](https://twitter.com/ColumbiaBugle/status/1669760230635307010) | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zong-ta-84692456) |
| 2023-06-16 | 調查報告：美國人對藥物的依賴 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/diao-cha-bao-gao-84631094) |
| 2023-06-16 | 2023-06-16 習近平的極限思維 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-16-xi-de-84668089) |
| 2023-06-16 | 武漢病毒的最早感染者 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wu-han-bing-du-84663189) |
| 2023-06-16 | 塔克·卡爾森第四個推特視頻：獨裁者 |  |  |  | [link](https://twitter.com/TuckerCarlson/status/1669472439472988161?ref_src=twsrc%5Etfw%7Ctwcamp%5Etweetembed%7Ctwterm%5E1669472439472988161%) | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-84662642) |
| 2023-06-16 | 聯邦政府應該先起訴誰？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/lian-bang-zheng-84661952) |
| 2023-06-15 | 為什麼當今的青少年如此不快樂 |  |  | 原文鏈接：https://thespectator.com/topic/teenagers-unhappy-generations-jean-twenge-gen-z/ | [link](https://thespectator.com/topic/teenagers-unhappy-generations-jean-twenge-gen-z/) | y | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-dang-84610852) |
| 2023-06-15 | Tucker Carlson 對新聞業的革命性影響 |  |  | 原文鏈接：https://thespectator.com/topic/tucker-carlson-interview-fox-news-cable-twitter/ | [link](https://thespectator.com/topic/tucker-carlson-interview-fox-news-cable-twitter/) | y | [post](https://www.patreon.com/u80682909/posts/tucker-carlson-84609896) |
| 2023-06-15 | 《華爾街日報》報道：美國最大的工會將提早宣佈支持拜登 | WSJ |  |  | [link](https://www.wsj.com/articles/afl-ci) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-da-84609314) |
| 2023-06-14 | 奴隸賠償？加州的壞主意開始流行 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/nu-li-pei-chang-84574973) |
| 2023-06-14 | 2023-06-14 東升西降？中國科技股大跌 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-14-dong-84565702) |
| 2023-06-14 | 川普的起訴與我們對機構失去信心的崩潰 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-de-qi-84560528) |
| 2023-06-14 | 《華爾街日報》評論：川普的文件和克林頓的襪子抽屜 | WSJ |  |  | [link](https://www.wsj.com/articles/clintons-sock-drawer-and-trumps-indictment-documents-pra-personal-files-13986b28?mod=opinion_lead_pos5) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-pu-84559158) |
| 2023-06-14 | Tucker Carlson 第三期節目 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tucker-carlson-84556012) |
| 2023-06-13 | 對川普的戰爭仍在繼續 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dui-chuan-pu-de-84505235) |
| 2023-06-12 | 英國《星期日泰晤士報》就Covid起源的長篇報道（一） |  |  |  | [link](https://archive.is/2023.06.10-172049/https://www.thetimes.co.uk/article/inside-wuhan-lab-covid-pandemic-china-america-qhjwwwvm0) | y | [post](https://www.patreon.com/u80682909/posts/ying-guo-xing-qi-84489763) |
| 2023-06-12 | 推薦蘭德公司的報告：大國戰爭的後果 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tui-jian-lan-de-84460064) |
| 2023-06-12 | 2023-06-12 泰晤士報：武漢病毒是生化武器 | The Times |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-12-tai-84458876) |
| 2023-06-12 | 美國在亞太地區的海軍力量 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-zai-ya-84452066) |
| 2023-06-12 | 拜登對FBI受賄指控一笑置之，然而證據對他和亨特的指控日益增加 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-dui-hui-84450752) |
| 2023-06-11 | 回答觀衆問題：我推薦的自媒體和網頁 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hui-da-guan-wen-84434256) |
| 2023-06-11 | 2023-06-11 拜登貪腐醜聞 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-11-bai-84408602) |
| 2023-06-11 | 缺乏正義：對唐納德·川普的聯邦案件 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/que-fa-zheng-yi-84402579) |
| 2023-06-11 | 川普總統在喬治亞的講話 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zong-ya-84401810) |
| 2023-06-10 | 在拜登賄賂醜聞傳出後幾小時，美國司法部對2020總統大選發起針對川普的戰爭 |  |  |  | [link](https://thefederalist.com/202) | n | [post](https://www.patreon.com/u80682909/posts/zai-bai-deng-hui-84363641) |
| 2023-06-09 | 2023-06-09 川普被起訴，美國是否處於分裂邊緣？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-09-chuan-84321468) |
| 2023-06-09 | 中國批評者要求布林肯：取消邀請香港出席APEC |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/06/09/china_critics_to_blinken_disinvite_hong_kong_from_apec_149335.html) | y | [post](https://www.patreon.com/u80682909/posts/zhong-guo-pi-zhe-84315126) |
| 2023-06-09 | FBI被迫向國會展示文件，顯示拜登可能接受外國賄賂 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fbibei-po-xiang-84314606) |
| 2023-06-08 | 塔克·卡爾森推特視頻第二集 |  |  |  | [link](https://twitter.com/TuckerCarl) | n | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-84293454) |
| 2023-06-08 | 通俄门大事记：如何从传闻变为被接受的事实 |  |  | 【作者简介：J. Peder Zane是RealClearInvestigations的编辑和RealClearPolitics的专栏作家。】 | [link](https://www.realclearpolitics.com/articles/2023/06/08/russiagate_the_scandal_that_became_business_as_usual_149331.html) | y | [post](https://www.patreon.com/u80682909/posts/tong-e-men-da-ji-84265813) |
| 2023-06-08 | 拜登和特朗普在2024年都可能失败 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-he-te-84261602) |
| 2023-06-07 | 2023-06-07 拜登貪腐是否會成爲比水門更大的醜聞 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-07-bai-84213965) |
| 2023-06-07 | 前福克斯主持人塔克·卡爾森第一期推特節目 |  |  |  | [link](https://twitter.com/TuckerCarlson/status/1666203439146172419) | y | [post](https://www.patreon.com/u80682909/posts/qian-fu-ke-si-ta-84210288) |
| 2023-06-07 | 民主黨為了「社會正義」戰士而背棄了藍領工人 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-wei-84209033) |
| 2023-06-07 | FBI對拜登的調查存在偏見完全暴露無遺 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fbidui-bai-deng-84208664) |
| 2023-06-06 | 密蘇里州訴拜登案件的法庭進展 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mi-su-li-zhou-su-84158551) |
| 2023-06-06 | 美國教育危機：只有13%的美國學生的歷史考試能達到三分以上 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-jiao-yu-84158249) |
| 2023-06-05 | 美國無法再假定世界其他地方都與自己站在一起 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-wu-fa-qi-84107093) |
| 2023-06-05 | 2023-06-05 美國對華政策：有效還是無效？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-05-mei-84106440) |
| 2023-06-05 | 美國《外交事務》文章：華盛頓必須找到解決烏克蘭戰爭方案 |  |  |  | [link](https://www.foreignaffairs.com/ukraine/unwinnable-war-washington-endgame) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-wai-jiao-84105768) |
| 2023-06-05 | 將決定2024年選舉的五個政治趨勢 |  |  | 原文链接：https://themessenger.com/opinion/5-political-trends-that-will-determine-the-2024-election | [link](https://themessenger.com/opinion/5-political-trends-that-will-determine-the-2024-election) | y | [post](https://www.patreon.com/u80682909/posts/jiang-jue-ding-84099173) |
| 2023-06-04 | 負面因素驅動的當今美國政治 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/fu-mian-yin-su-84068992) |
| 2023-06-04 | 《華爾街日報》文章探討拿政府福利者是否應該去工作 | WSJ |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-na-84067950) |
| 2023-06-04 | 2023-06-04 六四三十四周年，經驗教訓？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-04-liu-84053147) |
| 2023-06-03 | 共和黨2024候選人以及他們目前的狀態 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-ren-84005662) |
| 2023-06-02 | 《金融時報》報道：美國中情局長上個月秘密訪問北京 | FT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jin-rong-shi-bao-83988521) |
| 2023-06-02 | 2023-06-02 美國共和黨2024參選人；參議院通過債務上限 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-06-02-mei-83987610) |
| 2023-06-02 | 《華爾街日報》報道：參議院通過債務上限法案 | WSJ |  | 原文鏈接：https://www.wsj.com/articles/senators-seek-to-fast-track-debt-ceiling-vote-62dfeac4?mod=hp_lead_pos1 | [link](https://www.wsj.com/articles/senators-seek-to-fast-track-debt-ceiling-vote-62dfeac4?mod=hp_lead_pos1) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-yi-83957688) |
| 2023-06-02 | 外國情報監視法（FISA）與自由 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wai-guo-qing-bao-83955641) |
| 2023-06-02 | 《紐約時報》：千禧一代不是例外，他們向右轉。 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-83952762) |
| 2023-06-01 | 俄羅斯門案件的遺漏之處 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/e-luo-si-men-de-83904169) |
| 2023-06-01 | 教師工會如何毀壞了公共教育 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jiao-shi-gong-ru-83897519) |
| 2023-06-01 | 保守派的巨龍是否終於蘇醒？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bao-shou-pai-de-83895761) |
### 2023-05

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-05-31 | 2023-05-31 支持香港監察組織 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-05-31-zhi-83850617) |
| 2023-05-31 | 美國的”覺醒“外交 |  |  | 視頻與英文稿鏈接：https://westminster-institute.org/events/the-effects-of-u-s-woke-diplomacy/羅伯特·R·雷利（Robert R. Reilly）： | [link](https://westminster-institute.org/events/the-effects-of-u-s-woke-diplomacy/) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-jue-83849714) |
| 2023-05-31 | 台灣如何成為不可或缺的經濟體 |  |  |  | [link](https://asia.nikkei.com/static/vdata/infographics/taiwan-economy/) | n | [post](https://www.patreon.com/u80682909/posts/tai-wan-ru-he-bu-83829573) |
| 2023-05-30 | 華爾街日報社論：國會應該通過債務上限法案 | WSJ |  |  | [link](https://www.wsj.com/articles/a-debt-ceiling-deal-worth-passing-biden-kevin-mccarthy-unity-gop-ho) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-wu-83777393) |
| 2023-05-30 | 我們應該對我們的總統進行心理分析嗎？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-men-ying-gai-83773275) |
| 2023-05-29 | 《華盛頓郵報》：拜登團隊試圖在2024年之前提升哈里斯（賀錦麗）的影響力 | Washington Post |  | 原文題目Biden circle seeks to boost Harris ahead of 2024 | [link](https://www.msn.com/en-us/news/politics/biden-circle-seeks-to-boost-harris-ahead-of-2024/ar-AA1bNvfM) | y | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-tu-83746320) |
| 2023-05-29 | 女權主義已經太過分了 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/nu-quan-zhu-yi-83725996) |
| 2023-05-29 | 2023-05-29 日本禁止對華晶片出口；雲南回族抗議 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-05-29-ri-zu-83724138) |
| 2023-05-29 | Kevin McCarty：浪費性的政府支出不應該增長 |  |  |  | [link](https://www.wsj.com/articles/wasteful-government-doesnt-have-to-keep-growing-mccarthy-house-gop-deal-14e1e295?mod=opinion_lead_pos7) | y | [post](https://www.patreon.com/u80682909/posts/kevin-mccarty-de-83719298) |
| 2023-05-28 | 德桑蒂斯的政治信念 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/de-sang-di-si-de-83692477) |
| 2023-05-28 | 2023-05-28 債務上限危機、香港議會進展 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-05-28-zhai-83675887) |
| 2023-05-28 | 為什麼我認為RFK Jr.將成為2024年的民主黨提名人 – by Douglas MacKinnon |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-wo-jr-83671942) |
| 2023-05-27 | 美國學者Victor Davis Hanson 談美式文革 |  |  |  | [link](https://www.realclearpolitics.com/video/2023/05/25/victor_davis_hanson_the_left_is_waging_a_full-fledged_cultural_revolution_against_tr) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-xue-zhe-83652206) |
| 2023-05-27 | 美國公司中無所事事的雇員 |  |  |  | [link](https://www.vox.com/money/23733244/bullshit-jobs-work-employment-lazy-jobless-employed-nothing-to-do) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-gong-si-83651495) |
| 2023-05-27 | 現代公司的起源 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xian-dai-gong-si-83650508) |
| 2023-05-26 | 《新聞周刊》評論：獨一無二的川普 | Newsweek |  |  | [link](https://www.newsweek.com/trump-still-one) | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-zhou-kan-83602349) |
| 2023-05-26 | 2023-05-26 美國債務危機 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-05-26-mei-83585956) |
| 2023-05-26 | 軍事開支是導致美國債臺高築的主要原因 |  |  | Jeffrey D. Sachs | [link](https://www.commondreams.org/) | y | [post](https://www.patreon.com/u80682909/posts/jun-shi-kai-zhi-83582093) |
| 2023-05-26 | 保守派雜志文章：支持Ron DeSantis的理由 |  |  |  | [link](https://spectator.org/the-case-for-ron-desantis/) | n | [post](https://www.patreon.com/u80682909/posts/bao-shou-pai-za-83580180) |
| 2023-05-25 | 埃隆·馬斯克能打破傳統媒體的壟斷嗎？ |  |  | 原文鏈接：https://www.dailysignal.com/2023/05/24/will-elon-musk-break-the-legacy-media-stranglehold/ | [link](https://www.dailysignal.com/2023/05/24/will-elon-musk-break-the-legacy-media-stranglehold/) | y | [post](https://www.patreon.com/u80682909/posts/ai-long-ma-si-ke-83532035) |
| 2023-05-25 | 《紐約時報》評論：美國需要中國科學家 | NYT |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-shi-bao-83531189) |
| 2023-05-25 | 德桑蒂斯宣佈參選，過程中遇到了技術故障 |  |  |  | [link](https://www.realclearpolitics.c) | n | [post](https://www.patreon.com/u80682909/posts/de-sang-di-si-bu-83530231) |
| 2023-05-24 | 2023-05-24 美國大選中各候選人與種族 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-05-24-mei-83491638) |
| 2023-05-24 | 美國人現在怎樣看億萬富豪 |  |  |  | [link](https://www.realclearpol) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-ren-xian-83484511) |
| 2023-05-24 | 參議員蒂姆·斯科特宣佈參選演講詞 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/can-yi-yuan-di-83478501) |
| 2023-05-23 | 冷戰的今昔比較 |  |  |  | [link](https://www.aljazeera.com/opinions/2023/5/23/not-your-grandfathers-cold-war) | n | [post](https://www.patreon.com/u80682909/posts/leng-zhan-de-jin-83458434) |
| 2023-05-23 | 中美對抗的下一階段 |  |  |  | [link](https://geopoliticalfutures.com/the-next-phase-in-the) | n | [post](https://www.patreon.com/u80682909/posts/zhong-mei-dui-de-83458161) |
| 2023-05-23 | 民主黨2024總統大選參選人民調指數 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/min-zhu-dang-da-83457760) |
| 2023-05-23 | 共和黨2024總統大選參選人民調指數 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-he-dang-da-83457616) |
| 2023-05-23 | 2024年大選，參議院競爭一覽表 |  |  | 原文鏈接：https://www.washingtonexaminer.com/news/senate/in-out-yet-to-announce-for-senate | [link](https://www.washingtonexaminer.com/news/senate/in-out-yet-to-announce-for-senate) | y | [post](https://www.patreon.com/u80682909/posts/2024nian-da-xuan-83425032) |
| 2023-05-22 | 2024大選：“不可當選性”的説法不會擊敗川普 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024da-xuan-bu-83407366) |
| 2023-05-22 | 五角大樓在援助烏克蘭的資金中發現了三十億美元的錯誤 |  |  |  | [link](https://conservativebrief.com/accounting-error-73493/?utm_source=CB&utm_medium=DJD) | n | [post](https://www.patreon.com/u80682909/posts/wu-jiao-da-lou-83377969) |
| 2023-05-22 | 2023-05-22 中國青年高失業率的原因與影響 |  |  | 世界各國青年失業指數：https://data.oecd.org/unemp/youth-unemployment-rate.htm | [link](https://data.oecd.org/unemp/youth-unemployment-rate.htm) | y | [post](https://www.patreon.com/u80682909/posts/2023-05-22-zhong-83377089) |
| 2023-05-22 | 巨型環保項目遭遇鐵律 |  |  |  | [link](https://www.realclearpolicy.com/articles/2023/05/22/green_projects_hit_iron_wall_900782.html) | n | [post](https://www.patreon.com/u80682909/posts/ju-xing-huan-bao-83376948) |
| 2023-05-22 | 我們時代的荒謬之處 by Victor Davis Hanson |  |  | 原文鏈接：https://amgreatness.com/2023/05/21/the-absurdities-of-our-age/ | [link](https://amgreatness.com/2023/05/21/the-absurdities-of-our-age/) | y | [post](https://www.patreon.com/u80682909/posts/wo-men-shi-dai-83371434) |
| 2023-05-21 | Justice Neil Gorsuch Warns |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/justice-neil-83342106) |
| 2023-05-21 | 美國年輕人的死亡人數逐年上升 |  |  |  | [link](https://spectator.org/losing-young-americans-at-alarming-rates/) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-nian-ren-83329547) |
| 2023-05-21 | 05-21-2023 FBI吹哨人在國會作證 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/05-21-2023-shao-83329959) |
| 2023-05-21 | 百威啤酒如何損失了一百億？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-wei-pi-jiu-83325423) |
| 2023-05-20 | 陸克文新書《可以避免的戰爭》介紹 |  |  |  | [link](https://claremontreviewofb) | n | [post](https://www.patreon.com/u80682909/posts/lu-ke-wen-xin-ke-83311531) |
| 2023-05-20 | 華盛頓的中國鷹派在警告企業董事會 |  |  |  | [link](https://www.wsj.com/articles/thechinahawkin-was) | n | [post](https://www.patreon.com/u80682909/posts/hua-sheng-dun-de-83310828) |
| 2023-05-20 | 如果拜登不參選，民主黨内還有什麽可能的候選人？ |  |  |  | [link](https://news.yahoo.com/column-biden-werent-running-democrats-100554299.html?guccounter=1&guce_r) | n | [post](https://www.patreon.com/u80682909/posts/ru-guo-bai-deng-83310197) |
| 2023-05-19 | 爲什麽大公司假惺惺地說人工智能很危險 by Will Dunn |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wei-shi-mo-da-si-83261957) |
| 2023-05-19 | 拜登陣營透露2024競選策略 |  |  |  | [link](https://www.msn.com/en-us/news/politics/biden-campaig) | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-zhen-lu-83261566) |
| 2023-05-19 | 批評者：歐盟在將科技領導地位拱手送給中國 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/pi-ping-zhe-ou-83235692) |
| 2023-05-19 | 批評者：前中情局長布倫南是人民公敵 |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/05/19/john_brennan_enemy_of_the_people_149251.html?utm_source=dlvr.it&utm_medium=twitter) | n | [post](https://www.patreon.com/u80682909/posts/pi-ping-zhe-qian-83235334) |
| 2023-05-19 | 英國《衛報》社論談美中關係 |  |  |  | [link](https://www.theguardian.com/world/commentisfree/2023/m) | n | [post](https://www.patreon.com/u80682909/posts/ying-guo-wei-bao-83234979) |
| 2023-05-18 | 魯比奧參議員發佈關於武漢病毒研究所泄露事件的報告 |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/05/17/rubio_publishes_vast_cov) | n | [post](https://www.patreon.com/u80682909/posts/lu-bi-ao-can-yi-83185555) |
| 2023-05-18 | 國家負債上調之際，美國家庭債務持續增加 |  |  |  | [link](https://www.spokesman.com/stories/2023/may/15/us-households-show-signs-of-stress-as-new-delinque/) | n | [post](https://www.patreon.com/u80682909/posts/guo-jia-fu-zhai-83185341) |
| 2023-05-18 | 觀看沒有聲音的唐納德·特朗普：by Linda Charnes |  |  | Trump With the Sound Off | [link](https://washingtonmonthly.com/2023/05/16/the-lessons-of-watching-donald-trump-with-the-sound-off/) | y | [post](https://www.patreon.com/u80682909/posts/guan-kan-mei-you-83184674) |
| 2023-05-17 | 05-17-2023 美國深層政府 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/05-17-2023-mei-83141583) |
| 2023-05-17 | 在2016年的選舉中，深層政府背叛了唐納德·特朗普 By Michael Goodwin |  |  | 原文鏈接：”https://nypost.com/2023/05/16/the-deep-state-stabbed-donald-trump-in-the-back-during-the-2016-election/ | [link](https://nypost.com/2023/05/16/the-deep-state-stabbed-donald-trump-in-the-back-during-the-2016-election/) | y | [post](https://www.patreon.com/u80682909/posts/zai-2016nian-de-83138042) |
| 2023-05-17 | 美國大企業激進左傾指數 |  |  | 原文鏈接：https://amac.us/corporate-americas-woke-report-card/ | [link](https://amac.us/corporate-americas-woke-report-card/) | y | [post](https://www.patreon.com/u80682909/posts/mei-guo-da-qi-ye-83135261) |
| 2023-05-17 | 在數字化時代的新聞領域中，哪種新聞模式能夠運作？ |  |  |  | [link](https://www.theguardian.com/commentisfree/2023/may/16/vice-bankruptcy-buzzfeed-news-dead-digital-age-revenue) | n | [post](https://www.patreon.com/u80682909/posts/zai-shu-zi-hua-83134407) |
| 2023-05-16 | 郭文貴秘密招募右翼作家發表贊揚他的文章 |  |  |  | [link](https://importantcontext.substack.com/p/chinese-dissident-secretly-recruited) | n | [post](https://www.patreon.com/u80682909/posts/guo-wen-gui-mi-83101140) |
| 2023-05-16 | 邊緣候選人（第二部分）：他們爲什麽參選？ |  |  |  | [link](https://www.realclearpolitics.com/articles/2023/05/15/longshots_part_2_why_do_they_do_it_149227.html) | y | [post](https://www.patreon.com/u80682909/posts/bian-yuan-hou-di-83084028) |
| 2023-05-16 | 邊緣候選人（第一部分）：你必须有个特色或花招 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bian-yuan-hou-di-83083154) |
| 2023-05-15 | 《華爾街日報》：“通俄門”調查中FBI的做法有問題 | WSJ |  |  | [link](https://www.wsj.com/articles/fbi-faulted-for-its-probe-of-russian-meddling-in-2016-campaign-32287) | n | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-e-83061721) |
| 2023-05-15 | 2023-05-15 中美相互脫鈎？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-05-15-zhong-83036485) |
| 2023-05-15 | 崇尚左翼的激進大學中的僕人階級 |  | DICK BAUER | 原文鏈接：https://www.tabletmag.com/sections/news/articles/woke-university-servant-class | [link](https://www.tabletmag.com/contributors/dick-bauer) | y | [post](https://www.patreon.com/u80682909/posts/chong-shang-zuo-83029950) |
| 2023-05-14 | 福山的新書 Liberalism and Its Discontents |  |  | 原文鏈接：https://www.firstthings.com/article/2023/06/fukuyama-v-fukuyama | [link](https://www.firstthings.com/article/2023/06/fukuyama-v-fukuyama) | y | [post](https://www.patreon.com/u80682909/posts/fu-shan-de-xin-82991665) |
| 2023-05-14 | 基辛格一百歲：他的具有啓示性的遺產 |  | 艾哈邁德·沙賴（Ahmed Charai） | 原文鏈接：https://nationalinterest.org/feature/kissinger-100-legacy-lessons-us-all-206468 | [link](https://nationalinterest.org/feature/kissinger-100-legacy-lessons-us-all-206468) | y | [post](https://www.patreon.com/u80682909/posts/ji-xin-ge-yi-bai-82989102) |
| 2023-05-14 | 2023-05-14 美國會提議制裁香港國安法官；2024大選 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-05-14-mei-82988255) |
| 2023-05-12 | 最嚴重的美國分裂——種族與階級分歧轉移了人們對於更大裂痕的注意力 |  | JOEL KOTKIN近十年來，西方一直陷入日益深化的衝突中。有時它以政治辯論的形式爆發出來；有時則是以文化戰爭的形式。但無論它以何種形式出現，它都不可避免地被視為是階級、種族或意識形態之間的不合。然而，這是一個錯誤的認知。人口結構也許決定了命運，但地理因素則決定了其政治形態。今天最大的分裂源於地方：特別是三種基本的地域——城市、郊區和鄉村——這反映了經濟利益、家庭結構和基本價值觀，特別是大城市經濟與邊緣地區之間的分歧。 | 原文鏈接：https://unherd.com/2023/05/what-really-divides-america-2/ | [link](https://unherd.com/2023/05/what-really-divides-america-2/) | y | [post](https://www.patreon.com/u80682909/posts/zui-yan-zhong-de-82889147) |
| 2023-05-10 | 國會發現拜登家族腐敗的大量證據 |  |  |  | [link](https://www.msn.com/en-us/news/other/the-explosive-new-evidence-of-biden-family-s-breathtaking-corruption/ar-AA1b0LS2) | y | [post](https://www.patreon.com/u80682909/posts/guo-hui-fa-xian-82815932) |
| 2023-05-10 | 拜訪波蘭前總統、團結工會領袖瓦文薩（華里沙） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bai-fang-bo-lan-82814671) |
| 2023-05-10 | 福克斯新聞前主持人卡爾森聲明，去推特發聲 |  |  |  | [link](https://twitter.com/TuckerCarlson/status/1656037032538390530) | y | [post](https://www.patreon.com/u80682909/posts/fu-ke-si-xin-wen-82780073) |
| 2023-05-09 | 研究報告：拜登的低支持率是否會影響下届大選？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yan-jiu-bao-gao-82730574) |
| 2023-05-08 | 分析：美國正處在巨變的前夜 |  |  |  | [link](https://amgreatness.com/2023/05/07/the-impending-thermidor-reaction-in-jacobin-america/) | y | [post](https://www.patreon.com/u80682909/posts/fen-xi-mei-guo-82714828) |
| 2023-05-08 | 身份認同危機——性別困惑的未成年人的增加並非值得慶賀 |  |  | 原文鏈接：https://www.spiked-online.com/2023/05/07/the-making-of-an-identity-crisis/ | [link](https://www.spiked-online.com/2023/05/07/the-making-of-an-identity-crisis/) | y | [post](https://www.patreon.com/u80682909/posts/shen-fen-ren-wei-82677686) |
| 2023-05-06 | 2024：佛羅里達州長DeSantis募得的競選資金遠遠超過川普 |  |  |  | [link](https://eu.usatoday.com/story/news/politics/elections/2023/05/04/desantis-trump-campaign-funds-2024-election/70174822007/) | y | [post](https://www.patreon.com/u80682909/posts/2024-fo-luo-li-82611710) |
| 2023-05-06 | 2024年選舉中最脆弱的前十名參議員 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-xuan-ju-82609956) |
| 2023-05-04 | 塔克·卡爾森有可能自己組織共和黨初選辯論 |  |  | 原文鏈接：https://thehill.com/media/3987997-tucker-carlson-floats-moderating-alternate-gop-primary-debate-with-trump-report/ | [link](https://thehill.com/media/3987997-tucker-carlson-floats-moderating-alternate-gop-primary-debate-with-trump-report/) | y | [post](https://www.patreon.com/u80682909/posts/ta-ke-qia-er-sen-82521445) |
| 2023-05-04 | 拜登總統涉及的腐敗案最新進展 |  |  |  | [link](https://justthenews.com/accountability/political-ethics/fbi-has-document-alleging-pay-play-sc) | n | [post](https://www.patreon.com/u80682909/posts/bai-deng-zong-ji-82491380) |
### 2023-04

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-04-27 | 馬修·布雷迪：歷史的眼睛 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ma-xiu-bu-lei-di-81713082) |
| 2023-04-26 | Asia Times 文章：華為的ERP軟件突破美國制裁 |  |  |  | [link](https://asiatimes.com/2023/04/huaweis-erp-software-overcomes-us-sanctions/) | y | [post](https://www.patreon.com/u80682909/posts/asia-times-wen-82094229) |
| 2023-04-26 | 美國企業研究所發表報告：中國的快速增長結束了，接下來會是什麼？ |  |  |  | [link](https://www.aei.org/wp-content/uploads/2021/11/China%E2%80%99s-Growth-Spurt-Ends.pdf?x91208) | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-qi-ye-fa-82093239) |
| 2023-04-25 | 獨家新聞：美國國會獲得40個ChatGPT Plus許可證 |  |  |  | [link](https://nihalkrisha) | n | [post](https://www.patreon.com/u80682909/posts/du-jia-xin-wen-82035223) |
| 2023-04-25 | 華爾街日報報道：主管福克斯的拉赫蘭·默多克決定解雇卡爾森 | WSJ |  |  | [link](https://www.wsj.com/articles/tucker-carlson-is-leaving-fox-news-db31f2fa?mod=hp_lead_pos2) | y | [post](https://www.patreon.com/u80682909/posts/hua-er-jie-ri-fu-82026238) |
| 2023-04-24 | 媒體與强權政府的婚姻：令人畏懼的結合 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ti-yu-qiang-82011330) |
| 2023-04-24 | 福克斯新聞黃金時段主持人Tucker Calson 被炒 |  |  |  | [link](https://www.washingtonpost.com/media/2023/04/24/tucker-carlson-leaves-fox-news/) | n | [post](https://www.patreon.com/u80682909/posts/fu-ke-si-xin-wen-81996390) |
| 2023-04-24 | 2023-04-24 中國駐法大使盧沙野的言論引起軒然大波 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-04-24-zhong-81983968) |
| 2023-04-23 | 安東尼· 布林肯和拜登政府中的「圈內人」 |  |  |  | [link](https://thehill.com/opinion/white-house/3963743-antony-blinken-and-the-made-men-of-the-biden-administration/z) | y | [post](https://www.patreon.com/u80682909/posts/dong-ni-bu-lin-81951190) |
| 2023-04-23 | 《紐約郵報》關於拜登家族腐敗及選舉舞弊的報道 | NY Post |  |  | [link](https://nypost.com/2023/04/22/bidens-corrupt-web-unraveling-before-our-eyes/) | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-you-bao-81932160) |
| 2023-04-23 | 2023-04-23 拜登家族從中國大量獲益 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-04-23-bai-81930717) |
| 2023-04-21 | 美國財長耶倫傳遞出拜登政府緩和美中關係的信號 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-cai-ye-81837873) |
| 2023-04-19 | 2017年419美國之音斷播門回顧 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2017nian-419mei-81747463) |
| 2023-04-18 | 冷戰歷史全部課程的音頻下載 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/leng-zhan-li-shi-81703406) |
| 2023-04-16 | 北京的座上客 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/bei-jing-de-zuo-81603131) |
| 2023-04-16 | 2023-04-16 中國是否在備戰？美國的應對 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-04-16-zhong-81596341) |
| 2023-04-14 | 2023-04-14 斯諾登二世，泄密事件的過程與後果 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-04-14-si-er-81527159) |
| 2023-04-12 | 2023-04-12 美國2024總統選舉關乎世界命運 |  |  |  | [link](https://www.yo) | y | [post](https://www.patreon.com/u80682909/posts/2023-04-12-mei-81413209) |
| 2023-04-11 | 里根總統的寫手回憶當年撰寫柏林墻前講稿的過程 |  |  |  | [link](https://www.archives.gov/publications/prologue/2007/summer/berlin.html) | n | [post](https://www.patreon.com/u80682909/posts/li-gen-zong-tong-81339232) |
| 2023-04-11 | 里根總統1987年在柏林墻前的講話及講稿 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-gen-zong-tong-81339087) |
| 2023-04-10 | 2023-04-10 從五角大廈泄密案談美國軍工複合體 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-04-10-cong-81313064) |
| 2023-04-07 | 2023-04-07 台灣與美國的關係 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-04-07-tai-81181276) |
| 2023-04-05 | 2023-04-05 川普總統被起訴 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-04-05-chuan-81084420) |
| 2023-04-04 | 川普總統被起訴，背景詳解（音頻） |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/chuan-pu-zong-qi-81011696) |
| 2023-04-03 | 2023-04-03 國民黨的未來；川普被起訴的後果 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-04-03-guo-80977122) |
| 2023-04-02 | 2023-04-02 馬英九去中國大陸，是是非非 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-04-02-ma-qu-80946085) |
### 2023-03

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-03-31 | 2022-03-31 川普被控罪；香港議會籌備最新進展 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-03-31-chuan-80829041) |
| 2023-03-29 | 2023-03-29 美國國會多個有關中國的立法，是否能脫鈎？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-29-mei-80722273) |
| 2023-03-26 | 2023-03-26 美國的擁槍權是否適用香港 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-26-mei-80570225) |
| 2023-03-24 | 2023-03-24 習近平與普京的“百年大變局” |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-24-xi-yu-80484005) |
| 2023-03-23 | 我的 Substack 網頁和今天的文章 |  |  |  | [link](https://sashag.substack.com/) | n | [post](https://www.patreon.com/u80682909/posts/wo-de-substack-80465060) |
| 2023-03-22 | 2023-03-22 袁弓夷談去國會觀感；川普是否可能被起訴 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-22-yuan-80388641) |
| 2023-03-20 | 2023-03-20 世界是否面臨金融危機？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-20-shi-80304863) |
| 2023-03-19 | 2023-03-19 川普下周二將被逮捕；郭文貴事件最新發展 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-19-chuan-80241038) |
| 2023-03-17 | 2023-01-17 郭文貴案件内幕 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-17-guo-80160438) |
| 2023-03-16 | 我是怎樣成爲美國公民的 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/wo-shi-zen-yang-80136058) |
| 2023-03-15 | 2023-03-15 香港議會投票設計；美俄擦槍走火 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-15-xiang-80073947) |
| 2023-03-13 | 2023-03-13 美國矽谷銀行倒閉，財政部發派定心丸 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-13-mei-79978187) |
| 2023-03-12 | 2023-03-12 美國國會對付中國的多個法案 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-12-mei-79915111) |
| 2023-03-08 | 美國的工傷賠償 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-de-gong-79684287) |
| 2023-03-08 | 2023-03-08 北京無趣的兩會；美國一月六日國會錄像 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-08-bei-79736237) |
| 2023-03-07 | 美國“公司鎮”的歷史 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-gong-si-79683119) |
| 2023-03-06 | 2023-03-06 各國軍費增加；香港與大陸制度無法兼容 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-06-ge-yu-79637622) |
| 2023-03-05 | 2023-03-05 川普演講闡述加競選綱領；中國兩會看點 |  |  |  | [link](https://www.c-span.org/video/?526456-1/president-trump-addresses-cpac-2023) | y | [post](https://www.patreon.com/u80682909/posts/2023-03-05-chuan-79589461) |
| 2023-03-03 | 2023-03-03 北京兩會看點，港澳辦歸屬 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-03-bei-79504600) |
| 2023-03-01 | 2023-03-01 美國國會要求制裁香港47人案法官與檢察官 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-03-01-mei-79396876) |
### 2023-02

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-02-27 | 2023-02-27 中共二中全會，香港政策會怎麽走？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-27-zhong-79285043) |
| 2023-02-26 | 2023-02-26 美中之間是否會在近期發生戰爭？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-26-mei-79232348) |
| 2023-02-25 | 介紹冷戰期間最有影響的巨著之一：阿特拉斯聳聳肩 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/jie-shao-leng-qi-79189330) |
| 2023-02-24 | 2023-02-24 中共國安部，俄烏戰爭一周年 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-24-zhong-79149973) |
| 2023-02-22 | 2023-02-22 地球面臨第三次世界大戰？ |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-22-di-di-79052719) |
| 2023-02-20 | 2023-02-20 台灣對港人的態度；石油公司的利益 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-20-tai-78953282) |
| 2023-02-19 | 冷戰歷史參考材料：夾邊溝祭事 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/leng-zhan-li-shi-78907198) |
| 2023-02-17 | 從華盛頓到里士滿：美國的工業新南方 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cong-hua-sheng-78845996) |
| 2023-02-17 | 2023-02-17 美國國會香港貿易地位提案；中國氣球事件 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-17-mei-78827166) |
| 2023-02-15 | 2023-02-15 來自中國的最危險的產品 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-15-lai-78725853) |
| 2023-02-13 | 2023-02-13 美國國會立法與獨立運動 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-13-mei-78642263) |
| 2023-02-12 | 2023-02-12 談中華民國憲法 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-12-tan-78585289) |
| 2023-02-10 | 2023-02-10 中國的危機與法輪功 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-10-zhong-78503869) |
| 2023-02-08 | 西莫·赫什：追蹤黑暗的人 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/xi-mo-he-shi-hei-78436028) |
| 2023-02-08 | 2023-02-08 拜登國情咨文中的内外政策 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-08-bai-78408018) |
| 2023-02-06 | 2023-02-06 FBI違法，美國是否能制約 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-06-fa-78308879) |
| 2023-02-05 | 2023-02-05 中國間諜氣球在美國的反響 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-05-zhong-78261158) |
| 2023-02-03 | 關於美蘇間諜戰的電影 |  |  |  | [link](https://www.imdb.com/title/tt0099810/Bridge) | n | [post](https://www.patreon.com/u80682909/posts/guan-yu-mei-su-78200141) |
| 2023-02-03 | 2023-02-03 中美關係邊談邊鬥 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-02-03-zhong-78176681) |
| 2023-02-01 | 2023-02-01 七十四年，中共執政，蘇聯解體 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2023-02-01-qi-si-78070843) |
### 2023-01

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2023-01-30 | 2023-01-30 港人可繼續居留美國；香港的機會 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-30-gang-77956236) |
| 2023-01-29 | 2023-01-29 今日訊號出問題，明日重複 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-29-jin-77905524) |
| 2023-01-28 | 專訪前美國中央情報局拉登專案組負責人麥克·朔伊爾 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhuan-fang-qian-77885029) |
| 2023-01-27 | 2023-01-27 加州共和黨現狀 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-27-jia-77821272) |
| 2023-01-25 | 查理·威爾遜的戰爭與和平 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cha-li-wei-er-de-77696396) |
| 2023-01-25 | 2023-01-25 中美關係新動向 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-25-zhong-77728151) |
| 2023-01-24 | 查理·威尔逊的传奇 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/cha-li-wei-er-de-77696229) |
| 2023-01-24 | 新聞——國會應對中共特別委員會成員名單 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-wen-guo-hui-77694766) |
| 2023-01-23 | 2023-01-23 拜登父子的中國能源生意；洛杉磯槍擊事件 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-23-bai-77629623) |
| 2023-01-22 | 2023-01-22 恭祝大家新年自由快樂 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-22-gong-77588781) |
| 2023-01-20 | 2023-01-20 爭取美國國會支持香港人 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-20-zheng-77503679) |
| 2023-01-18 | 2023-01-18 拜登”文件門“詳解 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-18-bai-77409085) |
| 2023-01-16 | 2023-01-16 賓大游説FBI取消調查中國活動 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-16-bin-77313754) |
| 2023-01-15 | 2023-01-15 共產主義與性 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-15-gong-77265861) |
| 2023-01-14 | 國會議員住在哪裡 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-yi-yuan-76936024) |
| 2023-01-13 | 2023-01-13 國會現場演示政治游説；拜登“文件門” |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-13-guo-77188291) |
| 2023-01-12 | 美國國會政治——“百日新政”的背後 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-hui-76637123) |
| 2023-01-12 | 第14輪推特文件：無證據顯示俄罗斯乾預2016年选举 |  |  |  | [link](https://twitter.com/mtaibbi/status/1613589031773769739Matt) | n | [post](https://www.patreon.com/u80682909/posts/di-14lun-tui-te-77156296) |
| 2023-01-12 | 中國特別委員會主席Mike Gallagher 談對華使命 |  |  |  | [link](https://gallagher.house.gov/media/press-releases/gallagher-outlines-vision-select-committee-china四大工作重點：（1）恢復供應鏈、結束對中國的關鍵經濟依賴；（2）加强軍事能力；（3）結) | n | [post](https://www.patreon.com/u80682909/posts/zhong-guo-te-bie-77139203) |
| 2023-01-12 | 衆議院議長McCarthy關於成立中國特別委員會的講話 |  |  |  | [link](https://www.c-span.org/video/?c5050930/speaker-mccarthy-remarks-china-select-committee) | n | [post](https://www.patreon.com/u80682909/posts/zhong-yi-yuan-yi-77138996) |
| 2023-01-11 | 紐約大學研究報告：俄國對2016年川普當選影響極小 |  |  |  | [link](https://www.nature.com/articles/s41467-022-35576-9紐約大學社交媒體與政治研究中心發佈研究報告) | n | [post](https://www.patreon.com/u80682909/posts/niu-yue-da-xue-e-77094657) |
| 2023-01-11 | 2023-01-11 臺海戰爭預演報告；清零結束後的中國 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-11-tai-77094266) |
| 2023-01-10 | 冷戰歷史課程大綱 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/leng-zhan-li-shi-76687234) |
| 2023-01-10 | 美國國會政治——政客與說客 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-hui-76636963) |
| 2023-01-09 | 2023-01-09 美國Woke文化、香港貿易地位 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-09-mei-76998858) |
| 2023-01-08 | 國會謀殺案 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-hui-mou-sha-76954134) |
| 2023-01-08 | 2023-01-08 美國新議長選舉及其承諾 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-08-mei-76953937) |
| 2023-01-07 | Kevin McCarthy 當選議長後的講話 |  |  |  | [link](https://www.c-span.org/video/?c5050172/california-republican-kevin-mccarthy-delivers-victory-speech-speaker-house比較完整的一版) | n | [post](https://www.patreon.com/u80682909/posts/kevin-mccarthy-76935701) |
| 2023-01-07 | 美國國會——何謂黨鞭 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-guo-guo-hui-76845871) |
| 2023-01-06 | 美式民主制度中的國會 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/mei-shi-min-zhu-76852058) |
| 2023-01-06 | 2023-01-06 美國國會議長難產解讀 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-06-mei-76873229) |
| 2023-01-06 | 如果法西斯主義來到美國... |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ru-guo-fa-xi-si-75840275) |
| 2023-01-04 | 2023-01-04 美國國會議長選舉爭執 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-04-mei-76779994) |
| 2023-01-02 | 2023-01-02 中共的謊言與災難 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-02-zhong-76681063) |
| 2023-01-01 | 2023-01-01 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2023-01-01-76635145) |
### 2022-12

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2022-12-30 | 2022-12-30 從大陸議會到獨立宣言：美國的誕生 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-30-cong-76548650) |
| 2022-12-28 | 電影：伊凡·傑尼索維奇的一天 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/dian-ying-yi-fan-76468315) |
| 2022-12-28 | 2022-12-28 中國疫情死亡人數推斷 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-28-zhong-76464235) |
| 2022-12-27 | 2002-12-27-與沈旭暉談中國疫情與政治動態 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2002-12-27-yu-xu-76423327) |
| 2022-12-26 | 2022-12-26 習下王上？香港議會投票機制 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-26-xi-yi-76386612) |
| 2022-12-25 | 2022-12-25 聖誕快樂 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/2022-12-25-sheng-76354985) |
| 2022-12-24 | 楊繼繩：《墓碑：中國六十年代饑荒紀實》（下載鏈接） |  |  |  | [link](https://docs.google.com/file/d/0B5q0Lwv0vxVmZXNyMEdFV25XZDQ/edit?resourcekey=0-3uEqkimc141UKwjVuDY80g) | n | [post](https://www.patreon.com/u80682909/posts/yang-ji-sheng-mu-76322880) |
| 2022-12-23 | 張正隆：雪白血紅 |  |  |  | [link](http://www.beduu.com/read-1270.html這是《維基百科》上對該書的介紹：《雪白血紅》是中國大陸報告文學作家張正隆的代表作) | n | [post](https://www.patreon.com/u80682909/posts/zhang-zheng-long-76115062) |
| 2022-12-23 | 2022-12-23 中國醫院感染源；習近平與他的母親 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-23-zhong-76283245) |
| 2022-12-21 | 2022-12-21 中國大陸放開，死人知多少 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-21-zhong-76198967) |
| 2022-12-20 | 更新：推特文件第八批鏈接與介紹（附有前七批的鏈接） |  | 就上述文件發表的文章的鏈接： | email [email redacted] Views here are my own. Send tips to me directly by email or Signal at [phone redacted] | [link](https://twitter.com/lhfang/status/1605292454261182464) | y | [post](https://www.patreon.com/u80682909/posts/geng-xin-tui-te-76171484) |
| 2022-12-20 | 可口可樂和聖誕老人傳奇 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/ke-kou-ke-le-he-76159906) |
| 2022-12-19 | 更新：推特公佈第七批文件，全部鏈接 |  |  | 第一批：https://twitter.com/mtaibbi/status/1598822959866683394 | [link](https://twitter.com/ShellenbergerMD/status/1604871630613753856) | y | [post](https://www.patreon.com/u80682909/posts/geng-xin-tui-te-76115936) |
| 2022-12-19 | 海明威：喪鐘爲誰而鳴 |  |  |  | [link](http://book.sbkk8.com/waiguo/haimingweizuopinji/sangzhongweishuiermi) | n | [post](https://www.patreon.com/u80682909/posts/hai-ming-wei-wei-76080209) |
| 2022-12-19 | 2022-12-19 FBI 捲入言論審查 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-19-fbi-76110583) |
| 2022-12-18 | 2022-12-18 美國圍堵中共 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-18-mei-76071141) |
| 2022-12-16 | 推特第六批文件公佈，全部鏈接 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/tui-te-di-liu-pi-76023706) |
| 2022-12-16 | 重要問題：中共防火墻是否已經悄悄到了香港？ |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhong-yao-wen-ti-76022059) |
| 2022-12-16 | 2022-12-16 疫情擴散，人道災難 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-16-yi-75997548) |
| 2022-12-13 | 赫魯曉夫在蘇共二十大上的秘密報告（中譯本） |  |  |  | [link](https://bbs.creaders.ne) | n | [post](https://www.patreon.com/u80682909/posts/he-lu-xiao-fu-su-75850675) |
| 2022-12-13 | 正午的黑暗 Darkness at Noon |  | Arthur Koestler這是英籍匈牙利作家 Koestler 1940年出版的關於蘇聯大清洗的小説。... |  | [link](https://www.marxists.org/chinese/reference-books/darkness-at-noon/index.htm作者：Arthur) | n | [post](https://www.patreon.com/u80682909/posts/zheng-wu-de-hei-75753752) |
| 2022-12-12 | 2022-12-12 袁弓夷在旅途，播出龔小夏一堂課 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-12-yuan-75824277) |
| 2022-12-11 | 2022-12-11 馬斯克推出輿論炸彈，推特文件詳解 |  |  | •第四批 https://twitter.com/ShellenbergerMD/status/1601720455005511680 | [link](https://twitter.com/mtaibbi/status/1598822959866683394) | y | [post](https://www.patreon.com/u80682909/posts/2022-12-11-ma-si-75783423) |
| 2022-12-10 | 普林斯頓大學生：希特勒的美國擁躉 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/pu-lin-si-dun-da-75747086) |
| 2022-12-09 | 2022-12-09 疫情海嘯淹沒中共謊言 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-09-yi-75710508) |
| 2022-12-07 | 2022-12-05 美國民主黨歷史與現狀 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-05-mei-75625065) |
| 2022-12-05 | 2022-12-05 香港議會投票安全；川普提重選2020 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-05-xiang-75533763) |
| 2022-12-04 | 專題（粵語音頻）：數碼極權主義 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zhuan-ti-yue-yu-75509113) |
| 2022-12-04 | 2022-12-04 推特披露2020大選新聞被操控 |  |  |  | [link](https://nypost.com/2022/12/02/elon-musk-releases-twitters-files-on-censorship-of-post/) | y | [post](https://www.patreon.com/u80682909/posts/2022-12-04-tui-75491275) |
| 2022-12-04 | 哈耶克《通往奴役之路》簡體中文版 |  |  |  | [link](https://www.2002n.com/book/politics/serfdomroad/) | n | [post](https://www.patreon.com/u80682909/posts/ha-ye-ke-tong-nu-75469788) |
| 2022-12-04 | 亞歷山大·索爾仁尼琴《古拉格群島》中文簡體版 |  |  |  | [link](https://www.99csw.com/book/1650/index.htm) | n | [post](https://www.patreon.com/u80682909/posts/ya-li-shan-da-er-75469578) |
| 2022-12-04 | 喬治·奧威爾《1984》中文簡體版 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/qiao-zhi-ao-wei-75465672) |
| 2022-12-03 | 讀拉塞爾· 科克的《保守思想：從伯克到艾略特》 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/du-la-sai-er-ke-75470539) |
| 2022-12-03 | 里根總統1964年演講 A Time for Choosing |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/li-gen-zong-tong-75465312) |
| 2022-12-03 | 龔小夏談江澤民 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/gong-xiao-xia-ze-75413227) |
| 2022-12-02 | 2022-12-02 放鬆不等於放棄數碼控制 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-12-02-fang-75412246) |
| 2022-12-01 | 在慈善與腐敗之間：克林頓基金會 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-ci-shan-yu-75381114) |
### 2022-11

| Date | Title | Outlet | Authors | English headline | Original URL | Viewable | Patreon |
|---|---|---|---|---|---|:---:|---|
| 2022-11-30 | 2022-11-30 江澤民去世及白宮對白紙革命之冷漠 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-11-30-jiang-75308059) |
| 2022-11-29 | 在美國怎樣罷工 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/zai-mei-guo-zen-75259319) |
| 2022-11-28 | 2022-11-28 響應白紙革命（袁弓夷、龔小夏評論） |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-11-28-xiang-75232766) |
| 2022-11-28 | 2022-11-27 大陸民衆示威（袁弓夷、龔小夏評論） |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-11-27-da-lu-75232662) |
| 2022-11-28 | 2022-11-25 中國勞工權利與人權（袁弓夷、龔小夏評論） |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-11-25-zhong-75232479) |
| 2022-11-28 | 2022-11-23 供銷社與人民公社（袁弓夷、龔小夏評論） |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-11-23-gong-75232335) |
| 2022-11-28 | 2022-11-21 FTX 破產案（袁弓夷、龔小夏評論） |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/2022-11-21-ftx-75231413) |
| 2022-11-22 | 全球化浪潮下的傑克遜革命 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/quan-qiu-hua-xia-74962318) |
| 2022-11-21 | 信息的未來世界 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/xin-xi-de-wei-74961717) |
| 2022-11-21 | 殺毒大王 McAfee 專訪 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/sha-du-da-wang-74932551) |
| 2022-11-12 | 課程大綱：國際共產主義運動簡史 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/ke-cheng-da-gang-74558831) |
| 2022-11-11 | 致各位訂戶朋友 |  |  |  |  | y | [post](https://www.patreon.com/u80682909/posts/zhi-ge-wei-ding-74507380) |
| 2022-11-10 | Charles Murray莫瑞：美國最具爭議的學者（繁體+简体） |  | 按：我在2016年美國大選前兩周采訪了企業研究所的查爾斯·莫瑞博士。他對美國社會分裂狀況的分析深度至今無人企及。采訪是用英文進行的。下面這篇文章是我後來寫的對他的介紹。繁體版2017年三月的一個傍晚，查理斯·莫瑞博士來到佛蒙特州著名的Middlebury學院（中文譯名為明德學... |  |  | n | [post](https://www.patreon.com/u80682909/posts/charles-murraymo-74476533) |
| 2022-11-07 | （國語音頻）川普歸來？美國2024大選前瞻 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-yin-pin-74345368) |
| 2022-11-07 | （粵語音頻）川普歸來？美國大選前瞻 |  |  |  |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-yin-pin-74345279) |

## Daily episode posts

Titles like 十一月十七日節目, plus older 國語/粵語讀報 rundowns. Topic lists are included when they appeared in a viewable body or a public teaser; locked teasers are often truncated.

747 episode posts in the crawl. Full table: `patreon-episodes.csv`.

### Episodes 2026-11

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2026-11-17 | 十一月十七日節目 | 米勒與盧比奧的聯盟；德桑蒂斯贏得了資格；伊曼紐爾押注代表民主黨中間派；短平快新聞；歐洲必須作出選擇；中情局在墨西哥的危險遊戲；摩薩德與CIA的近期合作 | y | [post](https://www.patreon.com/u80682909/posts/shi-yi-yue-shi-175600730) |
| 2026-11-13 | 十一月十三日節目 | 英偉達黃仁勳辭職；黃樂的丈夫親自介紹妻子給黃仁勳；短平快新聞；馬克思主義的謬誤；加州州長紐森的酒莊長期僱用非法移民；右翼在伊朗問題上分裂的原因；法國騷亂為西方提出警告 | y | [post](https://www.patreon.com/u80682909/posts/shi-yi-yue-shi-175232089) |
| 2026-11-11 | 十一月十一日節目 |  | y | [post](https://www.patreon.com/u80682909/posts/shi-yi-yue-shi-175060270) |
| 2026-11-10 | 十一月十日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yi-yue-shi-174932416) |
| 2026-11-10 | 十一月九日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yi-yue-jiu-174932276) |
| 2026-11-05 | 十一月五日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yi-yue-wu-ri-174464361) |
| 2026-11-04 | 十一月四日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yi-yue-si-ri-174418856) |
| 2026-11-03 | 2026年11月3日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/2026nian-11yue-174265682) |
| 2026-11-02 | 2026年十月二日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/2026nian-shi-yue-174171904) |
### Episodes 2026-10

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2026-10-29 | 十月二十九日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-er-shi-173799952) |
| 2026-10-28 | 十月二十八日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-er-shi-173661310) |
| 2026-10-27 | 十月27日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-27ri-jie-173561084) |
| 2026-10-26 | 十月二十六日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-er-shi-173463485) |
| 2026-10-23 | 十月二十三日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-er-shi-173196228) |
| 2026-10-21 | 十月二十一日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-er-shi-172997093) |
| 2026-10-20 | 十月二十日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-er-shi-172915818) |
| 2026-10-19 | 十月十九節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-shi-jiu-172831128) |
| 2026-10-16 | 十月十六日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-shi-liu-172569220) |
| 2026-10-15 | 十月十五日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-shi-wu-172493670) |
| 2026-10-14 | 2026年十月14日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/2026nian-shi-yue-172347311) |
| 2026-10-12 | 十月十二日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-shi-er-172201852) |
| 2026-10-09 | 十月九日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-jiu-ri-171929943) |
| 2026-10-08 | 十月八日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-ba-ri-mu-171826088) |
| 2026-10-07 | 十月七日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-qi-ri-mu-171705238) |
| 2026-10-06 | 十月六日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-liu-ri-171591729) |
| 2026-10-05 | 十月五日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-wu-ri-mu-171505715) |
| 2026-10-02 | 十月二日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-er-ri-mu-171220218) |
| 2026-10-01 | 十月一日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-yi-ri-mu-171114456) |
### Episodes 2026-09

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2026-09-30 | 九月三十日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-san-shi-171022026) |
| 2026-09-29 | 九月二十九日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-170900070) |
| 2026-09-28 | 九月二十八日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-170796518) |
| 2026-09-27 | 九月二十五日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-170701426) |
| 2026-09-24 | 九月二十四日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-170445492) |
| 2026-09-22 | 九月二十二日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-170251859) |
| 2026-09-21 | 九月二十一日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-170156761) |
| 2026-09-18 | 九月十八日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-shi-ba-169897845) |
| 2026-09-17 | 九月17日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-17ri-jie-169800838) |
| 2026-09-16 | 九月十五日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-shi-wu-169715100) |
| 2026-09-15 | 九月15日節目 | 人工智能與美國政治；AI發展不能減速；末日預言的游戲；短平快新聞；法國誰能擊敗勒龐；瑞典選舉僵局；自殺式同情衝擊德國 | y | [post](https://www.patreon.com/u80682909/posts/jiu-yue-15ri-jie-169609382) |
| 2026-09-14 | 九月十四日節目 | 真相能化解對數據中心的抵抗；人工智能毀滅人類的可能性；保守派討論共和黨未來；短平快新聞；律師與無良媒體向法律開戰；紐約大學被評為言論自由最差；親歷者談伊斯蘭與西方的衝突 | y | [post](https://www.patreon.com/u80682909/posts/jiu-yue-shi-si-169507226) |
| 2026-09-11 | 九月十一日節目 | 川普總統；萬斯副總統；衛生部長肯尼迪痛駡民主黨抛棄傳統；賓夕法尼亞兩位參議員展示兩黨合作；共和黨年輕新星德州衆議員Brandon Gill；短平快新聞 | y | [post](https://www.patreon.com/u80682909/posts/jiu-yue-shi-yi-169246274) |
| 2026-09-10 | 九月十日節目 | 共和黨召開期中選舉大會；民主黨人幼稚的憤世嫉俗；民主社會主義源自大學的制度；短平快新聞；AI巨頭研究人員以辭職警告風險；基地組織如何滅亡；德國郵寄選票令選擇黨無法執政 | y | [post](https://www.patreon.com/u80682909/posts/jiu-yue-shi-ri-169143275) |
| 2026-09-09 | 九月九日節目 | 川普重振製造業的努力將受選票檢驗；共和黨在佐治亞州糟糕的選舉；短平快新聞；美國最愚蠢的一代；北京研究被西方貶低的古典文化；911二十五年回想；遇難者家屬計劃不理睬曼達尼 | y | [post](https://www.patreon.com/u80682909/posts/jiu-yue-jiu-ri-169052587) |
| 2026-09-08 | 九月八日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-ba-ri-mu-168963222) |
| 2026-09-07 | 九月七日節目 | 德國右翼選擇黨選舉獲得大突破；美國就業報告顯示川普經濟學正在奏效；殺死孩子的克蘭西的狂熱支持者根本無視事實；真正值得同情的另一位母親；短平快新聞；川普主義正在改變世界秩序；眾議院哪些選舉最值得關注 | y | [post](https://www.patreon.com/u80682909/posts/jiu-yue-qi-ri-mu-168860542) |
| 2026-09-04 | 九月四日節目 | 89%美國人認為政府普遍腐敗；大學採取非常手段爭取生源；德州民主黨參議員候選人認同托洛茨基思想；短平快新聞；外太空的火藥桶；中國無法管好食品安全；花錢是否能擺脫孤獨 | y | [post](https://www.patreon.com/u80682909/posts/jiu-yue-si-ri-mu-168617282) |
| 2026-09-03 | 九月三日節目 | 香港民主運動人士黃之鋒國安案件認罪；中國推動美國反數據中心運動；西方向中世紀倒退；政治暴力的雙重標準；短平快新聞；川普在伊朗問題上試圖走第三條道路；與俄羅斯緩和的理由 | y | [post](https://www.patreon.com/u80682909/posts/jiu-yue-san-ri-168538077) |
| 2026-09-02 | 九月二日節目 | 美伊戰火再起；中期選舉工薪階層投給誰；共和黨的數據中心政策；短平快新聞；中東流血二十年無人在意；勒龐的經濟政策豪賭；德國焦慮或成歐洲噩夢 | y | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-ri-mu-168407776) |
| 2026-09-01 | 九月一日節目 | 伊朗戰爭新一幕；伊朗今日與崩潰前的蘇聯比較；川普政府與委內瑞拉石油協定；短平快新聞；最高法院允許繼續修建白宮宴會廳；冰島公投否決加入歐盟；為何不鼓勵孩子上哈佛和哥倫比亞 | y | [post](https://www.patreon.com/u80682909/posts/jiu-yue-yi-ri-mu-168300797) |
### Episodes 2026-08

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2026-08-31 | 八月31日節目 | 中期選舉會是藍色浪潮還是波瀾不興；民主黨是否能夠翻轉兩院；委內瑞拉石油協議奪走左派勝算；漢堡連鎖推動健康運動；伊朗戰爭六個月勝負總結；美國不能過度監管人工智能 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-31ri-jie-168220844) |
| 2026-08-28 | 八月28日節目 | 社會主義者在摧毀移民的美國夢；TikTok上瘋狂的女性；短平快新聞；綠色政策對加州的損害；德國的去工業化；英國政府提醒移民不要強奸婦女；英國左派迷戀中國 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-28ri-jie-167929008) |
| 2026-08-27 | 八月二十七日節目 | META公司與48州達成180億美元兒童安全和解；中情局長為何趕去莫斯科；國際刑事法庭應被取消；川普支持數據中心建設；短平快新聞；阿拉斯加參院選舉的難題；民主黨2028年的完美風暴 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-er-shi-qi-167831107) |
| 2026-08-26 | 八月二十六日節目 | 美加關稅戰對民生的影響；卡尼是否會重返談判桌；美國對伊朗的經濟制裁迴避中國銀行；二十萬政治庇護簽證將被取消；短平快新聞；中國產品偷取美國醫院數據；川普的台灣策略 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-er-shi-ri-167745554) |
| 2026-08-25 | 八月二十五日節目 | 財政貝森特宣布對伊朗大規模施壓；參議院幾個關鍵席位的競爭；短平快新聞；充滿仇恨的左派鬥士；收養狗竟然也派生出政治正確；歐洲在迅速衰落；中國公司Shein為何一敗塗地 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-er-shi-wu-167692994) |
| 2026-08-24 | 八月二十四日節目 | 鄒幸彤的勇敢見證；川普正在對伊朗同時發動地緣經濟戰與軍事戰；中國很難從人形機器人賺到錢；短平快新聞；阿戴事件的替罪羊；美國選舉制度失去競爭性；拜登與川普辯論前是否遭人下藥 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-er-shi-si-167550837) |
| 2026-08-21 | 八月二十一日節目 | 許家印被判處無期徒刑；FBI扣下加州前議員斯沃韋爾的電子設備並搜查其住所；短平快新聞；警惕價格管制；全民醫保行不通；人工智能與平等；假新聞歷史 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-er-shi-yi-167298375) |
| 2026-08-20 | 八月二十日節目 | 民主黨會變得有多激進；速霸陸社會主義者；川普政府削減對非營利組織的撥款；短平快新聞；數學僅有6%及格率的舊金山高中，45%學生獲柏克萊錄取；形形色色的媒體造假騙局；朱鎔基的另類遺產 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-er-shi-ri-167199474) |
| 2026-08-19 | 八月十九日節目 | 多個州政府將META告上法庭；第一宗人工智能老闆解僱職員事件；AI是否會露餡；短平快新聞；阿戴的悲劇；紐約公交一半乘客逃票；幼兒教育計劃的失敗 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-jiu-167112162) |
| 2026-08-18 | 八月十八日節目 | 威斯康星選舉出錯還是作弊；民主黨擔憂極端派候選人；俄烏各自的盟友如何在戰爭中幫忙；將中國拒之門外有甚麼代價；中國資產管理公司開始爆雷；FBI內部文件披露曾試圖招募方芳 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-ba-ri-167014689) |
| 2026-08-17 | 八月十七日節目 | 美國右派下一步怎麼走；左派的政治短平快新聞；傑森·阿戴的自殺；烏克蘭女企業家在戰爭中崛起；美國應該怎樣與中國競爭 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-qi-ri-166927638) |
| 2026-08-14 | 八月十四日節目 | 美國國務院廢除DEI培訓；中期選舉共和黨有可能失去嘅八個議席；摧毀一個州嘅五個步驟；短平快新聞；阿富汗塔利班統治五年後嘅現狀；古巴今日嘅貧富分化；美國國防預算分析 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-si-ri-166671965) |
| 2026-08-13 | 八月十三日節目 | 美國司法部長宣布破獲大規模移民婚姻欺詐案；威斯康星選舉的意外；中期選舉賓夕法尼亞是關鍵；短平快新聞；車輛監控系統令人堪憂；魯比奧推動委內瑞拉恢復民主；歐洲的衰落與復興 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-san-166576789) |
| 2026-08-12 | 八月十二日節目 | 川普總統躲避暗殺秘密換乘飛機；詐騙案曝光民主黨人互相埋怨；短平快新聞；餐飲業的革命性變化；華盛頓的八月；無所事事的災難；機械上帝同人類未來 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-er-ri-166482040) |
| 2026-08-11 | 八月十一日節目 | 福奇調查新看點；南卡週二共和黨初選；台灣人會與大陸打仗嗎；中國在古巴建太陽能網；短平快新聞；虎媽的失敗；最新流行的教育模式 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-yi-ri-166382599) |
| 2026-08-10 | 八月十日節目 | 川普對華政策與尼克遜外交；北京不肯邀請五角大樓政策主管；習近平在利用各種危機；短平快新聞；民主黨被社會主義者劫持；從密西根州的競選看民主黨的政治負擔；紐約教師工會坑害學生 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-ri-mu-166286882) |
| 2026-08-07 | 八月七日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-qi-ri-jie-166042048) |
| 2026-08-06 | 八月六日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-liu-ri-mu-165935174) |
| 2026-08-05 | 八月五日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-wu-ri-jie-165857389) |
| 2026-08-04 | 八月四日節目 | 人工智能豪賭危機顯現；福奇的大起大落；媒體是疫情中最大的失敗者；短平快新聞；亨特的騙局；首都華盛頓僱員曠工成風；財富創造簡史 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-si-ri-jie-165741749) |
| 2026-08-03 | 八月三日節目 | 川普暫停攻擊伊朗背後的推手；伊朗政變的徵兆；歐洲的移民潮噩夢；二十二國歐洲領導人譴責西班牙；短平快新聞；美國民主社會主義者的白宮夢；社會主義者改變美國的藍圖 | y | [post](https://www.patreon.com/u80682909/posts/ba-yue-san-ri-mu-165642590) |
### Episodes 2026-07

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2026-07-30 | 七月三十日節目 | 美國打擊伊朗新計劃；短平快新聞；保羅參議員誓言揭露疫情真相；參議院福奇聽證會火爆場面集錦 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-san-shi-165311217) |
| 2026-07-29 | 七月29日節目 | 參議員格雷厄姆葬禮多國領袖參加；短平快新聞；美國再次成為創業者天堂；歐洲球迷希望得到美國式的生活；中國能否複製美國議員；社會主義怪物覺醒；威斯康辛極左州長候選人 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-29ri-jie-165167209) |
| 2026-07-28 | 七月二十八日節目 | 烏克蘭把戰火帶到伊朗；福奇神話的破滅；參院的冗長辯論是否該廢除；短平快新聞；美國都市兒童數目銳減；這是你想要的未來嗎；中國重商主義害人害己 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-er-shi-ba-165071664) |
| 2026-07-27 | 七月二十七日節目 | 美國推遲對伊朗的大規模空襲；短平快新聞；民主黨內社會主義的崛起；民主黨的財務困境；前總統拜登的健康問題被曝光；萬斯正在回歸尼克遜路線；以色列不需要朋友 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-er-shi-qi-164977102) |
| 2026-07-24 | 七月24日節目 | 美國國務院報告指出，古巴在美國推動激進左翼運動；中間派民主黨領袖譴責黨內左派；短平快新聞；美國任命大使的內幕；亞太盟友的不安；你是否應該害怕馬斯克；華人大麻農場揭秘 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-24ri-jie-164724299) |
| 2026-07-22 | 七月二十二日節目 | 美國人工智慧高管擔憂中國競爭；昨日的冷戰歷史與AI的明天；中國的神秘新富豪低調走向世界；短平快新聞；賀錦麗2028競爭力；左派試圖贏回藍領階級；政府職責的道德標準 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-er-shi-er-164541445) |
| 2026-07-21 | 七月21日節目 | 紐約發生反移民執法暴力襲擊；英國新首相是何許人；短平快新聞；社會主義者從內部吞噬民主黨；學術界脫離現實；美國大學作弊成風；霍普金斯大學改革實驗 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-21ri-jie-164472810) |
| 2026-07-20 | 七月20日節目 | 西班牙贏得足球世界盃；大賽令川普收穫政治果實；短平快新聞；美國為何要拆解國際刑事法院；反數據中心運動中國得益；脫歐先生與北方之王對決；取消文化時代的諷刺藝術 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-20ri-jie-164380232) |
| 2026-07-16 | 七月十六日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-shi-liu-164048236) |
| 2026-07-15 | 七月十五日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-shi-wu-ri-163901329) |
| 2026-07-14 | 七月十四日節目 | 美國恢復對伊朗海上封鎖；川普外交政策五大支柱；短平快新聞；媒體和大學培養的反美意見領袖；民主黨無法擺脫對跨性別議題的支援；性侵案中無論如何都要站在女孩一邊？ | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-shi-si-ri-163789646) |
| 2026-07-13 | 七月十三日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-shi-san-163691561) |
| 2026-07-09 | 七月九日節目 | 短平快新聞；中國軍力的海市蜃樓 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-jiu-ri-mu-163347880) |
| 2026-07-08 | 七月八日節目 | 美國恢復空襲，和平協議面臨破裂；緬因民主黨候選人性侵風暴持續發酵；民主黨初選一路向左，是否影響中期選舉；短平快新聞；《法國自殺》作者談法蘭西的崩潰 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-ba-ri-jie-163291837) |
| 2026-07-01 | 七月一日節目 | 高法否決限制出生地公民權；州有權限制變性男參加女子體育比賽；總統有權撤換政府高官；短平快新聞；能源專家油價預測失誤；海灣國家如何應對霍爾木茲海峽問題；投資者選擇美國 | y | [post](https://www.patreon.com/u80682909/posts/qi-yue-yi-ri-jie-162606366) |
### Episodes 2026-06

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2026-06-30 | 六月三十日節目 |  | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-san-shi-162500203) |
| 2026-06-29 | 六月29日節目 | 民主黨建制派的警鐘；紐約租金管制將導致惡果；拜登的政治遺產；短平快新聞；荷蘭球迷看美國；中國企業在美投資擱淺；英國的政治信任危機 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-29ri-jie-162400075) |
| 2026-06-26 | 六月二十六日節目 | 最高法院移民裁決有利於川普政府；美國社會主義政黨瞄準2028選舉；告別紐約；短平快新聞；中期選舉共和黨能否撐住；美國不應忽略鄭麗文；印度鄉村的數字變革 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-er-shi-162144663) |
| 2026-06-25 | 六月25日節目 | 川普宣告美國回來了；紐約市長帶動社會主義的蔓延；漢密爾頓啟發川普經濟治國；短平快新聞；人工智能引發藍領工作熱潮；洛杉磯超巨醫療詐騙案曝光；新冠疫情未解之謎大揭露 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-25ri-jie-162051490) |
| 2026-06-24 | 六月二十四日節目 | 深解析美伊備忘錄；尼克松主義重返中東；歐洲移民政策正在改變；短平快新聞；拉美政壇出現右傾浪潮；英國需要一場反革命；費城惡質檢察官自食其果 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-er-shi-161964968) |
| 2026-06-23 | 六月23日節目 | 美國放鬆對伊朗的石油制裁；格林斯潘時代的終結；傳統的英格蘭是否已經消失；短平快新聞；民粹主義候選人贏得哥倫比亞總統大選；美國對敘利亞的政策正在奏效；中國為何比西方更拼命 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-23ri-jie-161864593) |
| 2026-06-22 | 六月22日節目 | 萬斯表示不希望伊朗崩潰；前中東特使談美伊協定；英國首相或要辭職；短平快新聞；中朝關係透析；美國流行社會主義；越來越多美國人計劃在家養老 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-22ri-jie-161763811) |
| 2026-06-19 | 六月十九日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-jiu-161524041) |
| 2026-06-18 | 6月18日節目 | 美國政府公佈美伊諒解備忘錄；川普記者會談伊朗協定；石油市場下一次衝擊；短平快新聞；第二屆川普政府的外交成功；歐洲主導俄烏和談的代價；加州州長紐森為何被調查 | y | [post](https://www.patreon.com/u80682909/posts/6yue-18ri-jie-mu-161430134) |
| 2026-06-17 | 六月十七日節目 | FBI公佈襲擊白宮陰謀事件的細節；萬斯副總統解釋與伊朗的協定；美國允許伊朗出售石油；川普應該仿照俾斯麥；短平快新聞；聯邦政府進一步削減教育部；當今的托克維爾式觀察 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-qi-161342017) |
| 2026-06-16 | 六月十六日節目 | 美國與伊朗之間的諒解備忘錄已經電子簽署；川普在G7談協定；美伊政府對本國人民如何解釋；川普給了和平一個機會；短平快新聞；八十歲的川普；馬斯克SpaceX將科幻變為現實 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-liu-161243986) |
| 2026-06-15 | 六月十五日節目 | 美國與伊朗達成臨時和平協定；短平快新聞；加州的失敗；桑德斯將社會主義帶入主流；美國總統作為文化偶像；中國崩潰論的錯誤；中國利用俄烏戰爭測試新技術 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-wu-161149089) |
| 2026-06-11 | 六月十一日節目 | 加州政治如何埋葬了普拉特；緬因民主黨參院候選人劣跡斑斑卻歸罪心理創傷；短平快新聞；貝爾法斯特非法移民襲擊引發公憤；與中國接觸政策的誤判；美國要與中等強國聯盟；印度人口出生率大降 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-yi-160805996) |
| 2026-06-10 | 六月10日節目 | 加州州長選舉共和黨入圍決選；短平快新聞；副總統讓司法部調查明尼蘇達；反詐騙與萬斯的政治前途；南方貧困中心被爆扶植三K黨；日資推動美國鋼鐵業復興；高科技極需技術工人 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-10ri-jie-160713223) |
| 2026-06-09 | 六月九日節目 | 國會報告指明尼蘇達州政府有意放過福利詐騙；歐洲移民災難為美國敲響警鐘；60分鐘主持人被炒后大叫謀殺；短平快新聞；癌症研究最新發展；年輕人世界性反叛；中國經濟的悖論 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-jiu-ri-160616958) |
| 2026-06-08 | 六月八日節目 | 洛杉磯市長競選晚來郵寄投票讓民主黨趕上；川普加速建設邊境牆；短平快新聞；美中競爭冷和平框架；歐盟走向終結；戰爭部長警告歐洲在遭受新的入侵 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-ba-ri-mu-160510613) |
| 2026-06-05 | 六月五日節目 | 洛杉磯選舉凸顯美國都市困境；美國選舉安全再次引關注；如何對付新生代社會主義者；教師工會將學校當人質；短平快新聞；香格裡拉對話重要性增加；甘肅天水映照中國經濟現狀 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-wu-ri-mu-160239238) |
| 2026-06-04 | 六月四日節目 | 中國嘗試用人工智能預測政治異議；加州初選共和黨人或入圍；緬因州民主黨有麻煩；短平快新聞；英國示威抗議員警偏向移民害死人；美國的雅各賓派；氣候理論衰退能夠挽救生育率 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-si-ri-mu-160186881) |
| 2026-06-03 | 六月三日节目 |  | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-san-ri-160031906) |
| 2026-06-02 | 六月二日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-er-ri-mu-159924264) |
| 2026-06-01 | 六月一日節目 | 新澤西移民監獄事件鬧大；緬因州民主党參議員候選人再曝醜聞；教宗擔憂歐洲在成為老人國家；德州企業大增經濟規模直追加州；財長貝森特直言不諱警告美國人；短平快新聞 | y | [post](https://www.patreon.com/u80682909/posts/liu-yue-yi-ri-mu-159823644) |
### Episodes 2026-05

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2026-05-29 | 五月二十九日節目 | 美伊或延長停火六十天；德州初選顯示川普有選民支援；赫格塞斯西點演講痛批DEI；短平快新聞；假政庇泛濫政府整頓移民律師；加州政府荒唐專案；教育家呼籲勿將孩子困家中 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-ri-159563151) |
| 2026-05-28 | 五月二十八日節目 | 美伊和談的博弈；年輕一代只見過美國外交失敗；短平快新聞；萬斯2028贏面多大；民主黨檢察官縱容罪犯；日韓台經濟的隱憂；中國不會來挽救古巴 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-ba-159474956) |
| 2026-05-27 | 五月二十七日節目 | 美國伊朗最新衝突；亞伯拉罕協定的重要性；短平快新聞；美國記者充當中國間諜被捕；教宗通諭警告AI反人類；AI時代選擇哪類工作更保險；中國太陽能企業的危機 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-qi-159372623) |
| 2026-05-26 | 五月二十六日節目 | 美伊和談進度放緩；美國政壇內部關於伊朗談判爭論；短平快新聞；默多克的新帝國；殺人犯的女巫；蠢貨統治下的英國；中國的輕量外交 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-ri-159295551) |
| 2026-05-25 | 五月二十五日節目 | 美伊談判川普說不急；美國是否控制格陵蘭；短平快新聞；聯合國悄悄修改氣候變化模型Z代深受毒害；二十年後看戈爾氣候紀錄片；民主黨對激進路線仍未反思；美國人流行開加盟店致富 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-wu-159193850) |
| 2026-05-22 | 五月二十二日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-er-158952638) |
| 2026-05-21 | 五月二十一日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-yi-158900508) |
| 2026-05-20 | 五月二十日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-ri-158804746) |
| 2026-05-19 | 五月十九日節目 | 川普稱英中東盟友請求暫停攻打伊朗計劃；委內瑞拉的成功；古巴資本主義抬頭；短平快新聞；中期選舉目前的選情；民主黨黨內初選；賀錦麗2028 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-jiu-158676243) |
| 2026-05-18 | 五月十八日節目 | 福克斯新聞採訪川普；NBC新聞採訪盧比奧；CBS新聞採訪貿易代表格裡爾；福克斯新聞採訪眾議院議長詹森；賴清德總統談臺灣地位；CBS新聞採訪臺灣駐美代表俞大㵢；短平快新聞 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-ba-ri-158585885) |
| 2026-05-14 | 五月十四日節目 | 川習北京峰會；美中人工智能之爭；中國遠沒有看起來強大；短平快新聞；萬斯與盧比奧誰能繼承川普；昔日英國的智慧不再；哈佛應對分數膨脹 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-si-ri-158244210) |
| 2026-05-13 | 五月十三日節目 | 川普啟程訪華；中國強大的幻象；短平快新聞；加州華裔市長承認充當中國代理人；美國政治版圖在改變；伊朗政權崩潰的前兆；西方社會自殺式的同情心 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-san-158157393) |
| 2026-05-12 | 五月十二日節目 | /巡台看美 川普說美伊停火協定命懸一線；英國首相斯塔默遭逼宮；美國生產率奇跡增長；女性同情心被武器化；民主黨閉門會議討論強迫改變弗吉尼亞高法；誰在步雅各賓派的後塵；大法官談憲法原則 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-er-ri-158060923) |
| 2026-05-11 | 五月十一日節目 |  | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-yi-ri-157970047) |
| 2026-05-08 | 五月八日节目 | 美國對伊朗展開新一輪軍事打擊；短平快新聞；中國員警海外執法案件紐約開審；切爾諾貝利慘劇四十年；鄰里關係的敗落；俄亥俄驚天詐騙案報導第二部分 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-ba-ri-jie-157718699) |
| 2026-05-07 | 五月七日節目 | 黎智英案中共是否會讓步；短平快新聞；伊朗的歷史性錯誤；美國激進分子鼓動偷竊有理；俄亥俄移民社區驚天詐騙案；美國記者談離開中國的感受；波蘭總理警告北約恐怕要瓦解 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-qi-ri-jie-157631124) |
| 2026-05-06 | 五月六日節目 | 盧比奧白宮記者會配音視頻；戰爭部長與參謀長聯席會議主席通報戰況；短平快新聞 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-liu-ri-mu-157530086) |
| 2026-05-05 | 五月五日節目 | /巡台看美 霍爾木茲海峽最新狀況；川普面臨困難選擇；美國得益於石油開採政策；短平快新聞；獨立公園標識牌的官司；中國掌握著蘋果公司的命脈；庫克的貢獻 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-wu-ri-jie-157432400) |
| 2026-05-04 | 5月4日節目 |  | y | [post](https://www.patreon.com/u80682909/posts/5yue-4ri-jie-mu-157372270) |
| 2026-05-01 | 五月一日節目 | /巡台看美 川普大長軍費在國會受阻；赫格塞斯部長與參議員針鋒相對視頻；高院判決危及民主黨中期選舉；短平快新聞；投票出示證件是否需要修憲；加州福利欺詐成風；法國保守派辦宴會推動本國食品 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-yi-ri-jie-157075588) |
### Episodes 2026-04

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2026-04-30 | 四月三十日節目 | /巡台看美 美國決定對伊朗長期封鎖；高法裁決不得按種族劃選區；佛吉尼亞的龍蝦怪獸；佛羅里達重劃選區；短平快新聞；覬覦白宮的伊利諾州長；美國人日益不信任高等教育 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-san-shi-156969619) |
| 2026-04-29 | 四月二十九日節目 | /巡台看美 川普總統歡迎查爾斯國王到訪；英王在國會演講配音視頻；短平快新聞；伊朗原油無處儲藏；霍爾木茲海峽被困船隻的狀況；大陪審團起訴前聯邦調查局長科米；德國削減福利增加軍費 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-er-shi-ri-156868683) |
| 2026-04-28 | 四月二十八日節目 | /巡台看美 漢森談針對川普的主流暴力；短平快新聞；查爾斯國王訪美的目的；美國人暗戀英國君主制；川普時代的戰略豪賭；民調共和黨降民主黨也不升；語言如何被滅絕 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-er-shi-ba-156759641) |
| 2026-04-27 | 四月二十七日節目 | /巡台看美 CNN詳述白宮記協晚宴刺殺事件經過；川普總統講話；華爾街日報深層描述；刺客背景；刺客留下瘋狂宣言；白宮推動修建安全宴會廳；短平快新聞 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-er-shi-qi-156674329) |
| 2026-04-24 | 四月二十四日節目 | /巡台看美 伊朗戰爭影響台灣防禦；德黑蘭民眾對戰爭的看法；重建民主國家兵工廠；短平快新聞；英國暢銷書《一個國家的自殺》；綠色騙局與氣候訴訟；弗吉尼亞公投後兩黨對簿公堂 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-er-shi-si-156435333) |
| 2026-04-24 | 四月二十三日節目 | /巡台看美 巴基斯坦推動美伊週五談判；短平快新聞；左派的平行世界；川普與英王亨利八世比較；孫宇晨狀告川普家族專案；極速學位；美國高中生成績下降 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-er-shi-ri-156435266) |
| 2026-04-22 | 四月二十二日節目 | /巡台看美 川普延長伊朗停火；伊朗是否在瓦解；短平快新聞；佛吉尼亞公投結果；哈佛著名教授公開退出民主黨；南方貧困法律中心被司法部刑事起訴；左翼大本營社會黨國際 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-er-shi-er-156259605) |
| 2026-04-21 | 四月二十一日節目 | /巡台看美 #伊朗戰爭最新局勢 #美國新型武器供應商 #短平快新聞 #柬埔寨電信詐騙成災 #奧瑪律議員說她不再是百萬富豪 #美國選舉是否會出現憲法危機 #佛吉尼亞公投前選民動員 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-er-shi-yi-156174056) |
| 2026-04-20 | 四月二十日節目 | /巡台看美 #川普說萬斯週一前往巴基斯坦談判 #伊朗內部權力鬥爭 #戰時假消息 #短平快新聞 #湯瑪斯大法官語重心長 #美國人工作道德的墜落 #民主黨的口頭溫和派 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-er-shi-ri-156133998) |
| 2026-04-17 | 四月17日節目 | /巡台看美 #川普或親自與伊朗談判 #美國與伊朗停火或延期 #五角大樓記者會配音片段 #伊朗的經濟損失 #短平快新聞 #民主黨內殘酷的權力鬥爭 #加州經濟現狀 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-17ri-jie-155856524) |
| 2026-04-16 | 四月十六日節目 | /巡台看美 #川普說中國承諾不提供伊朗武器 #美國海軍掃雷行動 #媒體報導偏向伊朗 #短平快新聞 #川普彈劾案是否會被推翻 #啟動憲法25修正案之荒謬 #人工智慧對中共的威脅 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-shi-liu-155813028) |
| 2026-04-15 | 四月15日節目 | /巡台看美 #美國伊朗日內開展二輪談判 #霍爾木茲海峽博弈 #香港説明伊朗逃避制裁 #短平快新聞 #民主黨明星隕落 #右翼內戰分析 #民主黨要減稅卻不減政府 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-15ri-jie-155684104) |
| 2026-04-14 | 4月14日節目 | /巡台看美 #川普說伊朗希望達成協定 #封鎖霍爾木茲行動 #萬斯採訪 #美伊談判的戰略目標 #短平快新聞 #匈牙利新領導人 #加州議員性醜聞辭職 #情報總監新解密 | y | [post](https://www.patreon.com/u80682909/posts/4yue-14ri-jie-mu-155639471) |
| 2026-04-13 | 四月13日節目 | /巡台看美 #美國封鎖霍爾木茲海峽 #川普指伊朗無核為最終目標 #短平快新聞 #匈牙利選舉歐爾班失敗 #加州民主黨州長候選人被多位女性指控性侵 #道德憤怒的劇場 #美國戰時總統 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-13ri-jie-155514691) |
| 2026-04-09 | 四月九日節目 | /巡台看美 #萬斯談美伊和談 #白宮記者會 #五角大樓詳細介紹戰況 #美國是否要懲罰北約 #短平快新聞 #美中貿易戰的打和停 #國民黨主席鄭麗文訪問中國想得到什麼 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-jiu-ri-mu-155176311) |
| 2026-04-08 | 四月八日節目 | /巡台看美 #美伊達成臨時停火協定 #川普的迷霧 #北京如何為德黑蘭提供生命線 #短平快新聞 #萬斯訪問匈牙利支持歐爾班 #佛吉尼亞重劃選區的博弈 #哈佛分數失去含金量 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-ba-ri-jie-155091318) |
| 2026-04-06 | 四月六日節目 | #川普威脅要摧毀伊朗的關鍵設施 #美軍高風險救援行動 #保障霍爾木茲海峽不是美國的責任 #短平快新聞 #撤換司法部長背後的原因 #華盛頓的媒體生態 #被移除的歷史記憶 | y | [post](https://www.patreon.com/u80682909/posts/si-yue-liu-ri-mu-154972617) |
| 2026-04-01 | 4月1日節目 | #戰爭部長記者會 #短平快新聞 #伊朗政府已經四分五裂 #全球化與地緣政治 #歐洲必須開採能源 #白宮宴會廳建設被法官叫停 #美國新的登月行動 | y | [post](https://www.patreon.com/u80682909/posts/4yue-1ri-jie-mu-154541759) |
### Episodes 2026-03

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2026-03-31 | 3月31日節目 | #伊朗戰爭是否能打破中東魔咒 #中俄協助伊朗打資訊戰 #媒體為何急於定論戰爭 #未來的戰爭形式 #短平快新聞 #美國之音恢復運作 #青少年抑鬱症中的政治 | y | [post](https://www.patreon.com/u80682909/posts/3yue-31ri-jie-mu-154403411) |
| 2026-03-30 | 三月三十日節目 | #前美軍高級將領談對伊朗的軍事行動 #盧比奧外交縱橫談 #巴基斯坦地位上升 #短平快新聞 #出生地公民權何去何從 #民主黨的政治虛無主義 #習近平新一輪清洗即將開始 | y | [post](https://www.patreon.com/u80682909/posts/san-yue-san-shi-154368934) |
| 2026-03-16 | 三月十六日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/san-yue-shi-liu-153211936) |
| 2026-03-12 | 三月十二日節目 | #伊朗國家權力的幕後核心 #斬首行動的藝術 #伊朗通往戰爭之路 #短平快新聞 #國會議員撰文推動投票安全法 #兒童自閉症騙局 #首都市政的浪費計劃 | y | [post](https://www.patreon.com/u80682909/posts/san-yue-shi-er-152893468) |
| 2026-03-09 | 3月9日節目 | #戰爭部長談伊朗局勢最新發展 #短平快新聞 #亞洲能源缺口 #習近平手中對美國有什麼牌 #委內瑞拉反對派遊說華盛頓爭取支援 #美國加大對古巴的壓力 #德國打擊所謂仇恨言論 | y | [post](https://www.patreon.com/u80682909/posts/3yue-9ri-jie-mu-152608522) |
| 2026-03-03 | 三月三日節目 | #盧比奧宣稱對伊朗最猛烈的打擊尚未到來 #短平快新聞 #戰爭部通報行動細節 #民主黨總統參選人的反應 #伊朗危機中的歐盟 #避免伊拉克式陷阱 | y | [post](https://www.patreon.com/u80682909/posts/san-yue-san-ri-152174887) |
| 2026-03-02 | 3月2日節目 | #川普通報伊朗戰爭最新發展 #情報機構挑時機 #伊朗成立臨時領導機構 #反對派組織過渡政府 #伊朗國內民眾反應 #總統發動戰爭法律許可權 #戰爭影響國際油價 #德州槍擊疑為恐襲 | y | [post](https://www.patreon.com/u80682909/posts/3yue-2ri-jie-mu-152081079) |
### Episodes 2026-02

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2026-02-24 | 2月24日節目 | #川普削減政府阻力重重 #英國政壇或面臨巨變 #短平快新聞 #幣安公司涉嫌向伊朗轉移巨款 #西方還能否主導世界秩序 #美國是否在偏離原來的戰略 #劉美賢是當今的酷女孩 | y | [post](https://www.patreon.com/u80682909/posts/2yue-24ri-jie-mu-151592892) |
| 2026-02-23 | 2月23日節目 | #貝森特財長說關稅照收 –最高法院的關稅判決 #川普總統對判決的回應 #已收關稅是否要退 #憲法學者解釋關稅退還問題 #短平快新聞 #阿利托大法官或退休 #谷愛凌與出生地公民權 | y | [post](https://www.patreon.com/u80682909/posts/2yue-23ri-jie-mu-151510383) |
| 2026-02-20 | 2月20日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/2yue-20ri-jie-mu-151241132) |
| 2026-02-19 | 2月19日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/2yue-19ri-jie-mu-151199095) |
| 2026-02-18 | 2月17日節目 | #短平快新聞 #馬斯克與貝佐斯的月球之爭 #何謂深層政府 #昨日對蘇聯今日對中國的兩場冷戰 #盧比奧國務卿談外國人簽證 | y | [post](https://www.patreon.com/u80682909/posts/2yue-17ri-jie-mu-151077264) |
| 2026-02-16 | 除夕快樂！2月16日節目 | #短平快新聞 #盧比奧慕尼黑講話配音視頻 #民主黨2028潛在總統競爭者現身慕尼黑 #AOC談台灣問題語無倫次 | y | [post](https://www.patreon.com/u80682909/posts/chu-xi-kuai-le-150915131) |
| 2026-02-13 | 2月13日節目 | #美國秘密向伊朗反對派輸送星鏈終端 #黎智英案前景 #短平快新聞 #粉紅代碼為中國做大外宣 #2020大選舞弊選舉調查新進展 #新冠疫情政治化的惡果 #非殖民化的終結 | y | [post](https://www.patreon.com/u80682909/posts/2yue-13ri-jie-mu-150656603) |
| 2026-02-12 | 2月12日節目 | #黎智英與真相的代價 #香港抗爭人士郭鳳儀父親被判有罪 #短平快新聞 #川普背書高市鼓勵各國右翼政黨 #美中期選舉大批議員退場 #關稅戰的贏家與輸家 #中資大賠本出售紐約華道夫酒店 | y | [post](https://www.patreon.com/u80682909/posts/2yue-12ri-jie-mu-150579050) |
| 2026-02-11 | 2月11日節目 | #中期選舉共和黨能否頂住藍色浪潮 #人口統計中的政治 #美國環保政策大翻轉 #白宮削減預算的博弈 #短平快新聞 #歐盟立法排擠中國企業 #右派也需防止言論審查 #大學去殖民化研究 | y | [post](https://www.patreon.com/u80682909/posts/2yue-11ri-jie-mu-150494636) |
| 2026-02-10 | 2月10日節目 | #國務卿盧比奧強烈譴責黎智英案的判決 #中國鎮壓異見人士的大案 #短平快新聞 #美國的太空優勢 #重返月球為何進展緩慢 #兩起刺殺案判決兩重天 #歐洲侵犯自由的資訊管理 | y | [post](https://www.patreon.com/u80682909/posts/2yue-10ri-jie-mu-150460418) |
| 2026-02-06 | 2026年2月6日節目 | #川普超級碗前的超級採訪 #比特幣慘不忍睹跌破七萬 #美國政府推出藥品折扣平臺 #華盛頓郵報被炒員工是否值得同情 #加州州長紐森2028勝算幾何 #民主黨州的人口危機 | y | [post](https://www.patreon.com/u80682909/posts/2026nian-2yue-mu-150098206) |
| 2026-02-05 | 二月五日節目 | #華盛頓郵報裁員三分之一 #CNN民調顯示多數人支援投票出示證件 #選舉誠信的重要性 #英國政壇大醜聞 #俄烏談判新動向 #短平快新聞 #馬里蘭州長的謊言 #史蒂芬·米勒的影響力 | y | [post](https://www.patreon.com/u80682909/posts/er-yue-wu-ri-jie-150055951) |
| 2026-02-04 | 2月4日粵讀天下 | #拜登夫人的前夫被控殺妻 #川普關稅對美國的影響 #政治競選金庫 #短平快新聞 #非法移民影響選舉地圖 #明州反移民執法地下網路 #紐約市長政策導致16人凍死街頭 #Z世代不懂得找工作 | y | [post](https://www.patreon.com/u80682909/posts/2yue-4ri-yue-du-149970664) |
### Episodes 2025-11

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-11-03 | 十一月三日節目表 | #川普60分鐘訪問談台灣 #財長貝森特稱中國稀土問題嚴重誤判 #習近平是否全力打擊芬太尼 #中國繼續推進一帶一路 #英偉達黃仁勳談美國重新工業化 #川普政績碾壓拜登 #曼達尼在紐約重演悲劇 | y | [post](https://www.patreon.com/u80682909/posts/shi-yi-yue-san-142770633) |
### Episodes 2025-10

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-10-29 | 10月29日節目表 | #MAGA令盟友再次偉大 #米萊的傳統自由主義 #政府雇員工會改變立場反對民主黨 #給軍隊發薪的億萬富豪現身 #川習會市場預熱 #拆解中國對美談判策略 #中國的非洲礦難維權者困境 | y | [post](https://www.patreon.com/u80682909/posts/10yue-29ri-jie-142335953) |
| 2025-10-27 | 十月二十七日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-er-shi-142197023) |
| 2025-10-20 | 十月二十日節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-er-shi-141688465) |
| 2025-10-16 | 十月十六日節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-shi-liu-141405595) |
| 2025-10-14 | 十月十四日節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-shi-si-141240342) |
| 2025-10-11 | 十月十日節目表，另外為大家在白宮附近導游 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-shi-ri-140977562) |
| 2025-10-10 | 十月九日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-jiu-ri-140903943) |
| 2025-10-07 | 十月七日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-qi-ri-mu-140711663) |
| 2025-10-07 | 十月六日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-liu-ri-140711531) |
| 2025-10-03 | 10月2日節目表。粵讀天下頻道剛剛修復，還沒有完全正常。 |  | n | [post](https://www.patreon.com/u80682909/posts/10yue-2ri-jie-mu-140395876) |
| 2025-10-02 | 十月二日節目表。粵讀天下頻道仍然在修復中。 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-er-ri-mu-140319958) |
| 2025-10-02 | 十月一日節目表。粵讀天下頻道仍然在修復中。 |  | n | [post](https://www.patreon.com/u80682909/posts/shi-yue-yi-ri-mu-140267556) |
### Episodes 2025-09

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-09-30 | 九月三十日節目表——粵讀天下頻道出現技術故障，正在修復 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-san-shi-140142476) |
| 2025-09-29 | 九月二十九日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-140051352) |
| 2025-09-26 | 九月二十六日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-139831637) |
| 2025-09-25 | 九月二十五日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-139748594) |
| 2025-09-23 | 九月二十三日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-139597608) |
| 2025-09-22 | 九月二十二日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-shi-139505378) |
| 2025-09-19 | 九月十九日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-shi-jiu-139301453) |
| 2025-09-17 | 九月17日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-17ri-jie-139136766) |
| 2025-09-16 | 九月十六日，粵語和普通話節目 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-shi-liu-139075807) |
| 2025-09-11 | 九月十一日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-shi-yi-138708236) |
| 2025-09-10 | 九月九日節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-jiu-ri-138588140) |
| 2025-09-09 | 九月八日節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-ba-ri-mu-138498731) |
| 2025-09-04 | 九月四日節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-si-ri-mu-138164513) |
| 2025-09-03 | 九月三日節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-san-ri-138081037) |
| 2025-09-02 | 九月二日節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-er-ri-mu-137992167) |
| 2025-09-01 | 九月一日粵語、普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/jiu-yue-yi-ri-yu-137913723) |
### Episodes 2025-08

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-08-22 | 八月二十二日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-er-shi-er-137088217) |
| 2025-08-21 | 八月二十一日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-er-shi-yi-137010745) |
| 2025-08-20 | 八月二十日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-er-shi-ri-136928487) |
| 2025-08-19 | 八月十九日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-jiu-136836881) |
| 2025-08-18 | 八月十八日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-ba-ri-136754739) |
| 2025-08-14 | 八月十四日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-si-ri-136521176) |
| 2025-08-13 | 八月十三日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-san-136435880) |
| 2025-08-11 | 八月十一日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-shi-yi-ri-136271288) |
| 2025-08-08 | 八月八日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-ba-ri-yue-136056020) |
| 2025-08-07 | 八月七日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-qi-ri-yue-135982851) |
| 2025-08-06 | 八月六日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-liu-ri-yu-135908398) |
| 2025-08-05 | 八月五日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-wu-ri-yue-135818030) |
| 2025-08-04 | 八月四日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-si-ri-yue-135734032) |
| 2025-08-01 | 八月一日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/ba-yue-yi-ri-yue-135519634) |
### Episodes 2025-07

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-07-31 | 七月三十一日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-san-shi-135422534) |
| 2025-07-30 | 七月三十日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-san-shi-135339757) |
| 2025-07-29 | 七月二十九日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-er-shi-ri-135275119) |
| 2025-07-28 | 七月二十八日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-er-shi-ba-135173539) |
| 2025-07-25 | 七月二十五日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-er-shi-wu-134963514) |
| 2025-07-24 | 七月二十四日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-er-shi-si-134893732) |
| 2025-07-22 | 七月二十二日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-er-shi-er-134746951) |
| 2025-07-21 | 七月二十一日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-er-shi-yi-134640706) |
| 2025-07-18 | 七月十八日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-shi-ba-ri-134430415) |
| 2025-07-16 | 七月十六日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-shi-liu-134282888) |
| 2025-07-14 | 七月十四日，粵語和普通話節目一覽表 | 議長採訪談大而美法案；學者解釋對前中情局長的調查；美國經濟如何躲過災難；出生地公民權應該存在嗎？ 馬斯克重回商業帝國，繼續清洗高管；敘利亞的死亡工廠 | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-shi-si-ri-134143277) |
| 2025-07-11 | 七月十一日，粵語和普通話節目一覽表 | 川普私下講話錄音曝光，聲稱炸平北京和莫斯科；臺灣大規模漢光演習；實地見證復讎女神導彈系統；加密貨幣遊說如何贏得川普；馬斯克誤解美國政治；哈佛成立保守派學術中心 | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-shi-yi-ri-133928874) |
| 2025-07-10 | 七月十日，粵語和普通話節目一覽表 | 拜登醫生援引第五修正案拒絕作證；監察委員會主席採訪；財長貝森特建議川普推遲關稅；紐約市長候選人曼達尼讓民主黨分裂；副總統萬斯談曼達尼 | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-shi-ri-yu-133860915) |
| 2025-07-09 | 七月九日，粵語和普通話節目一覽表 | FBI啟動對前中情局長與聯邦調查局長的刑事調查；美國國家債務現狀；橋水公司創始人達利歐談美國債務；斯塔索專題：工會的代價；左翼NGO用納稅人的資金説明曼達尼競選 | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-jiu-ri-yu-133776960) |
| 2025-07-09 | 七月八日，粵語和普通話節目一覽表 | CNBC採訪財長貝森特；評論：馬斯克是美國最笨的聰明人；愛潑斯坦案件結論引來廣泛質疑；哈佛面臨嚴重預算缺口；達賴公佈轉世安排 | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-ba-ri-yue-133740395) |
| 2025-07-07 | 七月七日，粵語和普通話節目一覽表 | 大而美法案解讀；議長詹森指出法案重點惠及中低收入階層；財長談關稅和貿易；肯塔基州長瞄準民主黨2028；馬斯克怒火中燒成立美國黨 | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-qi-ri-yue-133619797) |
| 2025-07-02 | 七月二日，粵語和普通話節目一覽表 | 眾議院加速表決大而美；參院領袖如何施展手腕讓法案通過；川普馬斯克再起口水戰；賓大游泳隊不再讓變性人進入；以色列如何刺殺伊朗科學家；歷史學家：當今的專家信不得 | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-er-ri-yue-133168660) |
| 2025-07-01 | 七月一日，粵語和普通話節目一覽表 | 參議院馬拉松式投票表決大而美法案；國務卿盧比奧宣布徹底停止美國國際開發署USAID的職能；以色列在伊朗的斬首行動揭秘；白宮網站製作建國者自述影片紀念獨立日 | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-yi-ri-yue-133053235) |
### Episodes 2025-06

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-06-26 | 六月二十五日，粵語和普通話節目一覽表 | 川普強硬斡旋伊朗與以色列實現停火；紐約市民主黨選出社會主義者為市長候選人；評論：左派究竟能不能停止它的瘋狂；評論：不要輕信左派所謂的專家；專題：伊朗異見藝術家 | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-er-shi-132341017) |
| 2025-06-24 | 六月二十四日，粵語和普通話節目一覽表 | 川普總統斥責以色列和伊朗違反停火協定；副總統萬斯稱近日衝突為「十二日戰爭」；戰爭起源前後；阿拉伯領導人暗中支持美國；伊朗領袖哈梅內伊前途未卜 | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-er-shi-132227754) |
| 2025-06-23 | 六月二十三日，粵語和普通話節目一覽表 | ABC新聞採訪萬斯，副總統說球在伊朗那邊；福克斯採訪國務卿，盧比奧說伊朗不能再像過去那樣耍花招；三萬磅的炸彈是怎樣工作的 | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-er-shi-132151734) |
| 2025-06-20 | 六月二十日，粵語和普通話節目一覽表 | 在以色列與伊朗之間的戰爭持續升級的情況下，美國總統川普周四宣佈，他要用兩個星期的時間去考慮美國是否對伊朗進行軍事介入。 這與他日前要求伊朗無條件投降的說法，在語調上有了很大的改變。 美國方面仍舊表示對伊朗談判的大門是敞開的。 川普的做法也為伊朗政府中的溫和派... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-er-shi-131944268) |
| 2025-06-19 | 六月十九日，粵語和普通話節目一覽表 | 德克薩斯州參議員特德·克魯茲曾經參加過2016年的總統選舉。 這位1971年出生的古巴後裔在外交政策上是共和黨內絕對的鷹派，尤其是在支持以色列上更加如此。 而前福克斯黃金時段的主持人、目前是自媒體人的塔克·卡爾森在保守派中有廣泛的影響。 2024年的總統大選... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-jiu-131863193) |
| 2025-06-19 | 廣告一下：這個視頻的粵語配音版今明兩天在粵讀天下播出 |  | n | [post](https://www.patreon.com/u80682909/posts/guang-gao-yi-xia-131822596) |
| 2025-06-19 | 六月十八日，粵語和普通話節目一覽表 | 6月13號，以色列發動咗代號「雄獅崛起」嘅秘密打擊行動，未有越境就已經精準摧毀咗伊朗嘅核心軍事、核能同指揮系統，重創伊朗高層對自己安全體系嘅信心。今次行動建立喺多年滲透基礎上，透過遠程遙控武器喺伊朗境內發動攻擊，成功斬首多名重要將領同核科學家，配合戰略欺騙同... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-ba-131822430) |
| 2025-06-18 | 六月十七日，粵語和普通話節目一覽表 | 以色列與伊朗之間的戰爭繼續升級。 隨著伊朗防空系統的破壞、盟友缺席以及導彈庫存減少，伊朗神權政府正面臨著前所未有的壓力。 華爾街日報得到獨家消息，為了避免進一步危機，德黑蘭正在尋求通過談判為局勢找到出路，主動試圖在核問題上與川普政府達成協定。  曾幾何時，伊... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-qi-131742446) |
| 2025-06-17 | 六月十六日，粵語和普通話節目一覽表 | 為紀念美國陸軍建軍250週年，川普總統週六在華盛頓主持了一場盛大的軍事閱兵式，展示美軍輝煌歷史與強大力量，並表達對軍人犧牲精神的高度敬意。儘管活動期間國內面臨移民爭議、街頭抗議不斷，國際上中東局勢也持續緊張，閱兵仍在嚴密安保和大批的支持下順利舉行。 美國陸軍... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-liu-131664305) |
| 2025-06-12 | 六月十二日，粵語和普通話節目一覽表 | 印度航空公司一架波音787客機在起飛后在印度西部的居民區墜毀，機上二百四十二人，無人生還。 地面上的居民區損失慘重。 在中美倫敦會談後，川普政府再次宣佈與中國達成貿易協定。 川普在 Truth Social 上表示，「我們與中國的協議已經達成，只等我和習近平... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-er-131345542) |
| 2025-06-12 | 六月十一日，粵語和普通話節目一覽表 | 在經歷多輪摩擦與對峙后，美國與中國終於邁出緩和貿易緊張局勢的關鍵一步。 雙方在倫敦談判中達成初步協定，擬解決稀土出口等核心問題，為全球兩大經濟體之間的關鍵商品流通打開通道。 這一「框架協定」雖仍待兩國領導人批准，但已為動蕩的貿易關係帶來一線曙光。  釤元素正... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-yi-131308897) |
| 2025-06-11 | 六月十日，粵語和普通話節目一覽表 | 美國與中國的高級代表團正在論壇緊鑼密鼓地談判貿易關係。 而新的美中關係正在重塑香港的未來。 新聞網站CAN的報導說，經濟學家警告，隨著中美之間的緊張關係不斷加劇，香港未來最可行的發展路徑可能是加大其在中國的優勢。  加州洛杉磯反對移民執法的示威中的暴力不斷升... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-shi-ri-131233654) |
| 2025-06-09 | 六月九日，粵語和普通話節目一覽表 | 正在洛杉磯發生的，以支援移民為開始的示威活動逐漸上升為帶有暴力色彩的行動。 示威者堵塞了當地主要的交通幹道，並且焚燒了多輛汽車。 我們先來看看紐約郵報著名調查記者Miranda Devine的評論。 川普政府已經出動了兩千名國民警衛隊的軍人前往洛杉磯維持秩序... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-jiu-ri-131116742) |
| 2025-06-06 | 六月五日，粵語和普通話節目一覽表 | 川普總統支援的“巨集大而美麗”的稅收與預演演算法案，將會進一步提高美國的債務。 幾位工業與金融界的大佬最近不斷警告，美國政府這種花錢的方式，將導致債務危機。 這些人裡面包括不久前還與川普關係形同家人的特斯拉老闆馬斯克，還有號稱股神的巴菲特，以及摩根大通的總裁... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-wu-ri-yu-130849973) |
| 2025-06-05 | 六月四日，粵語和普通話節目一覽表 | 在天安門屠殺三十六周年的紀念日，美國國務卿盧比奧發表聲明。 他說，中共如今仍然在掩蓋事實，但是世界不會遺忘。  美國的布萊德利基金會將今年的榮譽獎項辦法給仍然在監獄中的香港蘋果日報老闆黎智英，表彰他為新聞自由做出的傑出貢獻。 週二，在美國指南針研究所舉辦的晚... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-si-ri-yu-130766092) |
| 2025-06-03 | 六月三日，粵語和普通話節目一覽表 | 烏克蘭上週末用無人機突襲俄國在西伯利亞的轟炸機基地，俄方損失了數十家飛機。 白宮表示，對烏克蘭這次突襲預先並不知情。 美國廣播公司ABC採訪烏克蘭總統澤連斯基。 他表示，如果莫斯科不停止攻勢，烏克蘭的襲擊會繼續。 華爾街日報的獨家消息透露，習近平已經對負責貿... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-san-ri-130630780) |
| 2025-06-03 | 六月二日，粵語和普通話節目一覽表 | 繼上週五川普在社交媒體上批評中國不遵守協定的批評之後，美國財政部長貝森特周日接受CBS電視的採訪。 他說，美國並不想與中國脫鉤，而是要降低風險。 他透露，川普總統會在近日與習近平主席通話來討論關稅協定。 美國長期依賴來自中國的稀土供應。 而在中國早前突然對稀... | n | [post](https://www.patreon.com/u80682909/posts/liu-yue-er-ri-yu-130597556) |
### Episodes 2025-05

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-05-29 | 五月二十九日，粵語和普通話節目一覽表 | 今天的節目有三篇與美國最近的局勢發展相關的文章。 之後我們再聚焦民主黨爭取奪回白宮的一些舉措。 最後，我們來看看聯邦調查局副局長透露的關於愛潑斯坦自殺事件的新消息。 先來看一條新聞。 先來看一條突發新聞。 週三，位於首都華盛頓特區的美國聯邦貿易法院裁定，川普... | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-ri-130231782) |
| 2025-05-29 | 五月二十八日，粵語和普通話節目一覽表 | 今天的節目我們會首先關注一系列與美國的外交和軍事政策有關的話題。 之後會為大家介紹川普政府新的學生簽證政策考慮。 最後，我們看看曾經主管政府效率部的馬斯克對眾議院通過的預算與稅收法案有什麼看法。 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-ba-130182258) |
| 2025-05-27 | 五月二十七日，粵語和普通話節目一覽表 | 今天的節目先為大家報告一條突發消息。 根據從美國國務院裡面透露出來的一份電報，川普政府已經下令駐外使領館暫停為發放學生簽證所進行的面談。 未來申請到美國留學的學生的社交媒體帳戶將遭到審查。  美國總統川普與俄羅斯總統普京之間的關係正在下滑。 川普在2024年... | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-qi-130044904) |
| 2025-05-27 | 五月二十六日，粵語和普通話節目一覽表 | 上週五下午四點半，地處白宮西翼行政大樓的國家安全委員會一百多工作人員突然接到通知，讓他們清理好本人的物品，五點之前全部離開工作崗位。 來看看華盛頓觀察報對這一事件的報導。 削減國家安全委員會並非突然的舉動，而是早有跡象。 在削減前一個星期，川普第一任的國安顧... | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-ri-129994802) |
| 2025-05-23 | 五月二十三日，粵語和普通話節目一覽表 | 在經歷了數日馬拉松式談判和黨內劇烈博弈後，美國國會眾議院於週四清晨以一票之差通過了一項涵蓋特朗普核心政策議程的龐大立法案，正式拉開與參議院就白宮政策路線展開激烈角力的序幕。這項被川普總統稱作《一項又大又漂亮的法案》的議案，集結了減稅、邊境安全、醫保改革等多項保守派優先事項，不僅標誌著議長邁克·約翰遜的一次政治突破，也為特朗普外來紀念的政策奠定基礎。民主黨全體投下反對票，警告該法案將對數百萬美國低收入者造成災難性衝擊。 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-ri-129684062) |
| 2025-05-22 | 五月二十二日，粵語和普通話節目一覽表 | 今天的節目聚焦美國政壇與社會的深層變局，從總統健康引發的風暴，到AI時代對教育與民主制度的挑戰，再到政策智庫與外交衝突所揭示的權力重組。 拜登健康問題引起的政治風波持續發酵，一場關於權力、媒體與民主本質的深層鬥爭正在上演。 今天為大家帶來的第一篇文章來自《U... | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-er-129629050) |
| 2025-05-21 | 五月二十一日，粵語和普通話節目一覽表 | 拜登健康狀況引發的質疑正持續在美國政壇發酵，隨著事件內幕不斷爆出，這已經成為民主黨執政危機的核心。今天為大家帶來Politico和紐約時報的兩篇深度報導。Politico揭露了總統身邊的政治幕僚如何隱瞞真相、操縱輿論。紐約時報則將焦點轉向整個民主黨，直指問題不止拜登一人，而是整個體系的縱容與否認。隨著內幕不斷曝光，這場政治風暴愈演愈烈。上面的这些报道看起来犹如昔日的好莱坞大片。 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-yi-129518443) |
| 2025-05-20 | 五月二十日，粵語和普通話節目一覽表 | 最近一周美國媒體上最引人注目的消息集中關注的是前總統拜登。 CNN的主持人傑克塔珀本周將出版名為《原罪》的新書，揭露拜登在任期間身體與精神狀況的衰退。 有趣的是，塔珀在選舉期間，一直是拜登和民主黨最有激情的辯護者之一。 他如今的做法，雖然為許多媒體人所不齒，... | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-shi-ri-129430831) |
| 2025-05-19 | 五月19日粵語、普通話節目一覽表 |  | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-19ri-yue-129339793) |
| 2025-05-16 | 五月十七日，粵讀天下和讀報 |  | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-qi-ri-129166010) |
| 2025-05-16 | 五月十六日，粵語和普通話節目一覽表 | 今天節目中最重要的內容，全世界都在矚目的俄羅斯與烏克蘭週四在土耳其的會談，因為普京總統拒絕出席而預期大降。 正在中東訪問的川普總統早前曾經暗示，他有可能出席。 但是外界認為普京的決定也導致了川普不會改變行程去參加。 澤連斯基總統已經達到土耳其，美國國務卿盧比奧也已經來到，但是俄國只派出了一個比較低級的代表團。 這一切給俄烏戰爭的前景帶來了變數。 來看看NBC新聞從現場發來的報導。 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-liu-129109507) |
| 2025-05-15 | 五月十五日粵語和普通話節目一覽表 | 今天的節目，我們仍舊首先聚焦川普總統的中東之行。 在沙特阿拉伯度過緊張的一天之後，川普來到了卡塔爾，談妥萬億經濟計劃。 按照白宮公佈的計劃，川普的下一站是阿聯酋。 而媒體都在猜測，總統是否會突發奇想，加入週四在土耳其舉行的俄烏談判。 目前來看，國務卿盧比奧將在這次會議中代表美國。 我們今天選擇了英文媒體上的多篇深入報導與分析。 我們先來看看週二川普總統在沙美投資論壇上重要講話中一個關鍵的片段。 他說，未來的中東將由商業而非混亂來定義，出口的是技術而非恐怖主義。 這番講話為美國與中東和西亞穆斯林國家的關係定下了基調。 英國的觀察家雜誌刊登了國際問題專家丹尼爾·麥卡錫的文章，分析了川普與中東國家的關係。 他指出，過去自由派與新保守主義者的共識是推動外交上的道德主義，而無論是民主黨還是共和黨在中東都失敗了。 川普正在使用他在商界和競選中使用過的全部手段來推動中東的和平與發展。 華盛頓郵報記者從沙烏地阿拉伯首都利雅德發出的報導，比較全面地總結了川普訪問第一天的活動，包括向宿敵伊朗伸出橄欖枝。 伊朗方面也進行了回應。 伊朗官員透露，他們提出要建立一個引入美國資本並有其它阿拉伯國家參與的聯合核濃縮專案，作為對華盛頓要求其拆除核專案的替代方案。 川普政府對來自中國的價值八百美元以下的商品關稅下調指百分之五十四。 商業快遞的包裹關稅從百分之一百四十五下降到百分之三十。 下面是CNN的報導。 達沃斯論壇的創始人克勞斯·施瓦布不久前辭職。 華爾街日報的一篇調查報導，揭露了其中驚人的黑幕。 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-wu-ri-129021624) |
| 2025-05-13 | 五月十三日，粵語和普通話節目一覽表 | 今天節目中最重要的內容，就是川普總統週一在白宮記者會中關於美國與中國達成短期的貿易協定，以及聯邦政府干預藥品價格的消息。 下面我們先來看看川普總統的這場記者會。 我們挑選出了這個長達一小時十五分鐘的記者會中的主要部分進行中文配音，以方便大家的理解。 希望觀看視頻原文的觀眾，請上白宮的新聞網站或者白宮的油管網站。 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-san-128846305) |
| 2025-05-12 | 五月十二日，粵語和普通話節目一覽表 |  | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-shi-er-ri-128764575) |
| 2025-05-09 | 五月九日粵語、普通話節目列表 | 粵讀天下 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-jiu-ri-yu-128528679) |
| 2025-05-08 | 五月八日粵語、普通話節目列表 |  | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-ba-ri-yue-128443120) |
| 2025-05-07 | 五月七日粵語和普通話節目 | 在哈馬斯發動對以色列平民的屠殺之後，哈佛大學以及多家美國名校出現了反猶的浪潮。 猶太學生被公開侮辱的事情時有發生。 哈佛當時的校長蓋伊在國會聽證時不肯明確表態，輿論大嘩，最終導致校長辭職。 哈佛神學院的訪問學者、猶太教拉比大衛·沃爾比在自由媒體雜誌上發表文章，描述了他在哈佛的親身經歷。 川普政府繼續推動大規模改革。 美國國防部長赫格塞斯週一宣佈，要大量削減軍隊中高級將領的人數。 下面是Politico的報導。 德國議會投票選擇總理，梅爾茨在第一輪中出人意料地沒能獲得足夠票數通過，第二輪投票才通過任命。 這暴露了他的執政聯盟內部的衝突。 來看CNN的報導。 在二月份選舉中獲得21%選票的德國選擇黨被梅爾茨排除在執政聯盟之外。 不僅如此，德國的憲法保衛局趕在新政府上臺之前，將選擇黨定義為極端主義組織。 選擇黨已經向法院提起訴訟。 下面是法新社的報導。 華爾街日報的一篇新聞調查揭示了中國在西藏如何進行監控。 一位年輕藏族女子因為展示達賴喇嘛的照片被監禁了三年。 | y | [post](https://www.patreon.com/u80682909/posts/wu-yue-qi-ri-yue-128363893) |
| 2025-05-05 | 五月五日普通話節目 |  | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-wu-ri-pu-128250618) |
| 2025-05-05 | 五月五日粵語節目 |  | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-wu-ri-yue-128250351) |
| 2025-05-02 | 粵讀天下：中情局在中國公開招募間諜 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-128034833) |
| 2025-05-02 | 五月二日普通話節目 |  | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-ri-pu-127986928) |
| 2025-05-02 | 五月二日粵語節目 |  | n | [post](https://www.patreon.com/u80682909/posts/wu-yue-er-ri-yue-127986758) |
| 2025-05-01 | 普通話節目：2025年5月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-127900444) |
| 2025-05-01 | 粵語節目：2025年5月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-127900071) |
### Episodes 2025-04

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-04-30 | 普通話節目：2025年4月30日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-127811231) |
| 2025-04-30 | 粵語節目：2025年4月30日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-127810959) |
| 2025-04-29 | 普通話節目：2025年4月29日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-127731785) |
| 2025-04-29 | 粵語節目：2025年4月29日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-127731589) |
| 2025-04-28 | 普通話節目：2025年4月28日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-127654724) |
| 2025-04-28 | 粵語節目：2025年4月28日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-127654539) |
| 2025-04-28 | 袁弓夷、龔小夏節目：2025年4月28日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-127654348) |
| 2025-04-25 | 普通話節目：2025年4月25日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-127434584) |
| 2025-04-25 | 粵語節目：2025年4月25日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-127434234) |
| 2025-04-24 | 普通話節目：2025年4月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-127368604) |
| 2025-04-24 | 粵語節目：2025年4月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-127368375) |
| 2025-04-23 | 普通話節目：2025年4月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-127280028) |
| 2025-04-23 | 粵語節目：2025年4月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-127279814) |
| 2025-04-22 | 普通話節目：2025年4月22日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-127206458) |
| 2025-04-22 | 粵語節目：2025年4月22日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-127206034) |
| 2025-04-21 | 普通話節目：2025年4月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-127129887) |
| 2025-04-21 | 粵語節目：2025年4月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-127129605) |
| 2025-04-19 | 粵讀天下：2025年4月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-126997323) |
| 2025-04-18 | 普通話節目：2025年4月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-126931678) |
| 2025-04-18 | 粵語節目：2025年4月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-126931397) |
| 2025-04-17 | 普通話節目：2025年4月17 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-126858080) |
| 2025-04-17 | 粵語節目：2025年4月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-126857859) |
| 2025-04-16 | 普通話節目：2025年4月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-126785469) |
| 2025-04-16 | 粵語節目：2025年4月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-126785271) |
| 2025-04-15 | 普通話節目：2025年4月15日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-126706015) |
| 2025-04-15 | 粵語節目：2025年4月15日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-126705756) |
| 2025-04-14 | 普通話節目：2025年4月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-126628219) |
| 2025-04-14 | 粵語節目：2025年4月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-126628047) |
| 2025-04-11 | 普通話節目：2025年4月11日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-126432025) |
| 2025-04-10 | 普通話節目：2025年4月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-126358872) |
| 2025-04-10 | 粵語節目：2025年4月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-126358633) |
| 2025-04-09 | 粵語節目：2025年4月9日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-126276330) |
| 2025-04-08 | 粵語節目：2025年4月8日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-126205668) |
| 2025-04-08 | 普通話節目：2025年4月8日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-126205206) |
| 2025-04-07 | 普通話節目：2025年4月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-126123192) |
| 2025-04-07 | 粵語節目：2025年4月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-126122863) |
| 2025-04-04 | 普通話節目：2024年4月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-125914961) |
| 2025-04-04 | 粵語節目：2025年4月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-125914630) |
| 2025-04-03 | 粵語節目：2025年4月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-125830280) |
| 2025-04-03 | 普通話節目：2025年4月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-125830013) |
| 2025-04-02 | 粵語節目：2025年4月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-125759320) |
| 2025-04-02 | 普通話節目：2025年4月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/pu-tong-hua-jie-125759011) |
| 2025-04-01 | 國語節目：2025年4月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-125680575) |
| 2025-04-01 | 粵語節目：2024年4月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-125680161) |
### Episodes 2025-03

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-03-31 | 粵語節目：2025年3月31日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-125581509) |
| 2025-03-31 | 國語節目：2025年3月31日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-125581287) |
| 2025-03-28 | 3月28日國語節目 |  | n | [post](https://www.patreon.com/u80682909/posts/3yue-28ri-guo-yu-125367634) |
| 2025-03-28 | 2025年3月28日粵語節目 |  | n | [post](https://www.patreon.com/u80682909/posts/2025nian-3yue-yu-125367390) |
| 2025-03-27 | 國語2025年3月27日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-2025nian-125289581) |
| 2025-03-26 | 粵語節目：2025年3月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-jie-mu-125208431) |
| 2025-03-26 | 國語節目：2025年3月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-125208217) |
| 2025-03-25 | 粵讀天下頻道2025年3月25日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-125128670) |
| 2025-03-24 | 袁弓夷、龔小夏節目：2025年3月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-125066603) |
| 2025-03-24 | 每日讀報2025年3月24日節目表 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-mu-125051229) |
| 2025-03-24 | 粵讀天下2025年3月24日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-125050877) |
| 2025-03-21 | 粵讀天下：2025年3月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-124874219) |
| 2025-03-21 | 國語每日讀報：2025年3月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-124874053) |
| 2025-03-21 | 袁弓夷、龔小夏節目：2025年3月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-124873819) |
| 2025-03-19 | 粵讀天下：2025年3月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-124710440) |
| 2025-03-19 | 國語每日讀報：2025年3月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-124710327) |
| 2025-03-18 | 粵讀天下：2025年3月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-124628224) |
| 2025-03-18 | 國語每日讀報：2025年3月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-124628120) |
| 2025-03-17 | 粵讀天下：2025年3月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-124550906) |
| 2025-03-17 | 國語每日讀報：2025年3月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-124550677) |
| 2025-03-16 | 袁弓夷、龔小夏節目：2025年3月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-124526747) |
| 2025-03-14 | 國語每日讀報：2025年3月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-124349352) |
| 2025-03-14 | 粵讀天下：2025年3月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-124349116) |
| 2025-03-13 | 粵讀天下：2025年3月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-124270965) |
| 2025-03-13 | 每日讀報：2025年3月十三日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-ri-124270869) |
| 2025-03-12 | 粵讀天下：2025年3月12日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-124197863) |
| 2025-03-12 | 國語每日讀報：2025年3月12日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-124197734) |
| 2025-03-11 | 粵讀天下：2025年3月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-124121453) |
| 2025-03-11 | 國語每日讀報：2025年3月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-124121269) |
| 2025-03-10 | 粵讀天下：2025年3月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-124041761) |
| 2025-03-10 | 國語每日讀報：2025年3月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-124041576) |
| 2025-03-07 | 袁弓夷、龔小夏節目：2025年3月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-123849686) |
| 2025-03-07 | 粵讀天下：2025年3月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-123843424) |
| 2025-03-07 | 國語每日讀報：2025年3月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-123843311) |
| 2025-03-06 | 粵讀天下：2025年3月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-123772134) |
| 2025-03-06 | 國語每日讀報：2025年3月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-123771992) |
| 2025-03-05 | 袁弓夷、龔小夏節目：2025年3月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-123697829) |
| 2025-03-05 | 粵讀天下：2025年3月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-123692318) |
| 2025-03-05 | 國語每日讀報：2025年3月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-123692208) |
| 2025-03-04 | 粵讀天下：2025年3月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-123612761) |
| 2025-03-04 | 國語每日讀報：2025年3月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-123612622) |
| 2025-03-03 | 袁弓夷、龔小夏節目：2025年3月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-123531466) |
| 2025-03-03 | 國語每日讀報：2025年3月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-123523603) |
| 2025-03-03 | 粵讀天下：2025年3月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-123523364) |
| 2025-03-02 | 袁弓夷、龔小夏節目：2025年3月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-123456810) |
| 2025-03-02 | 袁弓夷、龔小夏節目：2025年3月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-123456721) |
### Episodes 2025-02

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-02-28 | 國語每日讀報：2025年2月28日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-123322364) |
| 2025-02-28 | 粵讀天下：2025年2月28日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-123322204) |
| 2025-02-27 | 粵讀天下：2025年2月27日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-123226617) |
| 2025-02-27 | 國語每日讀報：2025nian2月27日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-123226469) |
| 2025-02-26 | 袁弓夷、龔小夏節目：2025年2月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-123162659) |
| 2025-02-26 | 國語每日讀報：2025年2月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-123147075) |
| 2025-02-26 | 粵讀天下：2025年2月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-123146951) |
| 2025-02-25 | 國語每日讀報：2025年2月25日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-123070718) |
| 2025-02-24 | 袁弓夷、龔小夏節目：2025年2月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-122992688) |
| 2025-02-24 | 國語每日讀報：2025年2月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-122992579) |
| 2025-02-24 | 粵讀天下：2025年2月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122992417) |
| 2025-02-21 | 袁弓夷、龔小夏節目：2025年2月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-122779616) |
| 2025-02-21 | 粵讀天下：2025年2月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122773735) |
| 2025-02-21 | 國語每日讀報：2025年2月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-122773624) |
| 2025-02-20 | 國語每日讀報：2025年2月20日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-122700509) |
| 2025-02-20 | 粵讀天下：2025年2月20日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122700378) |
| 2025-02-19 | 粵讀天下：2025年2月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122620159) |
| 2025-02-19 | 國語每日讀報：2025年2月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-122620024) |
| 2025-02-18 | 國語每日讀報：2025年2月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-122551566) |
| 2025-02-18 | 粵讀天下：2025年2月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122551382) |
| 2025-02-17 | 袁弓夷、龔小夏節目：2025年2月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-122476407) |
| 2025-02-17 | 國語每日讀報：2025年2月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-122476298) |
| 2025-02-17 | 粵讀天下：2025年2月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122476160) |
| 2025-02-16 | 袁弓夷、龔小夏節目：2025年2月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-122407137) |
| 2025-02-14 | 粵讀天下特別節目：美國副總統萬斯在慕尼黑的國際安全會議上講話 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122290910) |
| 2025-02-14 | 國語每日讀報：2024年2月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-122269905) |
| 2025-02-14 | 粵讀天下：2025年2月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122269783) |
| 2025-02-13 | 粵讀天下：2025年2月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122193773) |
| 2025-02-13 | 國語每日讀報：2025年2月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-122193548) |
| 2025-02-12 | 粵讀天下：2025年2月12日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122120974) |
| 2025-02-12 | 國語每日讀報：2025年2月12日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-122120856) |
| 2025-02-11 | 每日讀報：2025年2月11日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-122037648) |
| 2025-02-11 | 粵讀天下：2025年2月11日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-122037507) |
| 2025-02-10 | 袁弓夷、龔小夏節目：2025年2月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-121926963) |
| 2025-02-10 | 粵讀天下：2025年2月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-121926622) |
| 2025-02-07 | 粵讀天下：2025年2月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-121723844) |
| 2025-02-07 | 國語每日讀報：2025年2月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-121723719) |
| 2025-02-07 | 袁弓夷、龔小夏節目：2025年2月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-121723510) |
| 2025-02-06 | 國語每日讀報：2025年2月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-121647972) |
| 2025-02-06 | 粵讀天下：2025年2月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-121647825) |
| 2025-02-05 | 國語每日讀報：2025年2月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-121568862) |
| 2025-02-05 | 粵讀天下：2025年2月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-121568746) |
| 2025-02-04 | 國語每日讀報：2025年2月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-121491793) |
| 2025-02-04 | 粵讀天下：2025年2月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-121491615) |
| 2025-02-03 | 袁弓夷、龔小夏節目：2025年2月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-121414533) |
| 2025-02-03 | 粵讀天下：2025年2月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-121405218) |
| 2025-02-03 | 國語每日讀報：2025年2月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-121405105) |
| 2025-02-02 | 袁弓夷、龔小夏節目：2025年2月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-121351785) |
### Episodes 2025-01

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2025-01-23 | 粵讀天下：2025年1月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-120621152) |
| 2025-01-23 | 國語每日讀報：2025年1月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-120621039) |
| 2025-01-23 | 粵讀天下：2025年1月22日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-120620863) |
| 2025-01-23 | 國語每日讀報：2025年1月22日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-120620717) |
| 2025-01-21 | 粵讀天下：2025年1月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-120462624) |
| 2025-01-21 | 國語每日讀報：2025年1月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-120462502) |
| 2025-01-20 | 國語每日讀報：2025年1月20日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-120421448) |
| 2025-01-17 | 袁弓夷、龔小夏節目：2025年1月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-120199988) |
| 2025-01-17 | 粵讀天下：2025年1月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-120199774) |
| 2025-01-17 | 國語每日讀報：2025年1月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-120199619) |
| 2025-01-16 | 每日讀報：2025年1月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-120120617) |
| 2025-01-16 | 粵讀天下：2025年1月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-120120487) |
| 2025-01-15 | 袁弓夷、龔小夏節目：2025年1月15日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-120059573) |
| 2025-01-15 | 國語每日讀報：2025年1月15日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-120052373) |
| 2025-01-15 | 粵讀天下：2025年1月15日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-120052217) |
| 2025-01-14 | 國語每日讀報：2025年1月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-119983807) |
| 2025-01-13 | 粵讀天下：2025年1月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119912686) |
| 2025-01-13 | 國語每日讀報：2025年1月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-119912548) |
| 2025-01-13 | 袁弓夷、龔小夏節目：2025年1月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-119912382) |
| 2025-01-10 | 粵讀天下：2025年1月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119708532) |
| 2025-01-10 | 國語每日讀報：2025年1月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-119708441) |
| 2025-01-09 | 國語每日讀報：2025年1月9日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-119640777) |
| 2025-01-09 | 粵讀天下：2025年1月9日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119640664) |
| 2025-01-08 | 袁弓夷、龔小夏節目：2025年1月8日 |  | n | [post](https://www.patreon.com/u80682909/posts/yuan-gong-yi-xia-119573205) |
| 2025-01-08 | 國語每日讀報：2025年1月8日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-119573122) |
| 2025-01-08 | 粵讀天下：2025年1月8日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119573001) |
| 2025-01-07 | 國語每日讀報：2025年1月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-119499157) |
| 2025-01-06 | 國語每日讀報：2025年1月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-119415937) |
| 2025-01-06 | 粵讀天下：2025年1月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119415793) |
| 2025-01-03 | 國語每日讀報：2025年1月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-119223243) |
| 2025-01-02 | 國語每日讀報：2025年1月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-119150543) |
| 2025-01-02 | 粵讀天下：2025年1月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119150394) |
| 2025-01-01 | 粵讀天下：2025年1月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119084832) |
| 2025-01-01 | 每日讀報：2025年1月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-119084632) |
### Episodes 2024-12

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-12-31 | 粵讀天下：奧巴馬打造的宣傳機器如何被摧毀 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-119050891) |
| 2024-12-30 | 國語每日讀報：2024年12月30日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-118946627) |
| 2024-12-30 | 粵讀天下：2024年12月30日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118946517) |
| 2024-12-27 | 粵讀天下：2024年12月27日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118773166) |
| 2024-12-27 | 國語每日讀報：2024年12月27日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-118773113) |
| 2024-12-25 | 每日讀報特別節目——陶瑞采访林培瑞，談美國大學中的DEI文革 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-te-118687830) |
| 2024-12-25 | 粵讀天下平安夜特別節目——監獄外的守望 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118659396) |
| 2024-12-25 | 國語平安夜特別節目——監獄外的守望 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-ping-ye-118659244) |
| 2024-12-25 | 粵讀天下平安夜特別節目——監獄外的守望 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118659175) |
| 2024-12-24 | 粵讀天下：2024nian12月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118610770) |
| 2024-12-24 | 每日讀報：2024年12月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-118610688) |
| 2024-12-23 | 粵讀天下：2024年12月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118537645) |
| 2024-12-23 | 每日讀報：2024年12月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-118537546) |
| 2024-12-20 | 粵讀天下：2024年12月20日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118359199) |
| 2024-12-20 | 國語每日讀報：2024年12月20日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-118359113) |
| 2024-12-19 | 粵讀天下：2024年12月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118286911) |
| 2024-12-19 | 國語每日讀報：2024年12月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-118286759) |
| 2024-12-18 | 國語每日讀報：2024年12月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-118229907) |
| 2024-12-18 | 粵讀天下：2024年12月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118229730) |
| 2024-12-17 | 國語每日讀報：2024年12月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-118154606) |
| 2024-12-17 | 粵讀天下：2024年12月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-118154480) |
| 2024-12-16 | 國語每日讀報：2024年12月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-118083169) |
| 2024-12-13 | 國語每日讀報：2024年12月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-117896304) |
| 2024-12-13 | 粵讀天下：2024年12月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-117896180) |
| 2024-12-12 | 粵讀天下：2024nian12月12日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-117825551) |
| 2024-12-12 | 每日讀報：2024年12月12日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-117825419) |
| 2024-12-11 | 粵讀天下：2024年12月11日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-117760017) |
| 2024-12-11 | 國語每日讀報：2024年12月11日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-117759918) |
| 2024-12-10 | 國語每日讀報：2024年12月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-117689675) |
| 2024-12-10 | 粵讀天下：2024年12月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-117689463) |
| 2024-12-09 | 粵讀天下：2024年12月9日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-117622693) |
| 2024-12-09 | 國語每日讀報：2024年12月9日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-117622560) |
| 2024-12-06 | 每日讀報：2024年12月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-117438687) |
| 2024-12-06 | 粵讀天下：2024年12月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-117438517) |
| 2024-12-05 | 粵讀天下：2024年12月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-117372866) |
| 2024-12-05 | 國語每日讀報：2024年12月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-117365189) |
| 2024-12-04 | 國語版每日讀報：2024年12月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-ban-mei-117295478) |
| 2024-12-04 | 粵讀天下：2024年12月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-117287651) |
| 2024-12-03 | 國語每日讀報：2024年12月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-117216307) |
| 2024-12-03 | 粵讀天下：2024年12月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-117216014) |
| 2024-12-02 | 國語每日讀報：2024年12月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-117151734) |
| 2024-12-02 | 粵讀天下頻道開通：2024年12月2日節目 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-du-tian-xia-117151150) |
### Episodes 2024-11

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-11-28 | 每日讀報感恩節特別節目 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-en-116887220) |
| 2024-11-27 | 每日讀報：2024年11月27日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-116819653) |
| 2024-11-26 | 每日讀報：2024年11月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-116749321) |
| 2024-11-25 | 每日讀報：2024年11月25日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-116689945) |
| 2024-11-22 | 每日讀報節目：2024年11月22日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-mu-116505947) |
| 2024-11-21 | 每日讀報：2024年11月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-116438324) |
| 2024-11-20 | 每日讀報：2024年11月20日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-116376638) |
| 2024-11-19 | 每日讀報：2024年11月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-116301640) |
| 2024-11-18 | 每日讀報：2024年11月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-116240059) |
| 2024-11-15 | 每日讀報：2024年11月15日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-116059323) |
| 2024-11-14 | 每日讀報：2024年11月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-115992154) |
| 2024-11-13 | 每日讀報：2024年11月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-115918004) |
| 2024-11-12 | 每日讀報：2024年11月12日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-115854892) |
| 2024-11-11 | 每日讀報：2024年11月11日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-115782372) |
| 2024-11-05 | 每日讀報：2024年11月五日——大選日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-wu-115408436) |
| 2024-11-01 | 每日讀報：2024年11月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-115148859) |
### Episodes 2024-10

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-10-31 | 每日讀報：2024年10月31日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-115074948) |
| 2024-10-30 | 每日讀報：2024年10月30日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-115002976) |
| 2024-10-29 | 每日讀報：2024年10月29日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114935136) |
| 2024-10-28 | 每日讀報：2024年10月28日 |  | y | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114863021) |
| 2024-10-25 | 每日讀報：2024年10月25日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114689442) |
| 2024-10-24 | 每日讀報：2024年10月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114621766) |
| 2024-10-23 | 每日讀報：2024年10月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114553890) |
| 2024-10-22 | 每日讀報：2024年10月22日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114490804) |
| 2024-10-21 | 每日讀報：2024年10月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114420056) |
| 2024-10-18 | 每日讀報：2024年10月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114240579) |
| 2024-10-17 | 李南央和龔小夏每周三的政論節目，2024年10月16日。 |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-he-114176780) |
| 2024-10-17 | 每日讀報：2024年10月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114176685) |
| 2024-10-16 | 每日讀報：2024年10月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114108266) |
| 2024-10-15 | 每日讀報：2024年10月15日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-114042101) |
| 2024-10-14 | 國語每日讀報：2024年10月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113976899) |
| 2024-10-11 | 國語每日讀報：2024年10月11日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113803906) |
| 2024-10-10 | 國語每日讀報：2024年10月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113738218) |
| 2024-10-09 | 國語每日讀報：2024年10月9日 |  | y | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113671176) |
| 2024-10-08 | 國語每日讀報：2024年10月8日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113602251) |
| 2024-10-07 | 國語每日讀報：2024年10月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113536354) |
| 2024-10-04 | 國語每日讀報：2024年10月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113353780) |
| 2024-10-03 | 國語每日讀報：2024年10月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113285915) |
| 2024-10-02 | 國語每日讀報節目：2024年10月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113197021) |
| 2024-10-01 | 國語每日讀報：2024年10月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113139792) |
### Episodes 2024-09

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-09-30 | 國語每日讀報：2024年9月30日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-113064228) |
| 2024-09-27 | 國語每日讀報：2024年9月27日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-112876954) |
| 2024-09-26 | 國語每日讀報：2024年9月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-112806173) |
| 2024-09-25 | 國語每日讀報：2024年9月25日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-112741715) |
| 2024-09-24 | 國語每日讀報：2024年9月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-112672982) |
| 2024-09-23 | 國語每日讀報：2024年9月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-112604210) |
| 2024-09-20 | 每日讀報：2024年9月20日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-112425779) |
| 2024-09-19 | 國語節目：李南央龔小夏周三時評 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-112361883) |
| 2024-09-19 | 國語每日讀報：2024年9月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-112361781) |
| 2024-09-18 | 國語每日讀報：2024年9月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-112298330) |
| 2024-09-17 | 國語每日讀報：2024年9月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-112230512) |
| 2024-09-16 | 國語每日讀報：2024年9月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-112161558) |
| 2024-09-13 | 國語每日讀報：2024年9月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-111985063) |
| 2024-09-11 | 國語每日讀報：2024年9月11日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-111851042) |
| 2024-09-10 | 國語每日讀報：2024年9月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-111785318) |
| 2024-09-09 | 國語每日讀報：2024年9月9日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-111720803) |
| 2024-09-06 | 國語每日讀報：2024年9月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-111546844) |
| 2024-09-05 | 國語每日讀報：2024年9月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-111473199) |
| 2024-09-04 | 國語每日讀報：2024年9月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-111413568) |
| 2024-09-03 | 國語每日讀報：2024年9月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-111341260) |
### Episodes 2024-08

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-08-29 | 國語每日讀報：2024年8月29日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-111011980) |
| 2024-08-29 | 國語節目：與經濟學家和漫畫家李少民對談 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-yu-110991002) |
| 2024-08-28 | 每日讀報：2024年8月28日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-110947375) |
| 2024-08-23 | 國語每日讀報：2024年8月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-110637462) |
| 2024-08-22 | 國語每日讀報：2024年8月22日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-110579589) |
| 2024-08-21 | 國語——每日讀報，2024年8月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-110514480) |
| 2024-08-20 | 國語節目——每日讀報：2024年8月20日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-110450256) |
| 2024-08-19 | 國語節目——每日讀報，2024年8月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-110386257) |
| 2024-08-16 | 國語節目——每日讀報，2024年8月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-110216241) |
| 2024-08-15 | 國語節目——每日讀報，2024年8月15日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-110152608) |
| 2024-08-14 | 國語節目：李南央龔小夏周三時政評論 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-110131211) |
| 2024-08-14 | 國語節目：每日讀報，2024年8月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-110093912) |
| 2024-08-12 | 國語節目每日讀報：2024年8月12日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-109948304) |
| 2024-08-09 | 國語每日讀報節目：2024年8月9日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-109777615) |
| 2024-08-08 | 國語節目：李南央龔小夏周三時政評論第41期 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-109707806) |
| 2024-08-08 | 國語節目：每日讀報——2024年8月8日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-109707586) |
| 2024-08-06 | 國語節目：每日讀報——2024年8月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-109573462) |
| 2024-08-02 | 國語每日讀報：2024年8月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-109324131) |
| 2024-08-01 | 國語：李南央龔小夏周三時政節目第40期 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-li-nan-mu-109254684) |
### Episodes 2024-07

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-07-31 | 國語節目：每日讀報，2024年7月31日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-109172433) |
| 2024-07-29 | 國語節目：每日讀報，2024年7月29日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-109024645) |
| 2024-07-26 | 國語每日讀報節目：2024年7月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-108859084) |
| 2024-07-24 | 國語節目：李南央和龔小夏周三時評 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-108775213) |
| 2024-07-24 | 國語節目每日讀報：2024年7月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-108735864) |
| 2024-07-22 | 國語節目：每日讀報，2024年7月22日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-108592751) |
| 2024-07-04 | 國語：美國獨立日特別節目 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-guo-107455350) |
### Episodes 2024-06

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-06-27 | 國語節目：李南央、龔小夏周三時政評論 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-106988556) |
| 2024-06-20 | 國語節目：李南央龔小夏周三時評第三十四期，拜登癡呆？奧巴馬聯盟斷裂 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-106555143) |
| 2024-06-19 | 國語節目每日讀報：2024年6月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-106486493) |
| 2024-06-06 | 國語節目——李南央、龔小夏周三時評：2024年6月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-105671751) |
| 2024-06-04 | 國語每日讀報：2024年6月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-105559482) |
| 2024-06-03 | 國語每日讀報：2024年6月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-105489306) |
### Episodes 2024-05

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-05-30 | 國語節目：李南央龔小夏周三時評，2024年5月29日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-105228565) |
| 2024-05-06 | 國語每日讀報，2025年5月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-103738091) |
| 2024-05-05 | 粵語每日讀報：2024年5月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-mei-ri-du-103709282) |
| 2024-05-02 | 粵語每日讀報，2024年5月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-mei-ri-du-103494382) |
| 2024-05-01 | 國語節目：李南央龔小夏周三時評 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-103463680) |
| 2024-05-01 | 粤语每日读报节目，2024年5月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-mei-ri-du-103418150) |
| 2024-05-01 | 國語 【每日讀報】2024年5月1日專題版 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-103414535) |
| 2024-05-01 | 國語【每日讀報】，2024年5月1日新聞版 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-103414399) |
### Episodes 2024-04

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-04-30 | 粵語每日讀報，2024年4月30日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-mei-ri-du-103350344) |
| 2024-04-29 | 每日讀報粵語版，2024年4月29日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-yu-103273340) |
| 2024-04-29 | 國語《每日讀報》，2024年4月29日，美國新聞版 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-103267656) |
| 2024-04-26 | 每日讀報粵語版,2024年4月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-yu-103088789) |
| 2024-04-26 | 每日讀報國語版，2024年4月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-yu-103085785) |
| 2024-04-25 | 每日讀報粵語版，2024年4月25日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-yu-103006278) |
| 2024-04-25 | 國語節目：李南央和龔小夏周三時評 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-103004376) |
| 2024-04-24 | 每日讀報粵語版，2024年4月24日 |  | n | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-yu-102954228) |
| 2024-04-23 | 國語《每日讀報》下午版，2024年4月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-102927831) |
| 2024-04-23 | 國語《每日讀報》上午版，2024年4月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-102890734) |
| 2024-04-19 | 國語節目《每日讀報》，2024年4月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-102649759) |
| 2024-04-18 | 粵語《每日讀報》節目，2024年4月19日 |  | y | [post](https://www.patreon.com/u80682909/posts/yue-yu-mei-ri-du-102623121) |
| 2024-04-18 | 國語節目：李南央龔小夏時評，2024年4月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-102591567) |
| 2024-04-18 | 國語版 《每日讀報》，2024年4月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-ban-mei-102591403) |
| 2024-04-18 | 粵語廣播 《每日讀報》，2024年4月18日 |  | y | [post](https://www.patreon.com/u80682909/posts/yue-yu-guang-bo-102566640) |
| 2024-04-17 | 國語節目《每日讀報》，2024年4月17日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-102526772) |
| 2024-04-16 | 粵語試驗版 《每日讀報》，2024年4月17日 |  | y | [post](https://www.patreon.com/u80682909/posts/yue-yu-shi-yan-102489254) |
| 2024-04-16 | 國語節目 《每日讀報》 2024年4月16日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-102456068) |
| 2024-04-15 | 粵語版 《每日讀報》節目——視頻試驗版 |  | y | [post](https://www.patreon.com/u80682909/posts/yue-yu-ban-mei-102433403) |
| 2024-04-15 | 國語節目《每日讀報》，2024年4月15日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-102388388) |
| 2024-04-13 | 國語節目《縱深信息》周末版：美國式極權主義 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-xi-102295249) |
| 2024-04-11 | 粵語版《每日讀報》音頻，2024年4月11日 |  | y | [post](https://www.patreon.com/u80682909/posts/yue-yu-ban-mei-102091968) |
| 2024-04-10 | 國語節目：李南央和龔小夏周三政論 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-102119574) |
| 2024-04-10 | 國語節目《每日讀報》，2024年4月10日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-102069268) |
| 2024-04-10 | 2024年4月10日《每日讀報》粵語版音頻 |  | n | [post](https://www.patreon.com/u80682909/posts/2024nian-4yue-ri-102031641) |
| 2024-04-09 | 國語節目《每日讀報》，2024年4月9日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-102031945) |
| 2024-04-05 | 國語節目《每日讀報》 2024年4月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-101759417) |
| 2024-04-04 | 國語節目《每日讀報》 2024年4月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-101693345) |
| 2024-04-03 | 國語節目《每日讀報》 2024年4月3日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-101630532) |
| 2024-04-02 | 國語節目《每日讀報》，2024年4月2日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-101562272) |
| 2024-04-01 | 國語《每日讀報》 2024年4月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-101480975) |
### Episodes 2024-03

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-03-29 | 國語節目《每日讀報》 2024年3月29日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-101293810) |
| 2024-03-28 | 國語《每日讀報》節目，2024年3月28日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-101226112) |
| 2024-03-27 | 國語節目《每日讀報》 2024年3月27日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-101160282) |
| 2024-03-26 | 國語節目《每日讀報》 2024年3月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-101095923) |
| 2024-03-23 | 國語節目《縱深信息》第六期：外交政策的現實主義福音 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-xi-100916652) |
| 2024-03-22 | 國語《每日讀報》 2024年3月22日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-100855180) |
| 2024-03-21 | 國語節目：李南央、龔小夏周三時評 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-li-100785177) |
| 2024-03-21 | 國語節目《每日讀報》 2024年3月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-100785093) |
| 2024-03-20 | 國語節目《每日讀報》，2024年3月20日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-100724877) |
| 2024-03-18 | 國語《每日讀報》節目——2024年3月18日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-100585347) |
| 2024-03-17 | 國語節目《縱深信息》第五期：莎士比亞對抗超人類主義者 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-xi-100569906) |
| 2024-03-16 | 國語節目：每日讀報——縱深信息第四期 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-100474206) |
| 2024-03-15 | 國語《每日讀報》節目，2024年3月15日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-100412495) |
| 2024-03-14 | 國語《每日讀報》節目——2024年3月14日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-100356438) |
| 2024-03-13 | 國語《每日讀報》節目 2024年3月13日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-100287057) |
| 2024-03-12 | 國語《每日讀報》節目，2024年3月12日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-100223127) |
| 2024-03-12 | 粵語音頻：《每日讀報》，2024年3月12日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-yin-pin-100200050) |
| 2024-03-11 | 國語《每日讀報》節目 2024年3月11日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-100199888) |
| 2024-03-10 | 國語節目縱深信息第三期：知識分子的背叛 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-xi-100101077) |
| 2024-03-08 | 國語節目《每日讀報》——2024年3月8日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-99981235) |
| 2024-03-08 | 粵語《每日讀報》音頻，2024年3月8日 |  | y | [post](https://www.patreon.com/u80682909/posts/yue-yu-mei-ri-du-99961532) |
| 2024-03-07 | 國語《每日讀報》節目——2024年3月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-99918739) |
| 2024-03-07 | 粵語 《每日讀報》，2024年3月7日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-mei-ri-du-99894497) |
| 2024-03-06 | 粵語《每日讀報》——2024年3月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-mei-ri-du-99826586) |
| 2024-03-06 | 國語節目《每日讀報》 2024年3月6日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-99844932) |
| 2024-03-05 | 粵語《每日讀報》音頻，2024年3月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-mei-ri-du-99777493) |
| 2024-03-05 | 國語節目《每日讀報》，2024年3月5日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-99777088) |
| 2024-03-04 | 國語節目《每日讀報》，2024年3月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-99714141) |
| 2024-03-04 | 粵語音頻版 《每日讀報》：2024年3月4日 |  | n | [post](https://www.patreon.com/u80682909/posts/yue-yu-yin-pin-99686305) |
| 2024-03-02 | 國語節目《縱深信息》第二期 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-xi-99630058) |
| 2024-03-02 | 國語節目《縱深信息》第一期 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-xi-99629929) |
| 2024-03-01 | 國語節目《每日讀報》 2024年3月1日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-99513267) |
### Episodes 2024-02

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-02-29 | 《每日讀報》粵語音频版：2024年3月1日 |  | y | [post](https://www.patreon.com/u80682909/posts/mei-ri-du-bao-yu-99484299) |
| 2024-02-29 | 國語節目：FBI與CIA是否在變身KGB？ |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-99444816) |
| 2024-02-29 | 國語《每日讀報》 2024年2月29日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-99444674) |
| 2024-02-28 | 國語每日讀報節目——2024年2月28日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-99374537) |
| 2024-02-27 | 國語媒體讀報節目：2924年2月27日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ti-du-99303516) |
| 2024-02-26 | 國語節目《每日讀報》——2024年2月26日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-99230814) |
| 2024-02-25 | 2024-02-25 南卡羅萊納初選川普大贏；中國經濟陷入自由落體狀態 |  | n | [post](https://www.patreon.com/u80682909/posts/2024-02-25-nan-99178890) |
| 2024-02-23 | 國語 《每日讀報》節目，2024年2月23日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-99056626) |
| 2024-02-22 | 國語節目《每日讀報》 2024年2月22日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-98994319) |
| 2024-02-21 | 國語節目——FBI和CIA是否正在變身KGB |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-98968051) |
| 2024-02-21 | 國語節目——每日讀報第三期，2024年2月21日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-98905929) |
| 2024-02-20 | 國語節目——每日讀報第二期，2024年2月20日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ri-98822004) |
| 2024-02-19 | 2024-02-19 選舉年，美國政治鬥爭白熱化 |  | n | [post](https://www.patreon.com/u80682909/posts/2024-02-19-xuan-98766832) |
| 2024-02-19 | 國語每日讀報節目——2024年2月19日 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-mei-ri-du-98758862) |
| 2024-02-18 | 2024-02-18 美國在南中國海的軍事部署；紐約法庭對川普的判決 |  | n | [post](https://www.patreon.com/u80682909/posts/2024-02-18-mei-98704416) |
| 2024-02-16 | 2024-02-16 趙小蘭妹妹趙安吉車禍去世；喬治亞法庭肥皂劇聽證會 |  | n | [post](https://www.patreon.com/u80682909/posts/2024-02-16-zhao-98592753) |
| 2024-02-14 | 李南央、龔小夏國語節目：第十七期：拜登記憶力極差？特別檢察官報告帶來政治地震 |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-gong-98505106) |
| 2024-02-14 | 2024-02-14 美國政治的肥皂劇 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-02-14-mei-98464945) |
| 2024-02-12 | 2024-02-12 比較美國聯邦政府與地方及中國的中央政府與香港的關係 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-02-12-bi-fu-98334265) |
| 2024-02-11 | 2024-02-11 向大家拜年！盤點龍年會出什麽事 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-02-11-xiang-98273517) |
| 2024-02-09 | 2024-02-09 司法部結論：拜登記憶力極差 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-02-09-si-fa-98160413) |
| 2024-02-08 | 國語節目：塔克采訪普京，俄烏戰爭近況；總統大選金錢競賽 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ta-98092028) |
| 2024-02-07 | 2024-02-07 塔克采訪普京，俄烏戰爭實情如何？ |  | n | [post](https://www.patreon.com/u80682909/posts/2024-02-07-ta-ke-98041942) |
| 2024-02-04 | 2024-02-04 中國、香港、美國，各自的專制傾向 |  | n | [post](https://www.patreon.com/u80682909/posts/2024-02-04-zhong-97833784) |
| 2024-02-03 | 國語節目——古巴紀行（三）：共產黨和大外宣，古巴的魅力 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-gu-97772718) |
| 2024-02-03 | 國語節目——古巴紀行（二）：國有經濟、定量供應、私營企業 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-gu-97772646) |
| 2024-02-03 | 國語節目——古巴紀行（一）：哈瓦那印象 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-gu-97772509) |
### Episodes 2024-01

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2024-01-31 | 2024-01-31 美墨邊界非法移民與烏克蘭戰爭撥款的爭端 |  | n | [post](https://www.patreon.com/u80682909/posts/2024-01-31-mei-97562413) |
| 2024-01-31 | 國語節目：邊境衝突引發憲法危機；聯合國加沙醜聞；總統大選 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-tu-97556672) |
| 2024-01-29 | 2024-01-29 習近平身後共產黨接班會采取什麽體制 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-01-29-xi-qu-97420943) |
| 2024-01-28 | 2020-01-28 聯合國巴勒斯坦難民處醜聞；美國多個州與聯邦政府對立 |  | y | [post](https://www.patreon.com/u80682909/posts/2020-01-28-lian-97356108) |
| 2024-01-26 | 2024-01-26 非法移民引發美國憲法危機 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-01-26-fei-97237971) |
| 2024-01-25 | 國語節目：新罕布什爾初選；猜猜誰是川普競選搭檔 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-bu-97169356) |
| 2024-01-24 | 2024-01-24 我們爲什麽支持川普 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-01-24-wo-mo-97109001) |
| 2024-01-22 | 2024-01-22 川普臺上臺下，被深層政府迫害知多少 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-01-22-chuan-96976370) |
| 2024-01-21 | 2024-01-21 地方債臺高築，中國叫停基建項目 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-01-21-di-ji-96910608) |
| 2024-01-19 | 2024-01-19 達沃斯世界經濟論壇，精英分贓 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-01-19-da-wo-96806264) |
| 2024-01-16 | 國語節目：愛荷華的選舉；喬治亞的政治肥皂劇 |  | n | [post](https://www.patreon.com/u80682909/posts/guo-yu-jie-mu-ai-96630472) |
| 2024-01-15 | 2024-01-15 古巴、台灣、愛荷華 |  | n | [post](https://www.patreon.com/u80682909/posts/2024-01-15-gu-ba-96535757) |
| 2024-01-05 | 李南央、龔小夏節目第十一期：逃離專制 |  | n | [post](https://www.patreon.com/u80682909/posts/li-nan-yang-gong-95858067) |
| 2024-01-03 | 2024-01-03 哈佛校長被迫辭職，美國大學左到了什麽程度？ |  | y | [post](https://www.patreon.com/u80682909/posts/2024-01-03-ha-fo-95803311) |
| 2024-01-01 | 2024-01-01 新年展望，中國，美國，香港 |  | n | [post](https://www.patreon.com/u80682909/posts/2024-01-01-xin-95659813) |
### Episodes 2023-12

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2023-12-31 | 2023-12-31 回顧2023，展望2024 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-31-hui-95598839) |
| 2023-12-29 | 2023-12-29 川普競選過關斬將，民主黨一路阻擊 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-29-chuan-95486883) |
| 2023-12-27 | 2023-12-27 世界各地戰亂頻繁，美中對策？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-27-shi-95369121) |
| 2023-12-25 | 2023-12-25 中國農民工問題 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-25-zhong-95267841) |
| 2023-12-24 | 2023-12-24 美國最高法院拒絕干預選舉 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-24-mei-95220319) |
| 2023-12-22 | 2023-12-22 DQ川普的企圖是否能成功？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-22-pu-de-95114298) |
| 2023-12-20 | 2023-12-30 黎智英庭審，美國制裁國安法法官；川普被科羅拉多法院DQ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-30-li-fa-94999095) |
| 2023-12-18 | 2023-12-18 黎智英案開審；香港議會籌備工作進展 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-18-li-yi-94876735) |
| 2023-12-15 | 2023-12-15 西方保守主義政策的復活 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-15-xi-yi-94719664) |
| 2023-12-13 | 2023-12-13 中菲與中越關係；亨特·拜登前往國會作證 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-13-zhong-94598250) |
| 2023-12-11 | 2023-12-11 香港區議會選舉投票率創新低 |  | n | [post](https://www.patreon.com/u80682909/posts/2023-12-11-xiang-94475609) |
| 2023-12-10 | 2023-12-10 日本食文化；美國常青藤大學出麻煩 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-10-ri-da-94418758) |
| 2023-12-08 | 2023-12-08 亨特被起訴；中國經濟進入蕭條？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-08-heng-94311979) |
| 2023-12-06 | 2023-12-06 不能投票給中共操縱的區議會選舉 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-06-bu-de-94192093) |
| 2023-12-03 | 2023-12-03 美國式馬克思主義 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-12-03-mei-94004618) |
| 2023-12-01 | 2023-12-01 馬斯克不懼大公司撤離X |  | n | [post](https://www.patreon.com/u80682909/posts/2023-12-01-ma-si-93890245) |
### Episodes 2023-11

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2023-11-27 | 2023-11-27 英國資本是否會留在香港？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-27-ying-93617730) |
| 2023-11-26 | 2023-11-26 世界各地的川普現象；香港議會投票籌備進程 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-26-shi-93557047) |
| 2023-11-24 | 2023-11-24 美國慶祝感恩節 |  | n | [post](https://www.patreon.com/u80682909/posts/2023-11-24-mei-93454180) |
| 2023-11-20 | 2023-11-20 中國社會矛盾，阿根廷選舉 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-20-zhong-93217992) |
| 2023-11-19 | 2023-11-19 美國國會公佈一月六日錄像 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-19-mei-93159300) |
| 2023-11-17 | 2023-11-17 中共治港，有無良方？拜習會何解？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-17-zhong-93057102) |
| 2023-11-13 | 2023-11-13 全球左派勢力如日中天？保守派如何應對？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-13-quan-92806809) |
| 2023-11-12 | 2023-11-12 拜登-習近平會面，雙方手裏有什麽牌？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-12-bai-92748684) |
| 2023-11-10 | 2023-11-10 大陸房地產清零？美國汽車工業被超越 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-10-da-lu-92645558) |
| 2023-11-08 | 2023-11-08 弗吉尼亞選舉結果分析；左派的暴力會發展到什麽地步？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-08-fu-ji-92524688) |
| 2023-11-06 | 2023-11-06 美國猶太人的金錢是否會不再流向民主黨？ |  | n | [post](https://www.patreon.com/u80682909/posts/2023-11-06-mei-92394271) |
| 2023-11-03 | 2023-11-03 應對反香港議會及追求香港政府特赦的説法 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-03-ying-92223649) |
| 2023-11-01 | 2023-11-01 李克强之死是否會引發動蕩？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-11-01-li-ke-92089564) |
### Episodes 2023-10

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2023-10-30 | 2023-10-30 王毅訪美，拜習會有哪些看點？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-30-wang-91941022) |
| 2023-10-29 | 2023-10-29 李克强去世，中共體制毫無變化 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-29-li-ke-91880384) |
| 2023-10-27 | 2023-10-27 李克强突然去世，中國政壇會發生什麽？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-27-li-ke-91771573) |
| 2023-10-25 | 2023-10-25 伊朗支持哈馬斯，是否會引發第三次世界大戰？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-25-yi-ha-91643612) |
| 2023-10-23 | 2023-10-23 恐怖分子滲透被左派掌控的美國 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-23-kong-91513712) |
| 2023-10-22 | 2023-10-22 俯瞰世界變局 |  | n | [post](https://www.patreon.com/u80682909/posts/2023-10-22-fu-ju-91454368) |
| 2023-10-20 | 2023-10-20 台灣對中共的態度曖昧；拜登講話聚焦烏克蘭 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-20-tai-91357147) |
| 2023-10-18 | 2023-10-18 中東戰火，大國外交 |  | n | [post](https://www.patreon.com/u80682909/posts/2023-10-18-zhong-91219435) |
| 2023-10-16 | 2024-10-16 中東戰火，世界混亂 |  | y | [post](https://www.patreon.com/u80682909/posts/2024-10-16-zhong-91086927) |
| 2023-10-15 | 2023-10-15 西方支持哈馬斯大游行，猶太人是否覺醒？ |  | n | [post](https://www.patreon.com/u80682909/posts/2023-10-15-xi-ha-91023710) |
| 2023-10-13 | 2023-10-13 人類世界是否在走向混亂和大轉變？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-13-ren-90904995) |
| 2023-10-11 | 2023-10-11 左翼思潮汎濫，專制制度在回潮？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-11-zuo-90779955) |
| 2023-10-09 | 2023-10-09 以色列的戰爭以及周邊複雜的國際關係 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-09-yi-se-90650565) |
| 2023-10-08 | 2023-10-08 哈馬斯血腥襲擊以色列，前因後果 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-08-ha-ma-90589499) |
| 2023-10-06 | 2023-10-06 中國經濟危機與日本失落三十年的比較 |  | n | [post](https://www.patreon.com/u80682909/posts/2023-10-06-zhong-90495998) |
| 2023-10-02 | 2023-10-02 恆大是否會導致多家銀行破產？ |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-02-heng-90194070) |
| 2023-10-01 | 2023-10-01 烏托邦與反烏托邦 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-10-01-wu-yu-90137529) |
### Episodes 2023-09

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2023-09-29 | 2023-09-29 拜登彈劾案最新進展 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-09-29-bai-90030989) |
| 2023-09-27 | 2023-09-27 美國和中國教育系統出大問題 |  | n | [post](https://www.patreon.com/u80682909/posts/2023-09-27-mei-89925587) |
| 2023-09-25 | 2023-09-25 美國2024年總統選舉概覽 |  | n | [post](https://www.patreon.com/u80682909/posts/2023-09-25-mei-89815886) |
| 2023-09-24 | 2023-09-24 美國就晶片對中國全面制裁，是否有效？ |  | n | [post](https://www.patreon.com/u80682909/posts/2023-09-24-mei-89760323) |
| 2023-09-22 | 2023-09-22 中國與美國各自政治體制中的大問題 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-09-22-zhong-89671845) |
| 2023-09-20 | 2023-09-20 中國軍隊腐敗透頂，習近平大清洗 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-09-20-zhong-89580416) |
| 2023-09-18 | 2023-09-18 香港與美國政治 |  | n | [post](https://www.patreon.com/u80682909/posts/2023-09-18-xiang-89457753) |
| 2023-09-17 | 2023-09-17 中國軍隊腐敗，習近平孤家寡人 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-09-17-zhong-89429075) |
| 2023-09-13 | 2023-09-13 一國兩制的實質是什麽？美國國會開始彈劾調查 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-09-13-yi-de-89215791) |
| 2023-09-11 | 2023-09-11 中國水災；香港議會登記問題 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-09-11-zhong-89106933) |
| 2023-09-10 | 2023-09-10 香港議會將來的工作；2024美國大選分析 |  | y | [post](https://www.patreon.com/u80682909/posts/2023-09-10-xiang-89057098) |
### Episodes 2023-07

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2023-07-14 | 七月14日節目參考閲讀：每周工作一小时算就业？ |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-14ri-jie-86087379) |
| 2023-07-14 | 七月14日節目參考閲讀：中國青年失業問題 |  | n | [post](https://www.patreon.com/u80682909/posts/qi-yue-14ri-jie-86087237) |
### Episodes 2022-12

| Date | Title | Topics | Viewable | Patreon |
|---|---|---|:---:|---|
| 2022-12-15 | 2022-12-15 讀報分享 |  | n | [post](https://www.patreon.com/u80682909/posts/2022-12-15-du-75982421) |
| 2022-12-14 | 2022-12-14 讀報分享 |  | n | [post](https://www.patreon.com/u80682909/posts/2022-12-14-du-75908836) |
| 2022-12-12 | 2022-12-12 讀報分享 |  | n | [post](https://www.patreon.com/u80682909/posts/2022-12-12-du-75828135) |

## Reconciliation with the Nov 16 YouTube list

See `RECONCILIATION.md` and the updated `/workspace/projects/sasha-gong/articles-cited.md`.

## File paths

- `/workspace/projects/sasha-gong/patreon/raw/` — raw JSON pages
- `/workspace/projects/sasha-gong/patreon/patreon-articles.csv`
- `/workspace/projects/sasha-gong/patreon/patreon-articles.md` (this file)
- `/workspace/projects/sasha-gong/patreon/patreon-episodes.csv`
- `/workspace/projects/sasha-gong/patreon/outlet-tally.csv`
- `/workspace/projects/sasha-gong/patreon/all-posts.csv` — every post with category

