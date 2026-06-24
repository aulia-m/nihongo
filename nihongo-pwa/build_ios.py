#!/usr/bin/env python3
"""
日本語 Master — iOS-style builder
Generates both PWA (index.html) and standalone offline HTML.
"""
import json, sys, os

# ── Load all category data ─────────────────────────────────────────────
sys.path.insert(0, os.path.dirname(__file__))
from data_conversation import SOCIAL, FAMILY, WORK_SCHOOL
from data_dailylife import HOME_ROUTINE, WEATHER_NATURE, FOOD_DRINK, CLOTHING_HEALTH
from data_outabout import GETTING_AROUND, SHOPPING_SERVICES

ALL_CATS = [
    SOCIAL, FAMILY, WORK_SCHOOL,
    HOME_ROUTINE, WEATHER_NATURE, FOOD_DRINK, CLOTHING_HEALTH,
    GETTING_AROUND, SHOPPING_SERVICES,
]

GROUPS = [
    ("Conversation",  [SOCIAL, FAMILY, WORK_SCHOOL]),
    ("Daily Life",    [HOME_ROUTINE, WEATHER_NATURE, FOOD_DRINK, CLOTHING_HEALTH]),
    ("Out & About",   [GETTING_AROUND, SHOPPING_SERVICES]),
    ("Reference",     []),   # numbers / grammar / kanji handled separately
]

# ── Phrase card HTML ───────────────────────────────────────────────────
def badge_html(b):
    cls = {"key":"bk","urgent":"bu","cultural":"bc","social":"bs"}.get(b,"")
    lbl = {"key":"Key","urgent":"Urgent","cultural":"Cultural","social":"Social"}.get(b,"")
    return f'<span class="badge {cls}">{lbl}</span>' if cls else ""

def badges(lst):
    return "".join(badge_html(b) for b in lst)

def phrase_card(p):
    s = p.get("single", False)
    pol = p["polite"]
    note = p.get("note","")
    bdg  = badges(p.get("badges",[]))
    note_str = note + (" " + bdg if bdg else "")
    if s:
        return (
            '<div class="pc s">'
              '<div class="ph">'
                f'<div class="pjp">{pol["jp"]}</div>'
                f'<div class="prd">{pol["rd"]}</div>'
                f'<div class="pen">{pol["en"]}</div>'
              '</div>'
              f'<div class="pnote">{note_str}</div>'
            '</div>'
        )
    cas = p["casual"]
    return (
        '<div class="pc">'
          '<div class="ph pol">'
            '<div class="preg pol">Polite</div>'
            f'<div class="pjp">{pol["jp"]}</div>'
            f'<div class="prd">{pol["rd"]}</div>'
            f'<div class="pen">{pol["en"]}</div>'
          '</div>'
          '<div class="pdiv"></div>'
          '<div class="ph cas">'
            '<div class="preg cas">Casual</div>'
            f'<div class="pjp">{cas["jp"]}</div>'
            f'<div class="prd">{cas["rd"]}</div>'
            f'<div class="pen">{cas["en"]}</div>'
          '</div>'
          f'<div class="pnote">{note_str}</div>'
        '</div>'
    )

SINGLE_NOTE = (
    '<div class="snote">'
      '<i class="ti ti-info-circle sni" aria-hidden="true"></i>'
      'Greetings, set expressions, and emergencies appear as single entries — '
      "they don't have a meaningful alternative form."
    '</div>'
)

def render_cat_body(cat):
    has_single = any(p.get("single") for s in cat["sections"] for p in s["pairs"])
    out = SINGLE_NOTE if has_single else ""
    for sec in cat["sections"]:
        out += f'<div class="sh">{sec["title"]}</div>\n'
        for p in sec["pairs"]:
            out += phrase_card(p) + "\n"
    return out

# ── Build search data ──────────────────────────────────────────────────
def search_entries(cats):
    rows = []
    for cat in cats:
        for sec in cat["sections"]:
            for p in sec["pairs"]:
                r = {
                    "c": cat["label"], "i": cat["id"],
                    "q": p["concept"],
                    "pj": p["polite"]["jp"], "pr": p["polite"]["rd"], "pe": p["polite"]["en"],
                    "n": p.get("note",""), "s": p.get("single", False)
                }
                if not p.get("single"):
                    r["cj"] = p["casual"]["jp"]
                    r["cr"] = p["casual"]["rd"]
                    r["ce"] = p["casual"]["en"]
                rows.append(r)
    return rows

# ── Numbers & Time panel (hardcoded) ──────────────────────────────────
NUMBERS_SD = [
    {"c":"Numbers & Time","i":"numbers","q":"Day before yesterday ototoi","pj":"一昨日","pr":"Ototoi","pe":"Day before yesterday","n":"Two days ago. Less common than 昨日 but used in storytelling.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Yesterday kino","pj":"昨日","pr":"Kinō","pe":"Yesterday","n":"きのう is the casual reading. さくじつ is formal/written.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Today kyo","pj":"今日","pr":"Kyō","pe":"Today","n":"今日 can be read きょう (speech) or こんにち (formal compounds like 今日は).","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Tomorrow ashita","pj":"明日","pr":"Ashita","pe":"Tomorrow","n":"あした (casual) and あす (formal/news) are both correct readings.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Day after tomorrow asatte","pj":"明後日","pr":"Asatte","pe":"Day after tomorrow","n":"あさって.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Last week senshuu","pj":"先週","pr":"Senshū","pe":"Last week","n":"先 = previous. 先週の月曜日 = last Monday.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"This week konshuu","pj":"今週","pr":"Konshū","pe":"This week","n":"今週中に = within this week.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Next week raishuu","pj":"来週","pr":"Raishū","pe":"Next week","n":"来週の金曜日 = next Friday.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"2 weeks ago senseishuu","pj":"先々週","pr":"Senseishū","pe":"2 weeks ago","n":"先々 = two before. Pair with 再来週 = week after next.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Week after next saraishuu","pj":"再来週","pr":"Saraishū","pe":"Week after next","n":"再来 = two ahead.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Last month sengetsu","pj":"先月","pr":"Sengetsu","pe":"Last month","n":"先月末 = end of last month.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"This month kongetsu","pj":"今月","pr":"Kongetsu","pe":"This month","n":"今月中 = within this month.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Next month raigetsu","pj":"来月","pr":"Raigetsu","pe":"Next month","n":"来月から = starting from next month.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"2 months ago senseigetsu","pj":"先々月","pr":"Sensegetsu","pe":"2 months ago","n":"Pair with 再来月 = month after next.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Month after next saraigetsu","pj":"再来月","pr":"Saraigetsu","pe":"Month after next","n":"再来月.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Last year kyonen","pj":"去年","pr":"Kyonen","pe":"Last year","n":"去年 is standard speech. 昨年 (sakunen) = formal/written.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"This year kotoshi","pj":"今年","pr":"Kotoshi","pe":"This year","n":"今年こそ = this year for sure — common New Year resolution phrase.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Next year rainen","pj":"来年","pr":"Rainen","pe":"Next year","n":"再来年 (sarainen) = year after next.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Year before last ototoshi","pj":"一昨年","pr":"Ototoshi","pe":"Year before last","n":"一昨年.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Monday getsuyobi","pj":"月曜日","pr":"Getsu-yōbi","pe":"Monday","n":"月 = moon. Short form 月曜 used in schedules.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Tuesday kayobi","pj":"火曜日","pr":"Ka-yōbi","pe":"Tuesday","n":"火 = fire.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Wednesday suiyobi","pj":"水曜日","pr":"Sui-yōbi","pe":"Wednesday","n":"水 = water.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Thursday mokuyobi","pj":"木曜日","pr":"Moku-yōbi","pe":"Thursday","n":"木 = tree/wood.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Friday kinyobi","pj":"金曜日","pr":"Kin-yōbi","pe":"Friday","n":"金 = gold/metal. 花金 = TGIF.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Saturday doyobi","pj":"土曜日","pr":"Do-yōbi","pe":"Saturday","n":"土 = earth. 週末 = weekend.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Sunday nichiyobi","pj":"日曜日","pr":"Nichi-yōbi","pe":"Sunday","n":"日 = sun. Red on Japanese calendars.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"What day nanyobi","pj":"何曜日ですか？","pr":"Nanyōbi desu ka?","pe":"What day of the week is it?","n":"今日は何曜日 = what day is today.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"January ichigatsu","pj":"1月","pr":"Ichigatsu","pe":"January","n":"All months = number + 月 (gatsu). Simple and regular.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"February nigatsu","pj":"2月","pr":"Nigatsu","pe":"February","n":"","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"March sangatsu sakura","pj":"3月","pr":"Sangatsu","pe":"March","n":"Cherry blossom season. 花見 = hanami.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"April shigatsu","pj":"4月","pr":"Shigatsu","pe":"April","n":"Japanese school and fiscal year starts in April.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"May gogatsu golden week","pj":"5月","pr":"Gogatsu","pe":"May","n":"ゴールデンウィーク = Golden Week holiday.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"June rokugatsu tsuyu rainy","pj":"6月","pr":"Rokugatsu","pe":"June","n":"梅雨 (tsuyu) = rainy season.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"July shichigatsu tanabata","pj":"7月","pr":"Shichigatsu","pe":"July","n":"七夕 (Tanabata) = 7 July star festival.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"August hachigatsu obon","pj":"8月","pr":"Hachigatsu","pe":"August","n":"お盆 (Obon) = mid-August ancestral festival.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"September kugatsu autumn","pj":"9月","pr":"Kugatsu","pe":"September","n":"Autumn begins. Typhoon season.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"October jugatsu koyo autumn leaves","pj":"10月","pr":"Jūgatsu","pe":"October","n":"紅葉 (kōyō) = autumn leaves season.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"November juichigatsu shichi go san","pj":"11月","pr":"Jūichigatsu","pe":"November","n":"七五三 = children's festival on 15 November.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"December junigatsu new year","pj":"12月","pr":"Jūnigatsu","pe":"December","n":"年末 = year end. 大晦日 (Ōmisoka) = New Year's Eve.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Which month nangatsu","pj":"何月ですか？","pr":"Nangatsu desu ka?","pe":"Which month is it?","n":"何月何日 = what month and date.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Spring haru","pj":"春","pr":"Haru","pe":"Spring (March–May)","n":"桜の季節 = cherry blossom season.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Summer natsu","pj":"夏","pr":"Natsu","pe":"Summer (June–August)","n":"夏祭り = summer festivals. 花火 = fireworks.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Autumn fall aki","pj":"秋","pr":"Aki","pe":"Autumn / Fall (September–November)","n":"食欲の秋 = season for good eating.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Winter fuyu","pj":"冬","pr":"Fuyu","pe":"Winter (December–February)","n":"こたつの季節 = kotatsu season.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"1st tsuitachi","pj":"1日（ついたち）","pr":"Tsuitachi","pe":"1st of the month","n":"Completely irregular — must memorise.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"2nd futsuka","pj":"2日（ふつか）","pr":"Futsuka","pe":"2nd","n":"Irregular.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"3rd mikka","pj":"3日（みっか）","pr":"Mikka","pe":"3rd","n":"Irregular.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"4th yokka","pj":"4日（よっか）","pr":"Yokka","pe":"4th","n":"Irregular.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"5th itsuka","pj":"5日（いつか）","pr":"Itsuka","pe":"5th","n":"Irregular.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"6th muika","pj":"6日（むいか）","pr":"Muika","pe":"6th","n":"Irregular.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"7th nanoka","pj":"7日（なのか）","pr":"Nanoka","pe":"7th","n":"Irregular.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"8th yoka","pj":"8日（ようか）","pr":"Yōka","pe":"8th","n":"Irregular.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"9th kokonoka","pj":"9日（ここのか）","pr":"Kokonoka","pe":"9th","n":"Irregular.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"10th tooka","pj":"10日（とおか）","pr":"Tōka","pe":"10th","n":"Irregular. After 10th: number + にち.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"14th juuyokka","pj":"14日（じゅうよっか）","pr":"Jūyokka","pe":"14th","n":"Irregular — よっか not にち.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"20th hatsuka","pj":"20日（はつか）","pr":"Hatsuka","pe":"20th","n":"Irregular.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"24th nijuuyokka","pj":"24日（にじゅうよっか）","pr":"Nijūyokka","pe":"24th","n":"Irregular — よっか not にち.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"What time nanji","pj":"今何時ですか？","pr":"Ima nanji desu ka?","pe":"What time is it?","n":"何時 = what time. 〜時〜分 = [hour]:[minute]. 三時半 = 3:30.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"AM PM gozen gogo","pj":"午前 / 午後","pr":"Gozen / Gogo","pe":"AM / PM","n":"午前 = before noon. 午後 = after noon. 正午 = noon exactly.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"General counter tsu hitotsu futatsu","pj":"〜つ系 (ひとつ・ふたつ…)","pr":"Hitotsu, Futatsu, Mittsu…","pe":"Counting general objects 1–10","n":"All irregular 1–10. After 10 use regular numbers.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"People counter hitori futari nin","pj":"〜人 (ひとり・ふたり…)","pr":"Hitori, Futari, Sannin…","pe":"Counting people","n":"一人 and 二人 are completely irregular. From 三人: number + 人 (nin).","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Flat things counter mai","pj":"〜枚 (まい)","pr":"...mai","pe":"Counting flat things (paper, tickets, shirts)","n":"一枚 (ichimai), 二枚 (nimai).","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Long things counter hon ippon nihon","pj":"〜本 (ほん)","pr":"...hon","pe":"Counting long things (bottles, pens, umbrellas)","n":"Irregular: 一本 (ippon), 二本 (nihon), 三本 (sanbon), 六本 (roppon).","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Books counter satsu","pj":"〜冊 (さつ)","pr":"...satsu","pe":"Counting books and magazines","n":"一冊 (issatsu), 二冊 (nisatsu).","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"Machines vehicles counter dai","pj":"〜台 (だい)","pr":"...dai","pe":"Counting machines and vehicles","n":"一台 (ichidai). Cars, computers, appliances.","s":True},
    {"c":"Numbers & Time","i":"numbers","q":"10000 man large numbers money","pj":"万 (まん) = 10,000","pr":"Man","pe":"10,000 — the Japanese counting unit","n":"一万=10,000. 十万=100,000. 百万=1,000,000. ¥50,000=五万円.","s":True},
]

# ── Grammar search entries ─────────────────────────────────────────────
GRAMMAR_PATTERNS = [
    ("〜ています / 〜ている","Currently doing / ongoing state","verb て-form + います",
     [("食べています。","Tabete imasu.","I'm eating right now.","polite"),
      ("日本語を勉強しています。","Nihongo o benkyō shite imasu.","I'm studying Japanese.","polite"),
      ("東京に住んでいる。","Tōkyō ni sunde iru.","I live in Tokyo.","casual")]),
    ("〜ました / 〜た","Past tense","verb stem + ました (polite) / た-form (casual)",
     [("昨日、映画を見ました。","Kinō, eiga o mimashita.","I watched a movie yesterday.","polite"),
      ("もう食べた。","Mō tabeta.","I already ate.","casual"),
      ("電車に乗り遅れました。","Densha ni noriokuremashita.","I missed the train.","polite")]),
    ("〜ません / 〜ない","Negative present","verb stem + ません (polite) / ない-form (casual)",
     [("お酒は飲みません。","Osake wa nomimasen.","I don't drink alcohol.","polite"),
      ("わからない。","Wakaranai.","I don't understand.","casual"),
      ("肉は食べません。","Niku wa tabemasen.","I don't eat meat.","polite")]),
    ("〜ませんでした / 〜なかった","Negative past","verb stem + ませんでした (polite) / なかった (casual)",
     [("昨日は食べませんでした。","Kinō wa tabemasen deshita.","I didn't eat yesterday.","polite"),
      ("全然わからなかった。","Zenzen wakaranakatta.","I had no idea at all.","casual"),
      ("傘を持ってきませんでした。","Kasa o motte kimasen deshita.","I didn't bring an umbrella.","polite")]),
    ("〜たい / 〜たいです","Want to do something","verb stem + たい (casual) / たいです (polite)",
     [("日本に行きたいです。","Nihon ni ikitai desu.","I want to go to Japan.","polite"),
      ("もう帰りたい。","Mō kaeritai.","I want to go home already.","casual"),
      ("何か食べたいですか？","Nanika tabetai desu ka?","Do you want to eat something?","polite")]),
    ("〜できる / 〜られる","Can / able to do something","できる for nouns/する verbs / potential form for other verbs",
     [("日本語が話せます。","Nihongo ga hanasemasu.","I can speak Japanese.","polite"),
      ("泳げない。","Oyogenai.","I can't swim.","casual"),
      ("カードで払えますか？","Kādo de haraemasu ka?","Can I pay by card?","polite")]),
    ("〜なければならない / 〜ないといけない","Must / have to","ない-form + なければならない (formal) / ないといけない (casual)",
     [("明日早く起きなければなりません。","Ashita hayaku okinakereba narimasen.","I have to wake up early tomorrow.","polite"),
      ("行かなきゃ。","Ikanakya.","I gotta go.","casual"),
      ("薬を飲まないといけません。","Kusuri o nomanai to ikemasen.","I have to take my medicine.","polite")]),
    ("〜た方がいい / 〜ない方がいい","Should / shouldn't","た-form + 方がいい / ない-form + 方がいい",
     [("病院に行った方がいいですよ。","Byōin ni itta hō ga ii desu yo.","You should go to the hospital.","polite"),
      ("そこには行かない方がいい。","Soko ni wa ikanai hō ga ii.","You'd better not go there.","casual"),
      ("早めに予約した方がいいですよ。","Hayame ni yoyaku shita hō ga ii desu yo.","You should book early.","polite")]),
    ("〜たことがある / 〜たことがない","Have / haven't done before","verb た-form + ことがある/ない",
     [("富士山に登ったことがあります。","Fujisan ni nobotta koto ga arimasu.","I have climbed Mt Fuji.","polite"),
      ("納豆を食べたことがない。","Nattō o tabeta koto ga nai.","I've never eaten natto.","casual"),
      ("日本に来たことはありますか？","Nihon ni kita koto wa arimasu ka?","Have you ever been to Japan?","polite")]),
    ("〜てみる","Try doing something","verb て-form + みる",
     [("食べてみます。","Tabete mimasu.","I'll try eating it.","polite"),
      ("やってみた。","Yatte mita.","I gave it a try.","casual"),
      ("着てみてもいいですか？","Kite mite mo ii desu ka?","Can I try it on?","polite")]),
    ("〜るところ / 〜たところ","About to / just did","dictionary form + ところ / た-form + ところ",
     [("今から出るところです。","Ima kara deru tokoro desu.","I'm just about to leave.","polite"),
      ("ちょうど着いたところ。","Chōdo tsuita tokoro.","I just arrived.","casual"),
      ("今、食べているところです。","Ima, tabete iru tokoro desu.","I'm in the middle of eating.","polite")]),
    ("〜から / 〜ので","Because / the reason is","reason + から (casual/direct) / ので (polite/soft)",
     [("疲れたので、帰ります。","Tsukareta node, kaerimasu.","I'm tired so I'm going home.","polite"),
      ("お金がないから、行けない。","Okane ga nai kara, ikenai.","I can't go because I have no money.","casual"),
      ("雨が降っているので、傘を持ってください。","Ame ga futte iru node, kasa o motte kudasai.","It's raining so please take an umbrella.","polite")]),
    ("〜たら","If / when (condition)","verb た-form + ら / noun + だったら",
     [("着いたら連絡してください。","Tsuitara renraku shite kudasai.","Please contact me when you arrive.","polite"),
      ("もし雨が降ったら、行かない。","Moshi ame ga futtara, ikanai.","If it rains, I won't go.","casual"),
      ("終わったら教えてください。","Owattara oshiete kudasai.","Please let me know when it's done.","polite")]),
    ("あげる / もらう / くれる","Giving and receiving","あげる = give (outward) / もらう = receive / くれる = give to me",
     [("友達にプレゼントをあげた。","Tomodachi ni purezento o ageta.","I gave a present to my friend.","casual"),
      ("先生に教えてもらいました。","Sensei ni oshiete moraimashita.","I had the teacher teach me.","polite"),
      ("友達が手伝ってくれた。","Tomodachi ga tetsudatte kureta.","My friend helped me.","casual")]),
    ("〜てもいい / 〜てはいけない","Permission and prohibition","て-form + もいい (OK) / て-form + はいけない (not allowed)",
     [("ここに座ってもいいですか？","Koko ni suwatte mo ii desu ka?","May I sit here?","polite"),
      ("写真を撮ってもいい？","Shashin o totte mo ii?","Can I take a photo?","casual"),
      ("ここで煙草を吸ってはいけません。","Koko de tabako o sutte wa ikemasen.","You must not smoke here.","polite")]),
]

def grammar_sd():
    rows = []
    for pat, concept, construction, examples in GRAMMAR_PATTERNS:
        rows.append({"c":"Grammar Patterns","i":"grammar","q":pat+" "+concept,
                     "pj":pat,"pr":concept,"pe":concept,
                     "n":construction,"s":True})
        for jp,rd,en,reg in examples:
            rows.append({"c":"Grammar Patterns","i":"grammar","q":concept+" "+pat,
                         "pj":jp,"pr":rd,"pe":en,"n":pat+" — "+concept,"s":True})
    return rows

# ── Grammar panel HTML ─────────────────────────────────────────────────
def grammar_panel_html():
    cards = ""
    for pat, concept, construction, examples in GRAMMAR_PATTERNS:
        exs = ""
        for jp,rd,en,reg in examples:
            badge = f'<span class="greg {"pol" if reg=="polite" else "cas"}">{"Polite" if reg=="polite" else "Casual"}</span>'
            exs += (f'<div class="gex">'
                    f'<div class="gjp">{jp} {badge}</div>'
                    f'<div class="grd">{rd}</div>'
                    f'<div class="gen">{en}</div>'
                    f'</div>')
        cards += (f'<div class="gcard">'
                  f'<div class="ghdr"><div class="gpat">{pat}</div><div class="gcon">{concept}</div></div>'
                  f'<div class="gform"><strong>Construction:</strong> {construction}</div>'
                  f'{exs}'
                  f'</div>')
    return (f'<div class="panel" id="p-grammar">'
            f'<div class="phdr">'
            f'<button class="back" data-action="home"><i class="ti ti-chevron-left" aria-hidden="true"></i> Topics</button>'
            f'<span class="ptitle">Grammar Patterns</span><span class="pspc"></span></div>'
            f'<div class="pbody">'
            f'<div class="snote"><i class="ti ti-info-circle sni" aria-hidden="true"></i>'
            f'Each card shows one pattern you apply to any verb. Green = polite form · Blue = casual form.</div>'
            f'{cards}</div></div>')

# ── N5 Kanji data ──────────────────────────────────────────────────────
KANJI_GROUPS = [
    ("Numbers — 数",[
        ("一","イチ・イツ","ひと(つ)","One","一月","ichigatsu","January",1),
        ("二","ニ","ふた(つ)","Two","二人","futari","Two people",2),
        ("三","サン","み(っつ)","Three","三月","sangatsu","March",3),
        ("四","シ","よ(っつ)・よん","Four","四月","shigatsu","April",5),
        ("五","ゴ","いつ(つ)","Five","五月","gogatsu","May",4),
        ("六","ロク","む(っつ)","Six","六月","rokugatsu","June",4),
        ("七","シチ","なな(つ)","Seven","七月","shichigatsu","July",2),
        ("八","ハチ","やっ(つ)","Eight","八月","hachigatsu","August",2),
        ("九","ク・キュウ","ここの(つ)","Nine","九月","kugatsu","September",2),
        ("十","ジュウ","とお","Ten","十月","jūgatsu","October",2),
        ("百","ヒャク","—","Hundred","百円","hyaku-en","100 yen",6),
        ("千","セン","ち","Thousand","千円","sen-en","1,000 yen",3),
        ("万","マン・バン","—","Ten thousand","一万円","ichiman-en","10,000 yen",3),
        ("円","エン","まる","Yen / Circle","百円","hyaku-en","100 yen",4),
    ]),
    ("Time — 時間",[
        ("年","ネン","とし","Year","今年","kotoshi","This year",6),
        ("月","ガツ・ゲツ","つき","Month / Moon","来月","raigetsu","Next month",4),
        ("日","ニチ・ジツ","ひ・か","Day / Sun","今日","kyō","Today",4),
        ("時","ジ","とき","Time / Hour","何時","nanji","What time",10),
        ("分","フン・ブン","わ(かる)","Minute / Understand","三十分","sanjuppun","30 minutes",4),
        ("半","ハン","なか(ば)","Half","三時半","sanji han","3:30",5),
        ("前","ゼン","まえ","Before / Front","午前","gozen","AM",9),
        ("後","ゴ・コウ","あと・うし(ろ)","After / Behind","午後","gogo","PM",9),
        ("今","コン・キン","いま","Now / This","今日","kyō","Today",4),
        ("毎","マイ","—","Every","毎日","mainichi","Every day",6),
        ("週","シュウ","—","Week","来週","raishū","Next week",11),
        ("間","カン","あいだ・ま","Interval / Between","時間","jikan","Time (duration)",12),
    ]),
    ("People & Family — 人・家族",[
        ("人","ジン・ニン","ひと","Person","日本人","nihonjin","Japanese person",2),
        ("父","フ","ちち","Father","父親","chichioya","Father",4),
        ("母","ボ","はは","Mother","母親","hahaoya","Mother",5),
        ("子","シ・ス","こ","Child","子ども","kodomo","Child",3),
        ("女","ジョ・ニョ","おんな","Woman","女の人","onna no hito","Woman",3),
        ("男","ダン・ナン","おとこ","Man","男の人","otoko no hito","Man",7),
        ("友","ユウ","とも","Friend","友達","tomodachi","Friend",4),
        ("先","セン","さき","Previous / Ahead","先生","sensei","Teacher",6),
        ("生","セイ・ショウ","い(きる)","Life / Born","学生","gakusei","Student",5),
    ]),
    ("Direction & Position — 方向・位置",[
        ("上","ジョウ","うえ","Up / Above","上手","jōzu","Skilled",3),
        ("下","カ・ゲ","した","Down / Below","地下","chika","Underground",3),
        ("中","チュウ","なか","Middle / Inside","中国","chūgoku","China",4),
        ("右","ウ・ユウ","みぎ","Right","右側","migigawa","Right side",5),
        ("左","サ","ひだり","Left","左側","hidarigawa","Left side",5),
        ("北","ホク","きた","North","北口","kitaguchi","North exit",5),
        ("南","ナン","みなみ","South","南口","minamiguchi","South exit",9),
        ("東","トウ","ひがし","East","東京","tōkyō","Tokyo",8),
        ("西","セイ・サイ","にし","West","関西","kansai","Kansai region",6),
        ("外","ガイ・ゲ","そと","Outside","外国","gaikoku","Foreign country",5),
    ]),
    ("Nature & Weather — 自然・天気",[
        ("天","テン","あま・あめ","Sky / Heaven","天気","tenki","Weather",4),
        ("気","キ・ケ","—","Spirit / Air","天気","tenki","Weather",10),
        ("水","スイ","みず","Water","水曜日","sui-yōbi","Wednesday",4),
        ("火","カ","ひ","Fire","火曜日","ka-yōbi","Tuesday",4),
        ("木","モク・ボク","き","Tree / Wood","木曜日","moku-yōbi","Thursday",4),
        ("金","キン・コン","かね","Gold / Money","金曜日","kin-yōbi","Friday",8),
        ("土","ド・ト","つち","Earth / Soil","土曜日","do-yōbi","Saturday",3),
        ("山","サン","やま","Mountain","富士山","fujisan","Mt Fuji",3),
        ("川","セン","かわ","River","川口","kawaguchi","Kawaguchi",3),
        ("空","クウ","そら","Sky / Empty","空港","kūkō","Airport",8),
        ("花","カ","はな","Flower","花見","hanami","Flower viewing",7),
    ]),
    ("Body — 体",[
        ("目","モク","め","Eye","目薬","megusuri","Eye drops",5),
        ("耳","ジ","みみ","Ear","耳鼻科","jibi-ka","ENT clinic",6),
        ("口","コウ・ク","くち","Mouth","入口","iriguchi","Entrance",3),
        ("手","シュ","て","Hand","手紙","tegami","Letter",4),
        ("足","ソク","あし","Foot / Leg","足りない","tarinai","Not enough",7),
        ("力","リョク・リキ","ちから","Power","全力","zenryoku","Full power",2),
    ]),
    ("School & Learning — 学校",[
        ("学","ガク","まな(ぶ)","Study / Learn","大学","daigaku","University",8),
        ("校","コウ","—","School","学校","gakkō","School",10),
        ("語","ゴ","かた(る)","Language","日本語","nihongo","Japanese",14),
        ("読","ドク","よ(む)","Read","読書","dokusho","Reading",14),
        ("書","ショ","か(く)","Write","教科書","kyōkasho","Textbook",10),
        ("聞","ブン・モン","き(く)","Listen / Hear","新聞","shinbun","Newspaper",14),
        ("話","ワ","はな(す)","Talk / Speech","会話","kaiwa","Conversation",13),
        ("見","ケン","み(る)","See / Look","見物","kenbutsu","Sightseeing",7),
        ("字","ジ","あざ","Character","漢字","kanji","Kanji",6),
        ("文","ブン・モン","ふみ","Sentence","文章","bunshō","Sentence / Text",4),
    ]),
    ("Food & Eating — 食べ物",[
        ("食","ショク","た(べる)","Eat / Food","食堂","shokudō","Cafeteria",9),
        ("飲","イン","の(む)","Drink","飲み物","nomimono","Beverages",12),
        ("米","マイ・ベイ","こめ","Rice","白米","hakumai","White rice",6),
    ]),
    ("Places & Transport — 場所・交通",[
        ("国","コク","くに","Country","外国","gaikoku","Foreign country",8),
        ("駅","エキ","—","Station","東京駅","tōkyō-eki","Tokyo Station",14),
        ("電","デン","—","Electricity","電車","densha","Train",13),
        ("車","シャ","くるま","Car","電車","densha","Train",7),
        ("道","ドウ・トウ","みち","Road","道路","dōro","Road",12),
        ("出","シュツ","で(る)","Exit / Come out","出口","deguchi","Exit",5),
        ("入","ニュウ","い(る)","Enter","入口","iriguchi","Entrance",2),
        ("店","テン","みせ","Shop","本店","honten","Main store",8),
        ("会","カイ・エ","あ(う)","Meet","会社","kaisha","Company",6),
        ("社","シャ","やしろ","Company","会社","kaisha","Company",7),
    ]),
    ("Verbs & Actions — 動詞",[
        ("行","コウ・ギョウ","い(く)","Go","旅行","ryokō","Travel",6),
        ("来","ライ","く(る)","Come","来年","rainen","Next year",7),
        ("帰","キ","かえ(る)","Return home","帰国","kikoku","Return home",10),
        ("買","バイ","か(う)","Buy","買い物","kaimono","Shopping",12),
        ("言","ゲン・ゴン","い(う)","Say / Speak","言葉","kotoba","Word / Language",7),
        ("思","シ","おも(う)","Think","思い出","omoide","Memory",9),
        ("知","チ","し(る)","Know","知人","chijin","Acquaintance",8),
        ("立","リツ","た(つ)","Stand","起立","kiritsu","Stand up",5),
    ]),
    ("Adjectives & Descriptions — 形容詞",[
        ("大","ダイ・タイ","おお(きい)","Big / Large","大学","daigaku","University",3),
        ("小","ショウ","ちい(さい)","Small","小学校","shōgakkō","Primary school",3),
        ("高","コウ","たか(い)","Tall / Expensive","高校","kōkō","High school",10),
        ("安","アン","やす(い)","Cheap / Safe","安心","anshin","Peace of mind",6),
        ("新","シン","あたら(しい)","New","新幹線","shinkansen","Bullet train",13),
        ("古","コ","ふる(い)","Old","古本","furuhon","Second-hand book",5),
        ("白","ハク","しろ","White","白米","hakumai","White rice",5),
        ("黒","コク","くろ","Black","黒板","kokuban","Blackboard",11),
        ("長","チョウ","なが(い)","Long / Chief","社長","shachō","Company president",8),
        ("多","タ","おお(い)","Many / Much","多数","tasū","Majority",6),
        ("少","ショウ","すく(ない)","Few / Little","少し","sukoshi","A little",4),
        ("好","コウ","す(き)","Like / Fond of","好き","suki","Like",6),
    ]),
]

def kanji_sd():
    rows = []
    for grp, kanjis in KANJI_GROUPS:
        for k,on,kun,en,ex,exr,exm,s in kanjis:
            rows.append({"c":"N5 Kanji","i":"kanji",
                         "q":f"{k} {en} {on} {kun} {ex} {exm}",
                         "pj":k,"pr":f"On: {on} · Kun: {kun}","pe":en,
                         "n":f"{ex} ({exr}) = {exm} · {s} strokes · {grp}","s":True})
    return rows

def kanji_panel_html():
    groups_html = ""
    for grp, kanjis in KANJI_GROUPS:
        cards = ""
        for k,on,kun,en,ex,exr,exm,s in kanjis:
            cards += (f'<div class="kc" tabindex="0">'
                      f'<div class="kc-top"><span class="kchar">{k}</span>'
                      f'<span class="kstrokes">{s} strokes</span></div>'
                      f'<div class="kreadings">'
                      f'<span class="kron"><span class="krlabel">On</span>{on}</span>'
                      f'<span class="krun"><span class="krlabel">Kun</span>{kun}</span></div>'
                      f'<div class="kmeaning">{en}</div>'
                      f'<div class="kex"><span class="kexk">{ex}</span>'
                      f'<span class="kexr">{exr}</span>'
                      f'<span class="kexm">{exm}</span></div>'
                      f'</div>')
        groups_html += f'<div class="sh">{grp}</div><div class="kgrid">{cards}</div>\n'
    return (f'<div class="panel" id="p-kanji">'
            f'<div class="phdr">'
            f'<button class="back" data-action="home"><i class="ti ti-chevron-left" aria-hidden="true"></i> Topics</button>'
            f'<span class="ptitle">N5 Kanji</span><span class="pspc"></span></div>'
            f'<div class="pbody">'
            f'<div class="snote"><i class="ti ti-info-circle sni" aria-hidden="true"></i>'
            f'105 N5 kanji grouped by topic. On = Chinese reading · Kun = Japanese reading.</div>'
            f'{groups_html}</div></div>')

# ── Numbers panel HTML ─────────────────────────────────────────────────
def numbers_panel_html():
    def mc(jp,rd,en,cls=""):
        return f'<div class="mc {cls}"><span class="mj">{jp}</span><span class="mr">{rd}</span><span class="me">{en}</span></div>'
    return (
        '<div class="panel" id="p-numbers">'
        '<div class="phdr">'
        '<button class="back" data-action="home"><i class="ti ti-chevron-left" aria-hidden="true"></i> Topics</button>'
        '<span class="ptitle">Numbers &amp; Time</span><span class="pspc"></span></div>'
        '<div class="pbody">'
        '<div class="snote"><i class="ti ti-info-circle sni" aria-hidden="true"></i>'
        'Reference items shown as single entries. Days, months, counters, and money systems.</div>'

        '<div class="sh">Relative Days</div>'
        '<div class="mx">'
        + mc("一昨日","Ototoi","Day before yesterday")
        + mc("昨日","Kinō","Yesterday")
        + mc("今日","Kyō","Today","hi")
        + mc("明日","Ashita","Tomorrow")
        + mc("明後日","Asatte","Day after tomorrow")
        + '</div>'

        '<div class="sh">Relative Weeks</div>'
        '<div class="mx">'
        + mc("先々週","Senseishū","2 weeks ago")
        + mc("先週","Senshū","Last week")
        + mc("今週","Konshū","This week","hi")
        + mc("来週","Raishū","Next week")
        + mc("再来週","Saraishū","Week after next")
        + '</div>'

        '<div class="sh">Relative Months &amp; Years</div>'
        '<div class="mx">'
        + mc("先月","Sengetsu","Last month")
        + mc("今月","Kongetsu","This month","hi")
        + mc("来月","Raigetsu","Next month")
        + '</div>'
        '<div class="mx">'
        + mc("去年","Kyonen","Last year")
        + mc("今年","Kotoshi","This year","hi")
        + mc("来年","Rainen","Next year")
        + '</div>'

        '<div class="sh">Days of the Week</div>'
        '<div class="mx">'
        + mc("月曜日","Getsu-yōbi","Mon")
        + mc("火曜日","Ka-yōbi","Tue")
        + mc("水曜日","Sui-yōbi","Wed")
        + mc("木曜日","Moku-yōbi","Thu")
        + mc("金曜日","Kin-yōbi","Fri")
        + mc("土曜日","Do-yōbi","Sat","sat")
        + mc("日曜日","Nichi-yōbi","Sun","sun")
        + '</div>'

        '<div class="sh">Months of the Year</div>'
        '<div class="mx">'
        + mc("1月","Ichigatsu","January")
        + mc("2月","Nigatsu","February")
        + mc("3月","Sangatsu","March")
        + mc("4月","Shigatsu","April")
        + mc("5月","Gogatsu","May")
        + mc("6月","Rokugatsu","June")
        + '</div>'
        '<div class="mx">'
        + mc("7月","Shichigatsu","July")
        + mc("8月","Hachigatsu","August")
        + mc("9月","Kugatsu","September")
        + mc("10月","Jūgatsu","October")
        + mc("11月","Jūichigatsu","November")
        + mc("12月","Jūnigatsu","December")
        + '</div>'

        '<div class="sh">Calendar Irregulars</div>'
        '<div class="mx">'
        + mc("1日 ついたち","Tsuitachi","1st","ir")
        + mc("2日 ふつか","Futsuka","2nd","ir")
        + mc("3日 みっか","Mikka","3rd","ir")
        + mc("4日 よっか","Yokka","4th","ir")
        + mc("5日 いつか","Itsuka","5th","ir")
        + '</div>'
        '<div class="mx">'
        + mc("6日 むいか","Muika","6th","ir")
        + mc("7日 なのか","Nanoka","7th","ir")
        + mc("8日 ようか","Yōka","8th","ir")
        + mc("9日 ここのか","Kokonoka","9th","ir")
        + mc("10日 とおか","Tōka","10th","ir")
        + '</div>'
        '<div class="mx">'
        + mc("14日 じゅうよっか","Jūyokka","14th","ir")
        + mc("20日 はつか","Hatsuka","20th","ir")
        + mc("24日 にじゅうよっか","Nijūyokka","24th","ir")
        + '</div>'

        '<div class="sh">Seasons</div>'
        '<div class="mx">'
        + mc("春 はる","Haru","Spring")
        + mc("夏 なつ","Natsu","Summer")
        + mc("秋 あき","Aki","Autumn")
        + mc("冬 ふゆ","Fuyu","Winter")
        + '</div>'

        '<div class="sh">Time Expressions</div>'
        '<div class="pc s"><div class="ph">'
        '<div class="pjp">今何時ですか？</div>'
        '<div class="prd">Ima nanji desu ka?</div>'
        '<div class="pen">What time is it?</div>'
        '</div><div class="pnote">何時 = what time. 〜時〜分 = [hour]:[minute]. 三時半 (sanji han) = 3:30. 半 = half past.</div></div>'

        '<div class="pc s"><div class="ph">'
        '<div class="pjp">午前 ／ 午後</div>'
        '<div class="prd">Gozen / Gogo</div>'
        '<div class="pen">AM / PM</div>'
        '</div><div class="pnote">午前 = before noon. 午後 = after noon. 正午 (shōgo) = exactly noon.</div></div>'

        '<div class="sh">Essential Counters</div>'
        '<div class="pc s"><div class="ph">'
        '<div class="pjp">つ System — General Objects</div>'
        '<div class="prd">Hitotsu, Futatsu, Mittsu, Yottsu, Itsutsu, Muttsu, Nanatsu, Yattsu, Kokonotsu, Tō</div>'
        '<div class="pen">一つ・二つ・三つ・四つ・五つ・六つ・七つ・八つ・九つ・十</div>'
        '</div><div class="pnote">All irregular 1–10 — must memorise. After 10 use regular numbers.</div></div>'

        '<div class="pc s"><div class="ph">'
        '<div class="pjp">人 System — People</div>'
        '<div class="prd">Hitori · Futari · Sannin · Yonin · Gonin…</div>'
        '<div class="pen">一人 (Hitori)・二人 (Futari)・三人 (Sannin)・四人 (Yonin)…</div>'
        '</div><div class="pnote">一人 and 二人 are completely irregular. From 三人: number + 人 (nin).</div></div>'

        '<div class="pc s"><div class="ph">'
        '<div class="pjp">枚・本・冊・台</div>'
        '<div class="prd">Mai · Hon · Satsu · Dai</div>'
        '<div class="pen">Flat things · Long things · Books · Machines</div>'
        '</div><div class="pnote">枚=paper/tickets. 本=bottles/pens — irregular: Ippon/Nihon/Sanbon. 冊=books. 台=cars/appliances.</div></div>'

        '<div class="sh">Money &amp; Large Numbers</div>'
        '<div class="pc s"><div class="ph">'
        '<div class="pjp">万 (Man) = 10,000</div>'
        '<div class="prd">Japanese groups numbers in units of 10,000 not 1,000</div>'
        '<div class="pen">千 (1,000) · 一万 (10,000) · 十万 (100,000) · 百万 (1,000,000)</div>'
        '</div><div class="pnote">¥50,000 = 五万円 (goman en). Think of 万 as the Japanese comma position.</div></div>'

        '</div></div>'
    )

# ── CSS ────────────────────────────────────────────────────────────────
CSS = """
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}

/* ── iOS colour system ── */
:root{
  --bg:#F2F2F7;--bg2:#FFFFFF;--bg3:#E5E5EA;
  --label:#000000;--label2:rgba(60,60,67,.6);--label3:rgba(60,60,67,.3);
  --sep:rgba(60,60,67,.25);--sep2:rgba(60,60,67,.12);
  --fill:rgba(118,118,128,.12);--fill2:rgba(118,118,128,.08);
  --blue:#007AFF;--green:#34C759;--red:#FF3B30;
  --orange:#FF9500;--purple:#AF52DE;--teal:#5AC8FA;
  --indigo:#5856D6;--pink:#FF2D55;--yellow:#FFCC00;
  --brown:#A2845E;--gray:#636366;--cyan:#30B0C7;
  --pol:#34C759;--cas:#007AFF;
  --st:env(safe-area-inset-top,0px);--sb:env(safe-area-inset-bottom,0px)
}

/* Dark mode via system setting */
@media(prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#000000;--bg2:#1C1C1E;--bg3:#2C2C2E;
    --label:#FFFFFF;--label2:rgba(235,235,245,.6);--label3:rgba(235,235,245,.18);
    --sep:rgba(84,84,88,.6);--sep2:rgba(84,84,88,.3);
    --fill:rgba(118,118,128,.24);--fill2:rgba(118,118,128,.12);
    --blue:#0A84FF;--green:#30D158;--red:#FF453A;
    --orange:#FF9F0A;--purple:#BF5AF2;--teal:#5AC8F5;
    --indigo:#5E5CE6;--pink:#FF375F;--yellow:#FFD60A;
    --pol:#30D158;--cas:#0A84FF
  }
}
/* Explicit dark */
[data-theme="dark"]{
  --bg:#000000;--bg2:#1C1C1E;--bg3:#2C2C2E;
  --label:#FFFFFF;--label2:rgba(235,235,245,.6);--label3:rgba(235,235,245,.18);
  --sep:rgba(84,84,88,.6);--sep2:rgba(84,84,88,.3);
  --fill:rgba(118,118,128,.24);--fill2:rgba(118,118,128,.12);
  --blue:#0A84FF;--green:#30D158;--red:#FF453A;
  --orange:#FF9F0A;--purple:#BF5AF2;--teal:#5AC8F5;
  --indigo:#5E5CE6;--pink:#FF375F;--yellow:#FFD60A;
  --pol:#30D158;--cas:#0A84FF
}
/* Explicit light */
[data-theme="light"]{
  --bg:#F2F2F7;--bg2:#FFFFFF;--bg3:#E5E5EA;
  --label:#000000;--label2:rgba(60,60,67,.6);--label3:rgba(60,60,67,.3);
  --sep:rgba(60,60,67,.25);--sep2:rgba(60,60,67,.12);
  --fill:rgba(118,118,128,.12);--fill2:rgba(118,118,128,.08);
  --blue:#007AFF;--green:#34C759;--red:#FF3B30;
  --orange:#FF9500;--purple:#AF52DE;--teal:#5AC8FA;
  --indigo:#5856D6;--pink:#FF2D55;--yellow:#FFCC00;
  --pol:#34C759;--cas:#007AFF
}

html,body{height:100%;background:var(--bg);color:var(--label);
  font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue",sans-serif;
  overscroll-behavior:none;-webkit-font-smoothing:antialiased}
body{display:flex;flex-direction:column;min-height:100vh;min-height:-webkit-fill-available;
  padding-top:var(--st);padding-bottom:var(--sb)}

/* ── App shell ── */
#app{flex:1;display:flex;justify-content:center;padding:0;overflow:hidden}
@media(min-width:600px){#app{padding:20px 20px 0}}
#wrap{width:100%;max-width:540px;background:var(--bg);display:flex;flex-direction:column;
  height:100%;overflow:hidden;position:relative}
@media(min-width:600px){#wrap{border-radius:44px 44px 0 0;border:1px solid var(--sep);
  box-shadow:0 20px 60px rgba(0,0,0,.25)}}

/* ── Large title navigation bar ── */
#nav-large{flex-shrink:0;background:var(--bg);padding:8px 20px 6px}
#nav-large-row{display:flex;align-items:flex-end;justify-content:space-between}
#app-title{font-size:30px;font-weight:700;color:var(--label);letter-spacing:-.7px;line-height:1.1}
#app-subtitle{font-size:13px;color:var(--label2);margin-top:2px}
#theme-btn{background:none;border:none;cursor:pointer;
  width:34px;height:34px;border-radius:50%;
  display:flex;align-items:center;justify-content:center;
  color:var(--blue);flex-shrink:0;margin-bottom:2px}
#theme-btn i{font-size:22px}
#theme-btn:active{background:var(--fill)}

/* ── Inline nav bar (inside category / search) ── */
.nav-inline{flex-shrink:0;display:flex;align-items:center;
  padding:10px 12px 10px;background:var(--bg);
  border-bottom:.5px solid var(--sep);min-height:50px;gap:6px}
.nav-back{display:flex;align-items:center;gap:1px;
  background:none;border:none;color:var(--blue);
  font-size:16px;font-weight:400;cursor:pointer;padding:4px 4px 4px 0;
  white-space:nowrap;flex-shrink:0}
.nav-back i{font-size:22px}
.nav-center{flex:1;text-align:center;font-size:17px;font-weight:600;
  color:var(--label);letter-spacing:-.3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nav-right-space{width:60px;flex-shrink:0}

/* ── Search bar ── */
#search-wrap{flex-shrink:0;padding:4px 16px 12px;background:var(--bg)}
#search-pill{display:flex;align-items:center;gap:8px;
  background:var(--fill);border-radius:10px;padding:9px 12px;
  cursor:text;transition:background .15s}
#search-pill:active{background:var(--fill2)}
#search-pill i{font-size:17px;color:var(--label3);flex-shrink:0}
#search-pill-text{font-size:15px;color:var(--label3)}

/* ── Active search input ── */
#search-active{flex-shrink:0;display:none;align-items:center;
  padding:8px 16px;background:var(--bg);
  border-bottom:.5px solid var(--sep);gap:10px}
#search-active.on{display:flex}
#search-field{flex:1;display:flex;align-items:center;gap:7px;
  background:var(--fill);border-radius:10px;padding:8px 12px;
  border:1.5px solid var(--blue)}
#search-field i{font-size:15px;color:var(--blue);flex-shrink:0}
#sinp{flex:1;background:none;border:none;color:var(--label);
  font-size:15px;outline:none;min-width:0;-webkit-appearance:none}
#sinp::placeholder{color:var(--label3)}
#sclr{background:none;border:none;color:var(--label3);
  font-size:18px;cursor:pointer;padding:0;flex-shrink:0;display:none}
#sclr.on{display:block}
#cancel-btn{background:none;border:none;color:var(--blue);
  font-size:16px;cursor:pointer;padding:4px 0;flex-shrink:0;white-space:nowrap}

/* ── Viewport ── */
#vp{flex:1;position:relative;overflow:hidden}

/* ── Home screen ── */
#home{position:absolute;top:0;left:0;right:0;bottom:0;
  overflow-y:auto;-webkit-overflow-scrolling:touch;
  overscroll-behavior:contain;padding:8px 0 32px}

/* ── Inset grouped list ── */
.grp-hdr{font-size:13px;font-weight:400;color:var(--label2);
  text-transform:uppercase;letter-spacing:.06em;
  padding:10px 32px 5px}
.grp{margin:0 16px;background:var(--bg2);border-radius:12px;overflow:hidden;
  margin-bottom:6px}
.cell{display:flex;align-items:center;gap:13px;
  padding:11px 14px 11px 12px;min-height:52px;
  border-bottom:.5px solid var(--sep);cursor:pointer;
  background:var(--bg2);-webkit-tap-highlight-color:transparent}
.cell:last-child{border-bottom:none}
.cell:active{background:var(--fill2)}
.icon-badge{width:32px;height:32px;border-radius:8px;
  display:flex;align-items:center;justify-content:center;flex-shrink:0}
.icon-badge i{font-size:18px;color:#fff}
.cell-body{flex:1;min-width:0}
.cell-title{font-size:16px;color:var(--label);letter-spacing:-.2px}
.cell-sub{font-size:12px;color:var(--label2);margin-top:1px}
.cell-chev{color:var(--label3);font-size:18px;flex-shrink:0}

/* Recently viewed */
.recent-section{padding:10px 16px 24px}
.recent-hdr{font-size:13px;color:var(--label2);text-transform:uppercase;
  letter-spacing:.06em;margin-bottom:8px;padding-left:4px}
.chips{display:flex;flex-wrap:wrap;gap:7px}
.chip{display:inline-flex;align-items:center;gap:6px;
  background:var(--bg2);border-radius:20px;
  padding:6px 13px;cursor:pointer;border:none;color:var(--label)}
.chip:active{background:var(--fill2)}
.chip-icon{width:14px;height:14px;border-radius:3px;
  display:flex;align-items:center;justify-content:center;flex-shrink:0}
.chip-icon i{font-size:10px;color:#fff}
.chip-label{font-size:13px;color:var(--label)}

/* ── Panels ── */
.panel{position:absolute;top:0;left:0;right:0;bottom:0;
  display:flex;flex-direction:column;background:var(--bg);
  transform:translateX(100%);
  transition:transform .32s cubic-bezier(.25,.46,.45,.94)}
.panel.active{transform:translateX(0)}
#home.push-out{transform:translateX(-28%);
  transition:transform .32s cubic-bezier(.25,.46,.45,.94)}
#home.push-in{transform:translateX(0);
  transition:transform .32s cubic-bezier(.25,.46,.45,.94)}

/* Panel header */
.phdr{flex-shrink:0;display:flex;align-items:center;
  padding:10px 12px;background:var(--bg);
  border-bottom:.5px solid var(--sep);gap:6px;min-height:50px}
.back{display:flex;align-items:center;gap:1px;background:none;border:none;
  color:var(--blue);font-size:16px;cursor:pointer;padding:4px 4px 4px 0;
  flex-shrink:0;white-space:nowrap}
.back i{font-size:22px}
.ptitle{flex:1;text-align:center;font-size:17px;font-weight:600;
  color:var(--label);letter-spacing:-.3px}
.pspc{width:60px;flex-shrink:0}

/* Panel body */
.pbody{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch;
  overscroll-behavior:contain;padding:12px 0 80px;background:var(--bg)}

/* Section header inside panel */
.sh{font-size:13px;color:var(--label2);text-transform:uppercase;
  letter-spacing:.06em;padding:12px 32px 5px}
.sh:first-child{padding-top:4px}
.pbody .snote+.sh{padding-top:6px}

/* ── Single note banner ── */
.snote{display:flex;align-items:flex-start;gap:8px;
  background:rgba(167,139,250,.08);
  border:.5px solid rgba(167,139,250,.25);
  border-radius:10px;margin:10px 16px 4px;
  padding:10px 13px;font-size:13px;color:var(--label2);line-height:1.5}
.sni{color:#AF52DE;font-size:16px;flex-shrink:0;margin-top:1px}
[data-theme="dark"] .sni,[data-theme="dark"] .snote{color:rgba(235,235,245,.6)}
[data-theme="dark"] .sni{color:#BF5AF2}

/* ── Phrase cards ── */
.pc{margin:0 16px 9px;background:var(--bg2);border-radius:12px;overflow:hidden}
.pc.s .ph{border-left:none}
.ph{padding:11px 13px}
.ph.pol{border-left:3px solid var(--pol)}
.ph.cas{border-left:3px solid var(--cas)}
.preg{font-size:10px;text-transform:uppercase;letter-spacing:.7px;
  font-weight:700;margin-bottom:4px}
.preg.pol{color:var(--pol)}
.preg.cas{color:var(--cas)}
.pjp{font-size:16px;font-weight:600;color:var(--label);line-height:1.3}
.prd{font-size:12px;color:var(--blue);margin-top:3px;font-weight:500}
.pen{font-size:13px;color:var(--label2);margin-top:3px}
.pdiv{height:.5px;background:var(--sep2)}
.pnote{font-size:12px;color:var(--label2);
  padding:8px 13px;border-top:.5px solid var(--sep2);
  background:var(--fill2);line-height:1.5}

/* Badges */
.badge{display:inline-block;padding:2px 6px;border-radius:4px;
  font-size:10px;font-weight:700;text-transform:uppercase;
  margin-left:4px;vertical-align:middle;letter-spacing:.3px}
.bk{background:rgba(255,204,0,.15);color:var(--yellow)}
.bu{background:rgba(255,59,48,.15);color:var(--red)}
.bc{background:rgba(175,82,222,.15);color:var(--purple)}
.bs{background:rgba(52,199,89,.15);color:var(--green)}

/* ── Grammar cards ── */
.gcard{margin:0 16px 10px;background:var(--bg2);border-radius:12px;overflow:hidden}
.ghdr{padding:11px 13px 8px;border-bottom:.5px solid var(--sep2)}
.gpat{font-size:15px;font-weight:600;color:var(--label);letter-spacing:-.2px}
.gcon{font-size:12px;color:var(--label2);margin-top:3px}
.gform{padding:8px 13px;background:var(--fill2);
  border-bottom:.5px solid var(--sep2);
  font-size:12px;color:var(--label2);line-height:1.6}
.gform strong{color:var(--label);font-weight:600}
.gex{padding:9px 13px;border-bottom:.5px solid var(--sep2)}
.gex:last-child{border-bottom:none}
.gjp{font-size:15px;font-weight:600;color:var(--label);
  display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.grd{font-size:12px;color:var(--blue);margin-top:2px;font-weight:500}
.gen{font-size:13px;color:var(--label2);margin-top:3px}
.greg{font-size:10px;font-weight:700;text-transform:uppercase;
  letter-spacing:.5px;padding:2px 6px;border-radius:4px;flex-shrink:0}
.greg.pol{background:rgba(52,199,89,.12);color:var(--pol)}
.greg.cas{background:rgba(10,132,255,.12);color:var(--cas)}

/* ── Kanji grid ── */
.kgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));
  gap:8px;padding:0 16px;margin-bottom:4px}
.kc{background:var(--bg2);border-radius:12px;padding:11px;
  cursor:default;outline:none}
.kc:focus{border:.5px solid var(--blue)}
.kc-top{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:6px}
.kchar{font-size:2.2rem;font-weight:700;color:var(--label);line-height:1}
.kstrokes{font-size:10px;color:var(--label3);text-align:right;line-height:1.3;margin-top:3px}
.kreadings{display:flex;flex-direction:column;gap:3px;
  border-top:.5px solid var(--sep2);padding-top:7px;margin-bottom:6px}
.kron,.krun{font-size:11px;color:var(--label2);
  display:flex;align-items:baseline;gap:5px}
.krlabel{font-size:9px;text-transform:uppercase;letter-spacing:.5px;
  color:var(--label3);background:var(--fill);
  border-radius:3px;padding:1px 4px;flex-shrink:0}
.kmeaning{font-size:12px;font-weight:600;color:var(--label);margin-bottom:7px}
.kex{background:rgba(10,132,255,.06);
  border:.5px solid rgba(10,132,255,.2);
  border-radius:7px;padding:6px 8px;display:flex;flex-direction:column;gap:2px}
.kexk{font-size:14px;font-weight:700;color:var(--label)}
.kexr{font-size:11px;color:var(--blue);font-weight:500}
.kexm{font-size:11px;color:var(--label2)}

/* ── Matrix (numbers tab) ── */
.mx{display:flex;flex-wrap:wrap;gap:5px;padding:0 16px;margin-bottom:6px}
.mc{flex:1;min-width:70px;background:var(--bg2);
  border-radius:8px;padding:7px 4px;text-align:center}
.mc.hi{border-top:2px solid var(--blue)}
.mc.sat .mj{color:var(--green)}
.mc.sun .mj{color:var(--red)}
.mc.ir{border-top:2px solid var(--orange)}
.mj{font-size:13px;font-weight:700;color:var(--label);display:block;line-height:1.2}
.mr{font-size:10px;color:var(--blue);display:block;margin:2px 0}
.me{font-size:10px;color:var(--label2);display:block}

/* ── Search panel ── */
#sp{position:absolute;top:0;left:0;right:0;bottom:0;
  display:none;flex-direction:column;background:var(--bg)}
#sp.on{display:flex}
#sr{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:8px 0 80px}
#sl{font-size:13px;color:var(--label2);text-transform:uppercase;
  letter-spacing:.06em;padding:8px 32px 5px}
.rc{margin:0 16px 8px;background:var(--bg2);border-radius:12px;
  padding:11px 13px;cursor:pointer}
.rc:active{background:var(--fill2)}
.rtag{font-size:11px;color:var(--label2);margin-bottom:4px;
  display:flex;align-items:center;gap:5px}
.rtag-dot{width:12px;height:12px;border-radius:3px;
  display:inline-flex;align-items:center;justify-content:center;flex-shrink:0}
.rtag-dot i{font-size:8px;color:#fff}
.rjp{font-size:15px;font-weight:600;color:var(--label)}
.rrd{font-size:12px;color:var(--blue);margin-top:2px;font-weight:500}
.ren{font-size:13px;color:var(--label2);margin-top:3px}
.rnote{font-size:11px;color:var(--label3);margin-top:4px;line-height:1.4}
em{background:rgba(255,204,0,.25);color:var(--yellow);
  font-style:normal;border-radius:2px;padding:0 2px}

/* ── Toast ── */
#toast{position:fixed;bottom:calc(24px + var(--sb));left:50%;
  transform:translateX(-50%) translateY(80px);
  background:var(--bg3);color:var(--label);
  padding:10px 18px;border-radius:20px;font-size:14px;
  transition:transform .3s ease;z-index:999;white-space:nowrap;pointer-events:none;
  box-shadow:0 4px 20px rgba(0,0,0,.2)}
#toast.on{transform:translateX(-50%) translateY(0)}

/* ── Install banner / iOS tip ── */
#ib{display:none;align-items:center;gap:10px;padding:10px 16px;
  background:var(--bg2);border-bottom:.5px solid var(--sep);font-size:13px}
#ib.on{display:flex}
#ib .ibt{color:var(--label2);flex:1}
#ib .ibt strong{color:var(--label)}
#ib .ibi{padding:6px 14px;background:var(--blue);color:#fff;border:none;
  border-radius:8px;font-size:13px;font-weight:600;cursor:pointer}
#ib .ibd{background:none;border:none;color:var(--label3);font-size:18px;cursor:pointer}
#ios-tip{display:none;padding:9px 16px;background:var(--bg2);
  border-bottom:.5px solid var(--sep);font-size:13px;color:var(--label2);text-align:center}
#ios-tip.on{display:block}
#ios-tip strong{color:var(--blue)}
"""

# ── JS ─────────────────────────────────────────────────────────────────
def build_js(sd_json, cat_meta_js, pwa=True):
    sw_line = "if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(function(){});" if pwa else "// No SW for standalone"
    return """(function(){
var SD=""" + sd_json + """;
var CAT_META=""" + cat_meta_js + """;
var recents=[],MAX_R=6,curCat=null;

// ── Theme toggle ──
var themes=['system','light','dark'];
var themeIdx=0;
var themeIcons=['ti-device-laptop','ti-sun','ti-moon'];
var themeLabels=['System','Light','Dark'];
function applyTheme(){
  var t=themes[themeIdx];
  var html=document.documentElement;
  if(t==='system') html.removeAttribute('data-theme');
  else html.setAttribute('data-theme',t);
  var btn=document.getElementById('theme-btn');
  btn.innerHTML='<i class="ti '+themeIcons[themeIdx]+'" aria-hidden="true"></i>';
  btn.setAttribute('aria-label','Theme: '+themeLabels[themeIdx]);
}
document.getElementById('theme-btn').addEventListener('click',function(){
  themeIdx=(themeIdx+1)%3; applyTheme();
  showToast(themeLabels[themeIdx]+' mode');
});

// ── Navigation ──
function goHome(){
  var home=document.getElementById('home');
  document.querySelectorAll('.panel').forEach(function(p){p.classList.remove('active');});
  document.getElementById('sp').classList.remove('on');
  home.style.display='block';
  home.classList.remove('push-out');
  curCat=null;
  // clear search
  var inp=document.getElementById('sinp');
  if(inp.value){inp.value='';document.getElementById('sclr').classList.remove('on');}
  hideSearchActive();
}

function openCat(id){
  var home=document.getElementById('home');
  var panel=document.getElementById('p-'+id);
  if(!panel) return;
  // animate home out
  home.classList.add('push-out');
  // show panel
  document.querySelectorAll('.panel').forEach(function(p){p.classList.remove('active');});
  document.getElementById('sp').classList.remove('on');
  setTimeout(function(){
    home.style.display='none';
    home.classList.remove('push-out');
    panel.classList.add('active');
    var body=panel.querySelector('.pbody');
    if(body) body.scrollTop=0;
  },50);
  curCat=id; addRecent(id);
}

// ── Search ──
function showSearchActive(){
  document.getElementById('search-wrap').style.display='none';
  document.getElementById('nav-large').style.display='none';
  document.getElementById('search-active').classList.add('on');
  document.getElementById('sinp').focus();
}
function hideSearchActive(){
  document.getElementById('search-active').classList.remove('on');
  document.getElementById('search-wrap').style.display='';
  document.getElementById('nav-large').style.display='';
  document.getElementById('sp').classList.remove('on');
}

document.getElementById('search-pill').addEventListener('click',showSearchActive);
document.getElementById('cancel-btn').addEventListener('click',function(){
  document.getElementById('sinp').value='';
  document.getElementById('sclr').classList.remove('on');
  hideSearchActive();
  if(curCat){
    document.getElementById('home').style.display='none';
    var p=document.getElementById('p-'+curCat);
    if(p) p.classList.add('active');
  } else {
    document.getElementById('home').style.display='block';
  }
  document.getElementById('sp').classList.remove('on');
});

function esc(s){return s.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&');}
function hi(t,q){if(!t||!q) return t||''; try{return t.replace(new RegExp('('+esc(q)+')','gi'),'<em>$1</em>');}catch(e){return t;}}

document.getElementById('sinp').addEventListener('input',function(){
  var q=this.value;
  document.getElementById('sclr').classList.toggle('on',q.length>0);
  runSearch(q);
});
document.getElementById('sclr').addEventListener('click',function(){
  document.getElementById('sinp').value='';
  this.classList.remove('on');
  document.getElementById('sp').classList.remove('on');
  document.getElementById('sinp').focus();
});

function runSearch(q){
  var sq=q.toLowerCase().trim();
  var sl=document.getElementById('sl');
  var sc=document.getElementById('sc');
  var sp=document.getElementById('sp');
  if(!sq){sp.classList.remove('on');return;}
  sp.classList.add('on');
  document.querySelectorAll('.panel').forEach(function(p){p.classList.remove('active');});
  document.getElementById('home').style.display='none';
  var hits=SD.filter(function(d){
    return(d.pj+d.pr+d.pe+(d.cj||'')+(d.cr||'')+(d.ce||'')+d.n+d.q).toLowerCase().indexOf(sq)>=0;
  });
  sl.textContent=hits.length+' result'+(hits.length!==1?'s':'')+' for "'+q+'"';
  sc.innerHTML=hits.map(function(d){
    var meta=CAT_META[d.i]||{icon:'ti-bookmark',color:'#636366'};
    var casH=d.s?'':('<div style="border-top:.5px solid var(--sep2);margin:5px 0"></div>'
      +'<div style="font-size:10px;text-transform:uppercase;letter-spacing:.7px;color:var(--cas);font-weight:700;margin-bottom:3px">Casual</div>'
      +'<div class="rjp">'+hi(d.cj,q)+'</div>'
      +'<div class="rrd">'+hi(d.cr,q)+'</div>'
      +'<div class="ren">'+hi(d.ce,q)+'</div>');
    return '<div class="rc" data-id="'+d.i+'">'
      +'<div class="rtag"><span class="rtag-dot" style="background:'+meta.color+'"><i class="ti '+meta.icon+'" aria-hidden="true"></i></span>'+d.c+'</div>'
      +'<div style="font-size:10px;text-transform:uppercase;letter-spacing:.7px;color:var(--pol);font-weight:700;margin-bottom:3px">Polite</div>'
      +'<div class="rjp">'+hi(d.pj,q)+'</div>'
      +'<div class="rrd">'+hi(d.pr,q)+'</div>'
      +'<div class="ren">'+hi(d.pe,q)+'</div>'
      +casH
      +'<div class="rnote">'+hi(d.n,q)+'</div></div>';
  }).join('');
}

// ── Recently viewed ──
function addRecent(id){
  recents=recents.filter(function(r){return r!==id;});
  recents.unshift(id);
  if(recents.length>MAX_R) recents=recents.slice(0,MAX_R);
  renderRecents();
}
function renderRecents(){
  var el=document.getElementById('chips');
  if(!recents.length){
    el.innerHTML='<span style="font-size:13px;color:var(--label3)">No recent topics yet</span>';
    return;
  }
  el.innerHTML=recents.map(function(id){
    var meta=CAT_META[id]||{icon:'ti-bookmark',color:'#636366',label:id};
    return('<button class="chip" data-id="'+id+'">'
      +'<span class="chip-icon" style="background:'+meta.color+'"><i class="ti '+meta.icon+'" aria-hidden="true"></i></span>'
      +'<span class="chip-label">'+meta.label+'</span></button>');
  }).join('');
}

// ── Delegated events ──
document.addEventListener('click',function(e){
  var id_el=e.target.closest('[data-id]');
  if(id_el){openCat(id_el.getAttribute('data-id'));return;}
  var back=e.target.closest('[data-action="home"]');
  if(back){goHome();return;}
  if(e.target.id==='ibtn'){if(dp){dp.prompt();dp.userChoice.then(function(){dp=null;document.getElementById('ib').classList.remove('on');});}return;}
  if(e.target.id==='idis'){document.getElementById('ib').classList.remove('on');return;}
});

// ── PWA install ──
var dp=null;
window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();dp=e;document.getElementById('ib').classList.add('on');});
window.addEventListener('appinstalled',function(){document.getElementById('ib').classList.remove('on');});
if(/iphone|ipad|ipod/i.test(navigator.userAgent)&&!window.navigator.standalone)document.getElementById('ios-tip').classList.add('on');
""" + sw_line + """

// ── Toast ──
var toast=document.getElementById('toast');
function showToast(m,ms){toast.textContent=m;toast.classList.add('on');setTimeout(function(){toast.classList.remove('on');},ms||2500);}
var _wasOnline=navigator.onLine;
window.addEventListener('offline',function(){if(_wasOnline)showToast('Offline — app still works',3500);_wasOnline=false;});
window.addEventListener('online',function(){_wasOnline=true;showToast('Back online');});

})();"""

# ── Build HTML ─────────────────────────────────────────────────────────
def build_html(pwa=True):
    # Collect all search data
    sd = search_entries(ALL_CATS)
    sd += NUMBERS_SD
    sd += grammar_sd()
    sd += kanji_sd()
    sd_json = json.dumps(sd, ensure_ascii=False)

    # Category metadata for search results and chips
    ref_cats = [
        {"id":"numbers","label":"Numbers & Time","icon":"ti-clock","color":"#FF3B30"},
        {"id":"grammar","label":"Grammar Patterns","icon":"ti-pencil","color":"#636366"},
        {"id":"kanji","label":"N5 Kanji","icon":"ti-language","color":"#A2845E"},
    ]
    all_meta = ALL_CATS + ref_cats
    cat_meta_js = "{" + ",".join(
        f'"{c["id"]}":{{"icon":"{c["icon"]}","color":"{c["color"]}","label":"{c["label"]}"}}'
        for c in all_meta
    ) + "}"

    # Build home screen rows
    home_rows = ""
    for grp_name, grp_cats in GROUPS:
        home_rows += f'<div class="grp-hdr">{grp_name}</div>\n<div class="grp">\n'
        if grp_cats:
            for cat in grp_cats:
                home_rows += (
                    f'<div class="cell" data-id="{cat["id"]}">'
                    f'<div class="icon-badge" style="background:{cat["color"]}">'
                    f'<i class="ti {cat["icon"]}" aria-hidden="true"></i></div>'
                    f'<div class="cell-body">'
                    f'<div class="cell-title">{cat["label"]}</div>'
                    f'<div class="cell-sub">{cat["subtitle"]}</div>'
                    f'</div>'
                    f'<i class="ti ti-chevron-right cell-chev" aria-hidden="true"></i>'
                    f'</div>\n'
                )
        else:
            # Reference group — hardcoded
            for rc in ref_cats:
                subs = {"numbers":"Days, counters, money, seasons","grammar":"Tense, ability, conditionals","kanji":"105 kanji grouped by topic"}
                home_rows += (
                    f'<div class="cell" data-id="{rc["id"]}">'
                    f'<div class="icon-badge" style="background:{rc["color"]}">'
                    f'<i class="ti {rc["icon"]}" aria-hidden="true"></i></div>'
                    f'<div class="cell-body">'
                    f'<div class="cell-title">{rc["label"]}</div>'
                    f'<div class="cell-sub">{subs[rc["id"]]}</div>'
                    f'</div>'
                    f'<i class="ti ti-chevron-right cell-chev" aria-hidden="true"></i>'
                    f'</div>\n'
                )
        home_rows += '</div>\n'

    # Build all category panels
    panels_html = ""
    for cat in ALL_CATS:
        body = render_cat_body(cat)
        panels_html += (
            f'<div class="panel" id="p-{cat["id"]}">'
            f'<div class="phdr">'
            f'<button class="back" data-action="home"><i class="ti ti-chevron-left" aria-hidden="true"></i> Topics</button>'
            f'<span class="ptitle">{cat["label"]}</span>'
            f'<span class="pspc"></span></div>'
            f'<div class="pbody">{body}</div></div>\n'
        )
    panels_html += numbers_panel_html()
    panels_html += grammar_panel_html()
    panels_html += kanji_panel_html()

    manifest_tags = """  <link rel="manifest" href="./manifest.json">
  <meta name="theme-color" content="#F2F2F7" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
  <meta name="mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="default">
  <meta name="apple-mobile-web-app-title" content="日本語">
  <link rel="apple-touch-icon" href="./icons/icon-192.png">""" if pwa else ""

    tabler_cdn = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@latest/dist/tabler-icons.min.css">'
    js = build_js(sd_json, cat_meta_js, pwa=pwa)

    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>日本語 Master</title>
{manifest_tags}
{tabler_cdn}
<style>{CSS}</style>
</head>
<body>

<div id="ib">
  <span class="ibt"><strong>日本語 Master</strong> — add to Home Screen for offline use</span>
  <button class="ibi" id="ibtn">Install</button>
  <button class="ibd" id="idis">&#10005;</button>
</div>
<div id="ios-tip">Tap <strong>Share &#8593;</strong> then <strong>Add to Home Screen</strong> to install.</div>

<div id="app">
 <div id="wrap">

  <!-- Large title nav -->
  <div id="nav-large">
   <div id="nav-large-row">
    <div>
     <div id="app-title">日本語</div>
     <div id="app-subtitle">Quick Reference Guide</div>
    </div>
    <button id="theme-btn" aria-label="Theme: System">
     <i class="ti ti-device-laptop" aria-hidden="true"></i>
    </button>
   </div>
  </div>

  <!-- Search pill (home state) -->
  <div id="search-wrap">
   <div id="search-pill" role="searchbox" tabindex="0" aria-label="Search phrases, grammar, kanji">
    <i class="ti ti-search" aria-hidden="true"></i>
    <span id="search-pill-text">Search phrases, grammar, kanji…</span>
   </div>
  </div>

  <!-- Active search bar -->
  <div id="search-active" role="search">
   <div id="search-field">
    <i class="ti ti-search" aria-hidden="true"></i>
    <input id="sinp" type="search" placeholder="Search…"
           autocomplete="off" autocorrect="off" spellcheck="false" aria-label="Search">
    <button id="sclr" aria-label="Clear">&#10005;</button>
   </div>
   <button id="cancel-btn">Cancel</button>
  </div>

  <!-- Viewport -->
  <div id="vp">

   <!-- Home screen -->
   <div id="home">
    {home_rows}
    <div class="recent-section">
     <div class="recent-hdr">Recently Viewed</div>
     <div class="chips" id="chips">
      <span style="font-size:13px;color:var(--label3)">No recent topics yet</span>
     </div>
    </div>
   </div>

   <!-- Category panels -->
   {panels_html}

   <!-- Search results panel -->
   <div id="sp">
    <div id="sr">
     <div id="sl"></div>
     <div id="sc"></div>
    </div>
   </div>

  </div><!-- end vp -->

 </div><!-- end wrap -->
</div><!-- end app -->

<div id="toast" role="status" aria-live="polite"></div>
<script>{js}</script>
</body>
</html>"""

# ── Main ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import os

    out_pwa = "/mnt/user-data/outputs/nihongo-pwa"
    os.makedirs(out_pwa, exist_ok=True)

    print("Building PWA version...")
    pwa = build_html(pwa=True)
    with open(f"{out_pwa}/index.html", "w", encoding="utf-8") as f:
        f.write(pwa)

    print("Building standalone version...")
    standalone = build_html(pwa=False)
    with open("/mnt/user-data/outputs/nihongo-master-offline.html", "w", encoding="utf-8") as f:
        f.write(standalone)

    # Count everything
    import json as _json
    sd_count = pwa.count('"pj"')
    panels = pwa.count('class="panel"')
    print(f"\nDone.")
    print(f"  PWA:        {len(pwa):,} bytes")
    print(f"  Standalone: {len(standalone):,} bytes")
    print(f"  SD entries: ~{sd_count}")
    print(f"  Panels:     {panels}")
