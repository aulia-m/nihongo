GETTING_AROUND = {
    "id": "transport", "label": "Getting Around",
    "icon": "ti-train", "color": "#30B0C7",
    "dark_color": "#5AC8F5", "subtitle": "Transport, travel, holidays, directions",
    "sections": [
        {"title": "Taxi", "pairs": [
            {"concept": "Take me here", "polite": {"jp": "こちらまでお願いできますか？", "rd": "Kochira made onegai dekimasu ka?", "en": "Could you take me here?"}, "casual": {"jp": "ここまでお願いします。", "rd": "Koko made onegaishimasu.", "en": "Here, please."}, "note": "Show the address on your phone. Most natural taxi opener.", "badges": ["key"]},
            {"concept": "Drop me off here", "polite": {"jp": "こちらで降ろしていただけますか？", "rd": "Kochira de oroshite itadakemasu ka?", "en": "Could you drop me off here?"}, "casual": {"jp": "ここで降ろしてください。", "rd": "Koko de oroshite kudasai.", "en": "Stop here please."}, "note": "Said when you spot your destination.", "badges": []},
            {"concept": "Turn left / right", "polite": {"jp": "左 / 右にお曲がりください。", "rd": "Hidari / Migi ni omagari kudasai.", "en": "Please turn left / right."}, "casual": {"jp": "左 / 右に曲がってください。", "rd": "Hidari / Migi ni magatte kudasai.", "en": "Turn left / right."}, "note": "Hidari 左 = Left. Migi 右 = Right. まっすぐ = straight ahead.", "badges": ["key"]},
            {"concept": "Go straight ahead", "polite": {"jp": "まっすぐ進んでいただけますか？", "rd": "Massugu susunde itadakemasu ka?", "en": "Could you go straight ahead?"}, "casual": {"jp": "まっすぐ行ってください。", "rd": "Massugu itte kudasai.", "en": "Straight ahead please."}, "note": "まっすぐ = straight ahead.", "badges": []},
            {"concept": "Can I pay by card", "polite": {"jp": "カードでのお支払いは可能ですか？", "rd": "Kādo de no oshiharai wa kanō desu ka?", "en": "Is card payment possible?"}, "casual": {"jp": "カードで払えますか？", "rd": "Kādo de haraemasu ka?", "en": "Can I pay by card?"}, "note": "Most taxis now accept cards. Always worth checking.", "badges": []},
        ]},
        {"title": "Train & Metro", "pairs": [
            {"concept": "One ticket to X", "polite": {"jp": "〜駅まで一枚お願いできますか？", "rd": "... eki made ichimai onegai dekimasu ka?", "en": "One ticket to [station], please."}, "casual": {"jp": "〜駅まで一枚ください。", "rd": "... eki made ichimai kudasai.", "en": "One to [station]."}, "note": "At ticket machines or counters. 一枚 = one (flat item).", "badges": ["key"]},
            {"concept": "Which platform", "polite": {"jp": "何番線でしょうか？", "rd": "Nanbansen deshō ka?", "en": "Which platform?"}, "casual": {"jp": "どのホームですか？", "rd": "Dono hōmu desu ka?", "en": "Which platform?"}, "note": "ホーム = platform. 番線 = numbered track.", "badges": []},
            {"concept": "Does this stop at X", "polite": {"jp": "この電車は〜に停車しますか？", "rd": "Kono densha wa ... ni teisha shimasu ka?", "en": "Does this train stop at [station]?"}, "casual": {"jp": "この電車、〜に止まりますか？", "rd": "Kono densha, ... ni tomarimasu ka?", "en": "Does this stop at [place]?"}, "note": "Some trains are express and skip stations — always confirm.", "badges": ["key"]},
            {"concept": "Last train", "polite": {"jp": "終電は何時でしょうか？", "rd": "Shūden wa nanji deshō ka?", "en": "What time is the last train?"}, "casual": {"jp": "終電何時？", "rd": "Shūden nanji?", "en": "When's the last train?"}, "note": "終電 = last train. Critical to know on nights out.", "badges": ["key"]},
            {"concept": "Is this seat taken", "polite": {"jp": "こちらの席はよろしいでしょうか？", "rd": "Kochira no seki wa yoroshii deshō ka?", "en": "Is this seat available?"}, "casual": {"jp": "この席、空いていますか？", "rd": "Kono seki, aite imasu ka?", "en": "Is this seat free?"}, "note": "空く = to become empty/free.", "badges": []},
            {"concept": "Where is the ticket gate", "polite": {"jp": "改札口はどちらでしょうか？", "rd": "Kaisatsuguchi wa dochira deshō ka?", "en": "Where are the ticket gates?"}, "casual": {"jp": "改札口はどこですか？", "rd": "Kaisatsuguchi wa doko desu ka?", "en": "Where's the gate?"}, "note": "改札口 = IC card gate/barrier.", "badges": []},
        ]},
        {"title": "Bus", "pairs": [
            {"concept": "Which bus goes to X", "polite": {"jp": "〜行きのバスはどちらでしょうか？", "rd": "... yuki no basu wa dochira deshō ka?", "en": "Which bus goes to [destination]?"}, "casual": {"jp": "〜行きのバスはどれですか？", "rd": "... yuki no basu wa dore desu ka?", "en": "Which bus goes to [place]?"}, "note": "Replace 〜 with your destination. e.g. 駅行き = bound for the station.", "badges": ["key"]},
            {"concept": "Does this bus stop at X", "polite": {"jp": "このバスは〜に停車しますか？", "rd": "Kono basu wa ... ni teisha shimasu ka?", "en": "Does this bus stop at [place]?"}, "casual": {"jp": "このバス、〜に止まりますか？", "rd": "Kono basu, ... ni tomarimasu ka?", "en": "Does this stop at [place]?"}, "note": "止まる = to stop. Confirm before sitting down.", "badges": []},
            {"concept": "Tell me when we arrive", "polite": {"jp": "〜に着きましたら教えていただけますか？", "rd": "... ni tsukimashitara oshiete itadakemasu ka?", "en": "Could you let me know when we reach [place]?"}, "casual": {"jp": "〜に着いたら教えてください。", "rd": "... ni tsuitara oshiete kudasai.", "en": "Tell me when we get to [place]."}, "note": "Ask the driver or a fellow passenger.", "badges": []},
            {"concept": "Last bus", "polite": {"jp": "終バスは何時でしょうか？", "rd": "Shū basu wa nanji deshō ka?", "en": "What time is the last bus?"}, "casual": {"jp": "終バスは何時ですか？", "rd": "Shū basu wa nanji desu ka?", "en": "When's the last bus?"}, "note": "終バス = last bus of the day. Critical for night outings.", "badges": ["key"]},
        ]},
        {"title": "Directions", "pairs": [
            {"concept": "Where is X", "polite": {"jp": "〜はどちらでしょうか？", "rd": "... wa dochira deshō ka?", "en": "Where might [place] be?"}, "casual": {"jp": "〜はどこですか？", "rd": "... wa doko desu ka?", "en": "Where is [place]?"}, "note": "Always open with すみません. どちら is more polite than どこ.", "badges": ["key"]},
            {"concept": "How far on foot", "polite": {"jp": "徒歩でどのくらいかかりますでしょうか？", "rd": "Toho de dono kurai kakarimasu deshō ka?", "en": "How long would it take on foot?"}, "casual": {"jp": "歩いてどのくらいですか？", "rd": "Aruite dono kurai desu ka?", "en": "How far is it walking?"}, "note": "どのくらい = how much/how long.", "badges": []},
            {"concept": "Next to / across from", "single": True, "polite": {"jp": "〜の隣 (となり) / 向かい (むかい)", "rd": "... no tonari / mukai", "en": "Next to / Across from [place]"}, "note": "隣 = next to. 向かい = directly opposite. 前 (mae) = in front of. 近く (chikaku) = near.", "badges": ["key"]},
            {"concept": "Could you draw a map", "polite": {"jp": "地図を描いていただけますか？", "rd": "Chizu o kaite itadakemasu ka?", "en": "Could you draw me a map?"}, "casual": {"jp": "地図を描いてもらえますか？", "rd": "Chizu o kaite moraemasu ka?", "en": "Could you sketch the way?"}, "note": "Most Japanese people are happy to draw directions. Very effective.", "badges": []},
        ]},
        {"title": "Airport", "pairs": [
            {"concept": "Where is check-in", "polite": {"jp": "チェックインカウンターはどちらでしょうか？", "rd": "Chekkuin kauntā wa dochira deshō ka?", "en": "Where is the check-in counter?"}, "casual": {"jp": "チェックインはどこですか？", "rd": "Chekkuin wa doko desu ka?", "en": "Where's check-in?"}, "note": "At the airport entrance or information desk.", "badges": []},
            {"concept": "Where is the gate", "polite": {"jp": "搭乗口はどちらでしょうか？", "rd": "Tōjōguchi wa dochira deshō ka?", "en": "Where is the boarding gate?"}, "casual": {"jp": "搭乗口はどこですか？", "rd": "Tōjōguchi wa doko desu ka?", "en": "Where's the gate?"}, "note": "搭乗口 = boarding gate. Check your boarding pass for the number.", "badges": []},
            {"concept": "The flight is delayed", "single": True, "polite": {"jp": "フライトが遅延しております。", "rd": "Furaito ga chien shite orimasu.", "en": "The flight is delayed."}, "note": "An announcement you hear from staff. 遅延 is the formal word. 遅れている is casual.", "badges": ["key"]},
            {"concept": "Show your passport", "single": True, "polite": {"jp": "パスポートをお見せください。", "rd": "Pasupōto o misete kudasai.", "en": "Please show your passport. (Staff says this)"}, "note": "Staff say this to you at immigration and security.", "badges": ["key"]},
            {"concept": "Anything to declare", "single": True, "polite": {"jp": "申告するものはございますか？", "rd": "Shinkoku suru mono wa gozaimasu ka?", "en": "Do you have anything to declare?"}, "note": "Customs staff say this to you. Answer: ありません (nothing to declare).", "badges": ["key"]},
        ]},
        {"title": "Travel & Holidays", "pairs": [
            {"concept": "I'm travelling for sightseeing", "polite": {"jp": "観光で参りました。", "rd": "Kankō de mairimashita.", "en": "I've come for sightseeing."}, "casual": {"jp": "観光で来ました。", "rd": "Kankō de kimashita.", "en": "I'm here for sightseeing."}, "note": "観光 = sightseeing/tourism. 旅行 (ryokō) = travel/trip.", "badges": []},
            {"concept": "Do you have a map", "polite": {"jp": "地図はございますか？", "rd": "Chizu wa gozaimasu ka?", "en": "Do you have a map?"}, "casual": {"jp": "地図はありますか？", "rd": "Chizu wa arimasu ka?", "en": "Is there a map?"}, "note": "Tourist information offices (観光案内所) are found near major attractions.", "badges": []},
            {"concept": "What time does it open / close", "polite": {"jp": "何時に開館 / 閉館しますか？", "rd": "Nanji ni kaikan / heikan shimasu ka?", "en": "What time does it open / close?"}, "casual": {"jp": "何時に開く / 閉まりますか？", "rd": "Nanji ni aku / shimarimasu ka?", "en": "When does it open / close?"}, "note": "開く = to open. 閉まる = to close. 休館日 (kyūkanjitsu) = closed day.", "badges": []},
            {"concept": "How much is admission", "polite": {"jp": "入場料はおいくらでしょうか？", "rd": "Nyūjōryō wa oikura deshō ka?", "en": "How much is the admission fee?"}, "casual": {"jp": "入場料はいくらですか？", "rd": "Nyūjōryō wa ikura desu ka?", "en": "How much to get in?"}, "note": "入場料 = admission fee. 無料 (muryō) = free. 割引 (waribiki) = discount.", "badges": []},
            {"concept": "Where is the coin locker", "polite": {"jp": "コインロッカーはどちらでしょうか？", "rd": "Koin rokkā wa dochira deshō ka?", "en": "Where are the coin lockers?"}, "casual": {"jp": "コインロッカーはどこですか？", "rd": "Koin rokkā wa doko desu ka?", "en": "Where are the coin lockers?"}, "note": "At most large stations and tourist sites. Great for day trips with luggage.", "badges": []},
            {"concept": "I'm lost", "polite": {"jp": "道に迷ってしまいました。", "rd": "Michi ni mayotte shimaimashita.", "en": "I'm afraid I've gotten lost."}, "casual": {"jp": "道に迷いました。", "rd": "Michi ni mayoimashita.", "en": "I'm lost."}, "note": "迷う = to get lost. 〜てしまう adds regret. 近くに交番はありますか = is there a police box nearby?", "badges": ["key"]},
        ]},
    ]
}

SHOPPING_SERVICES = {
    "id": "shopping", "label": "Shopping & Services",
    "icon": "ti-shopping-bag", "color": "#FF9F0A",
    "dark_color": "#FF9F0A", "subtitle": "Stores, pharmacy, bank, emergencies",
    "sections": [
        {"title": "General Shopping", "pairs": [
            {"concept": "How much is it", "polite": {"jp": "おいくらでしょうか？", "rd": "Oikura deshō ka?", "en": "How much might this be?"}, "casual": {"jp": "いくらですか？", "rd": "Ikura desu ka?", "en": "How much?"}, "note": "Universal price check. おいくら is the polite form of いくら.", "badges": ["key"]},
            {"concept": "Do you have X", "polite": {"jp": "〜はございますか？", "rd": "... wa gozaimasu ka?", "en": "Do you carry [item]?"}, "casual": {"jp": "〜はありますか？", "rd": "... wa arimasu ka?", "en": "Do you have [item]?"}, "note": "ございます is the polite form of あります. Most useful shopping question.", "badges": ["key"]},
            {"concept": "Just looking", "polite": {"jp": "拝見しているだけでございます。", "rd": "Haiken shite iru dake de gozaimasu.", "en": "I'm merely browsing."}, "casual": {"jp": "見ているだけです。", "rd": "Mite iru dake desu.", "en": "Just looking, thanks."}, "note": "Politely deflects overly attentive staff.", "badges": []},
            {"concept": "I'll take this", "polite": {"jp": "こちらをいただきます。", "rd": "Kochira o itadakimasu.", "en": "I'll take this one."}, "casual": {"jp": "これをください。", "rd": "Kore o kudasai.", "en": "I'll take this."}, "note": "いただきます here means 'I'll receive/take'.", "badges": []},
            {"concept": "Can I try this on", "polite": {"jp": "試着させていただけますか？", "rd": "Shichaku sasete itadakemasu ka?", "en": "May I try this on?"}, "casual": {"jp": "試着してもいいですか？", "rd": "Shichaku shite mo ii desu ka?", "en": "Can I try this on?"}, "note": "試着 = fitting/trying on clothing. 試着室 = fitting room.", "badges": []},
            {"concept": "Tax-free shopping", "polite": {"jp": "免税のお手続きはできますか？", "rd": "Menzei no otetsuzuki wa dekimasu ka?", "en": "Could I process tax exemption?"}, "casual": {"jp": "免税できますか？", "rd": "Menzei dekimasu ka?", "en": "Can I get tax-free?"}, "note": "Show your passport. Available for visitors spending ¥5,000+.", "badges": ["key"]},
            {"concept": "Can I return this", "polite": {"jp": "返品させていただけますか？", "rd": "Henpin sasete itadakemasu ka?", "en": "Could I return this?"}, "casual": {"jp": "返品できますか？", "rd": "Henpin dekimasu ka?", "en": "Can I return this?"}, "note": "返品 = return of goods. Policies vary by store.", "badges": []},
            {"concept": "Gift wrapping", "polite": {"jp": "ギフト包装をお願いできますか？", "rd": "Gifuto hōsō o onegai dekimasu ka?", "en": "Could you gift-wrap this?"}, "casual": {"jp": "ギフト包装をお願いします。", "rd": "Gifuto hōsō o onegaishimasu.", "en": "Gift-wrap please."}, "note": "Gift wrapping is often free and beautifully done in Japan.", "badges": ["cultural"]},
        ]},
        {"title": "Pharmacy", "pairs": [
            {"concept": "Where is the pharmacy", "polite": {"jp": "薬局はどちらでしょうか？", "rd": "Yakkyoku wa dochira deshō ka?", "en": "Where might the pharmacy be?"}, "casual": {"jp": "薬局はどこですか？", "rd": "Yakkyoku wa doko desu ka?", "en": "Where's the pharmacy?"}, "note": "薬局 = pharmacy. ドラッグストア = drug store (also sells cosmetics, food, etc.).", "badges": []},
            {"concept": "Cold medicine / Pain killers", "polite": {"jp": "風邪薬 / 痛み止めはございますか？", "rd": "Kaze gusuri / Itamidome wa gozaimasu ka?", "en": "Do you have cold medicine / pain relief?"}, "casual": {"jp": "風邪薬 / 痛み止めはありますか？", "rd": "Kaze gusuri / Itamidome wa arimasu ka?", "en": "Any cold medicine / pain killers?"}, "note": "風邪薬 = cold medicine. 痛み止め = pain reliever/analgesic.", "badges": ["key"]},
            {"concept": "Do I need a prescription", "polite": {"jp": "処方箋は必要でしょうか？", "rd": "Shohōsen wa hitsuyō deshō ka?", "en": "Would a prescription be needed?"}, "casual": {"jp": "処方箋が必要ですか？", "rd": "Shohōsen ga hitsuyō desu ka?", "en": "Do I need a prescription?"}, "note": "処方箋 = prescription. 市販薬 (shihanyaku) = over-the-counter medicine.", "badges": []},
            {"concept": "Should I see a doctor", "polite": {"jp": "病院に行った方がよろしいでしょうか？", "rd": "Byōin ni itta hō ga yoroshii deshō ka?", "en": "Would it be better to see a doctor?"}, "casual": {"jp": "病院に行った方がいいですか？", "rd": "Byōin ni itta hō ga ii desu ka?", "en": "Should I go to hospital?"}, "note": "病院 = hospital. 診療所 (shinryōjo) = clinic. 〜た方がいい = you should.", "badges": []},
        ]},
        {"title": "Bank & ATM", "pairs": [
            {"concept": "Where is the ATM", "polite": {"jp": "ATMはどちらでしょうか？", "rd": "ATM wa dochira deshō ka?", "en": "Where might the ATM be?"}, "casual": {"jp": "ATMはどこですか？", "rd": "ATM wa doko desu ka?", "en": "Where's the ATM?"}, "note": "7-Eleven and Japan Post ATMs accept foreign cards nationwide.", "badges": []},
            {"concept": "Currency exchange", "polite": {"jp": "両替をお願いしたいのですが。", "rd": "Ryōgae o onegai shitai no desu ga.", "en": "I'd like to exchange currency."}, "casual": {"jp": "両替できますか？", "rd": "Ryōgae dekimasu ka?", "en": "Can I exchange money?"}, "note": "両替 = currency exchange. 〜のですが = polite opener inviting help.", "badges": []},
        ]},
        {"title": "Emergencies", "pairs": [
            {"concept": "Help me", "single": True, "polite": {"jp": "助けてください！", "rd": "Tasukete kudasai!", "en": "Help me!"}, "note": "Most urgent help call. Japan police: 110. Ambulance/Fire: 119.", "badges": ["urgent", "key"]},
            {"concept": "Call an ambulance", "single": True, "polite": {"jp": "救急車を呼んでください！", "rd": "Kyūkyūsha o yonde kudasai!", "en": "Please call an ambulance!"}, "note": "救急車 = ambulance. Japan emergency: 119.", "badges": ["urgent", "key"]},
            {"concept": "Call the police", "single": True, "polite": {"jp": "警察を呼んでください！", "rd": "Keisatsu o yonde kudasai!", "en": "Please call the police!"}, "note": "警察 = police. Japan police: 110.", "badges": ["urgent", "key"]},
            {"concept": "Fire", "single": True, "polite": {"jp": "火事です！", "rd": "Kaji desu!", "en": "Fire!"}, "note": "火事 = fire incident. Japan fire/ambulance: 119.", "badges": ["urgent", "key"]},
            {"concept": "My X was stolen", "polite": {"jp": "〜を盗まれてしまいました。", "rd": "... o nusumarete shimaimashita.", "en": "My [item] has been stolen."}, "casual": {"jp": "〜を盗まれました。", "rd": "... o nusumaremashita.", "en": "My [item] was stolen."}, "note": "財布 (saifu) = wallet. パスポート = passport. 近くに交番は (koban) = police box.", "badges": ["urgent"]},
            {"concept": "I lost my X", "polite": {"jp": "〜をなくしてしまいました。", "rd": "... o nakushite shimaimashita.", "en": "I'm afraid I've lost my [item]."}, "casual": {"jp": "〜をなくしました。", "rd": "... o nakushimashita.", "en": "I lost my [item]."}, "note": "なくす = to lose. 落し物センター (otoshimono sentā) = lost and found.", "badges": ["key"]},
            {"concept": "Please take me to hospital", "polite": {"jp": "病院に連れて行っていただけますか？", "rd": "Byōin ni tsurete itte itadakemasu ka?", "en": "Could you take me to the hospital?"}, "casual": {"jp": "病院に連れて行ってください。", "rd": "Byōin ni tsurete itte kudasai.", "en": "Please take me to hospital."}, "note": "連れて行く = to take someone somewhere.", "badges": ["urgent"]},
        ]},
    ]
}

OUT_ABOUT_CATS = [GETTING_AROUND, SHOPPING_SERVICES]

if __name__ == '__main__':
    for c in OUT_ABOUT_CATS:
        total = sum(len(s['pairs']) for s in c['sections'])
        print(f"{c['label']}: {total} pairs")
