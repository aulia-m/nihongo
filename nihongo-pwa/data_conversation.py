SOCIAL = {
    "id": "social", "label": "Social & Greetings",
    "icon": "ti-message-circle", "color": "#007AFF",
    "dark_color": "#0A84FF", "subtitle": "Meeting people, self-intro, hobbies",
    "sections": [
        {"title": "Essential Greetings", "pairs": [
            {"concept": "Good morning", "polite": {"jp": "おはようございます。", "rd": "Ohayō gozaimasu.", "en": "Good morning."}, "casual": {"jp": "おはよう。", "rd": "Ohayō.", "en": "Morning!"}, "note": "Use polite with neighbours, colleagues, strangers. Casual with family and close friends.", "badges": ["key"]},
            {"concept": "Good evening", "polite": {"jp": "こんばんは。", "rd": "Konban wa.", "en": "Good evening."}, "casual": {"jp": "こんばんは。", "rd": "Konban wa.", "en": "Evening!"}, "note": "Same form in both registers — context and tone do the work here.", "badges": []},
            {"concept": "Good night", "polite": {"jp": "おやすみなさい。", "rd": "Oyasumi nasai.", "en": "Good night."}, "casual": {"jp": "おやすみ。", "rd": "Oyasumi.", "en": "Night!"}, "note": "Drop なさい with family. Said when someone is going to sleep.", "badges": ["key"]},
            {"concept": "Thank you", "polite": {"jp": "ありがとうございます。", "rd": "Arigatō gozaimasu.", "en": "Thank you very much."}, "casual": {"jp": "ありがとう。", "rd": "Arigatō.", "en": "Thanks!"}, "note": "どうもありがとう = extra warm casual. どうも alone = very casual nod of thanks.", "badges": ["key"]},
            {"concept": "Excuse me / Sorry", "polite": {"jp": "申し訳ございません。", "rd": "Mōshiwake gozaimasen.", "en": "I'm terribly sorry."}, "casual": {"jp": "すみません。", "rd": "Sumimasen.", "en": "Sorry / Excuse me."}, "note": "すみません is itself already polite — it gets attention, apologises, and thanks all at once. The most versatile word in Japanese.", "badges": ["key"]},
            {"concept": "You're welcome", "polite": {"jp": "どういたしまして。", "rd": "Dō itashimashite.", "en": "You're welcome."}, "casual": {"jp": "いえいえ。", "rd": "Ie ie.", "en": "Not at all!"}, "note": "いえいえ dismisses thanks warmly. 全然 (zenzen) = no worries, very casual.", "badges": []},
            {"concept": "Long time no see", "polite": {"jp": "お久しぶりです。", "rd": "Ohisashiburi desu.", "en": "It's been a long time."}, "casual": {"jp": "久しぶり！", "rd": "Hisashiburi!", "en": "Long time no see!"}, "note": "Used after weeks or more apart — not a daily greeting.", "badges": ["social"]},
            {"concept": "How are you", "polite": {"jp": "お元気でいらっしゃいますか？", "rd": "Ogenki de irasshaimasu ka?", "en": "How are you?"}, "casual": {"jp": "元気？", "rd": "Genki?", "en": "You good?"}, "note": "Unlike English, this is not used daily — only after time apart.", "badges": []},
            {"concept": "Take care", "polite": {"jp": "お気をつけていってらっしゃい。", "rd": "Okiwotsukete itte rasshai.", "en": "Please take care on your way."}, "casual": {"jp": "気をつけてね。", "rd": "Ki o tsukete ne.", "en": "Take care!"}, "note": "Said when someone is leaving for a journey or heading out in bad weather.", "badges": []},
            {"concept": "See you later", "polite": {"jp": "それではまた。", "rd": "Sore dewa mata.", "en": "Well then, until next time."}, "casual": {"jp": "またね。/ じゃあね。", "rd": "Mata ne. / Jā ne.", "en": "See ya! / Later!"}, "note": "またね = see you again. じゃあね = informal bye.", "badges": ["key"]},
        ]},
        {"title": "Self-Introduction", "pairs": [
            {"concept": "First meeting", "single": True, "polite": {"jp": "はじめまして、どうぞよろしくお願いします。", "rd": "Hajimemashite, dōzo yoroshiku onegaishimasu.", "en": "How do you do — pleased to meet you."}, "note": "はじめまして = first meeting greeting. Always followed by よろしくお願いします. A set expression.", "badges": ["key"]},
            {"concept": "My name is", "polite": {"jp": "〜と申します。", "rd": "... to mōshimasu.", "en": "My name is [name]."}, "casual": {"jp": "〜といいます。/ 〜です。", "rd": "... to iimasu. / ... desu.", "en": "I'm [name]."}, "note": "申す = humble form of 言う. Use polite with seniors or strangers. です is fine with peers.", "badges": ["key"]},
            {"concept": "I'm from", "polite": {"jp": "〜出身でございます。", "rd": "... shusshin de gozaimasu.", "en": "I am from [place]."}, "casual": {"jp": "〜出身です。/ 〜から来ました。", "rd": "... shusshin desu. / ... kara kimashita.", "en": "I'm from [place]."}, "note": "出身 = hometown / origin. から来ました = I came from [place].", "badges": []},
            {"concept": "My occupation", "polite": {"jp": "〜をしております。", "rd": "... o shite orimasu.", "en": "I work as [occupation]."}, "casual": {"jp": "〜をしています。/ 〜です。", "rd": "... o shite imasu. / ... desu.", "en": "I'm a [occupation]."}, "note": "Insert job title before を. e.g. 会社員をしています = I'm a company employee.", "badges": []},
            {"concept": "I'm X years old", "polite": {"jp": "〜歳でございます。", "rd": "... -sai de gozaimasu.", "en": "I am [X] years old."}, "casual": {"jp": "〜歳です。", "rd": "... -sai desu.", "en": "I'm [X]."}, "note": "歳 (sai) = years old. 何歳ですか (nansai desu ka) = How old are you? (casual). お年はおいくつですか (polite).", "badges": []},
            {"concept": "I live in", "polite": {"jp": "〜に住んでおります。", "rd": "... ni sunde orimasu.", "en": "I live in [place]."}, "casual": {"jp": "〜に住んでいます。", "rd": "... ni sunde imasu.", "en": "I live in [place]."}, "note": "住む = to live/reside. 〜に住んでいる = current state of residing.", "badges": []},
            {"concept": "Nice to meet you (close of intro)", "single": True, "polite": {"jp": "よろしくお願いします。", "rd": "Yoroshiku onegaishimasu.", "en": "Please treat me well / I'm counting on you."}, "note": "Closes every self-introduction. No English equivalent. Always said — never skip this.", "badges": ["key"]},
        ]},
        {"title": "Occupations", "pairs": [
            {"concept": "What do you do", "polite": {"jp": "お仕事は何をされていますか？", "rd": "Oshigoto wa nani o sarete imasu ka?", "en": "What kind of work do you do?"}, "casual": {"jp": "仕事は何してるの？", "rd": "Shigoto wa nani shiteru no?", "en": "What do you do for work?"}, "note": "One of the most common questions in Japanese conversation after introductions.", "badges": []},
            {"concept": "Company employee", "single": True, "polite": {"jp": "会社員 (かいしゃいん)", "rd": "Kaishain", "en": "Company employee / Office worker"}, "note": "The most common occupation in Japan. サラリーマン (sararīman) is also used.", "badges": []},
            {"concept": "Student", "single": True, "polite": {"jp": "学生 (がくせい)", "rd": "Gakusei", "en": "Student"}, "note": "大学生 (daigakusei) = university student. 高校生 (kōkōsei) = high school student.", "badges": []},
            {"concept": "Teacher", "single": True, "polite": {"jp": "教師 / 先生 (きょうし / せんせい)", "rd": "Kyōshi / Sensei", "en": "Teacher"}, "note": "先生 is also used as a title when addressing a teacher directly.", "badges": []},
            {"concept": "Doctor", "single": True, "polite": {"jp": "医者 / 医師 (いしゃ / いし)", "rd": "Isha / Ishi", "en": "Doctor"}, "note": "医者 is everyday speech. 医師 is the formal professional title.", "badges": []},
            {"concept": "Nurse", "single": True, "polite": {"jp": "看護師 (かんごし)", "rd": "Kangoshi", "en": "Nurse"}, "note": "Gender-neutral term. 看護婦 (kango-fu) is the older female-specific word, now replaced.", "badges": []},
            {"concept": "Engineer", "single": True, "polite": {"jp": "エンジニア", "rd": "Enjinia", "en": "Engineer"}, "note": "エンジニア covers software, hardware, and mechanical engineers.", "badges": []},
            {"concept": "Designer", "single": True, "polite": {"jp": "デザイナー", "rd": "Dezainā", "en": "Designer"}, "note": "グラフィックデザイナー (graphic designer). UIデザイナー (UI designer).", "badges": []},
            {"concept": "Part-time worker", "single": True, "polite": {"jp": "アルバイト / パート", "rd": "Arubaito / Pāto", "en": "Part-time worker"}, "note": "アルバイト (from German Arbeit) = casual part-time, often students. パート = part-time adult worker.", "badges": []},
            {"concept": "Freelancer", "single": True, "polite": {"jp": "フリーランス", "rd": "Furīransu", "en": "Freelancer / Self-employed"}, "note": "個人事業主 (kojin jigyōnushi) = the formal term for self-employed sole trader.", "badges": []},
        ]},
        {"title": "Hobbies & Free Time", "pairs": [
            {"concept": "What are your hobbies", "polite": {"jp": "ご趣味は何ですか？", "rd": "Go-shumi wa nan desu ka?", "en": "What are your hobbies?"}, "casual": {"jp": "趣味は何？", "rd": "Shumi wa nani?", "en": "What are your hobbies?"}, "note": "趣味 = hobby/interest. One of the most common getting-to-know-you questions.", "badges": []},
            {"concept": "I like", "polite": {"jp": "〜が好きでございます。", "rd": "... ga suki de gozaimasu.", "en": "I like [thing]."}, "casual": {"jp": "〜が好きです。/ 〜好き。", "rd": "... ga suki desu. / ... suki.", "en": "I like [thing]."}, "note": "好き (suki) = to like. 大好き (daisuki) = to really love/like. 好きじゃない = don't like.", "badges": ["key"]},
            {"concept": "I'm not good at", "polite": {"jp": "〜は得意ではございません。", "rd": "... wa tokui de wa gozaimasen.", "en": "I'm not good at [thing]."}, "casual": {"jp": "〜が苦手です。", "rd": "... ga nigate desu.", "en": "I'm not great at [thing]."}, "note": "苦手 (nigate) = not good at / weak point. 得意 (tokui) = strong point / good at.", "badges": []},
            {"concept": "On weekends", "polite": {"jp": "週末は〜をしております。", "rd": "Shūmatsu wa ... o shite orimasu.", "en": "On weekends I [do activity]."}, "casual": {"jp": "週末は〜してる。", "rd": "Shūmatsu wa ... shiteru.", "en": "Weekends I [do activity]."}, "note": "週末 = weekend. 休日 (kyūjitsu) = day off / holiday.", "badges": []},
            {"concept": "Reading", "single": True, "polite": {"jp": "読書 (どくしょ)", "rd": "Dokusho", "en": "Reading (books)"}, "note": "本を読む (hon o yomu) = to read a book. 読書家 (dokushoka) = bookworm.", "badges": []},
            {"concept": "Music", "single": True, "polite": {"jp": "音楽 (おんがく)", "rd": "Ongaku", "en": "Music"}, "note": "音楽を聴く (ongaku o kiku) = to listen to music. 楽器を弾く (gakki o hiku) = to play an instrument.", "badges": []},
            {"concept": "Sport / Exercise", "single": True, "polite": {"jp": "スポーツ / 運動 (うんどう)", "rd": "Supōtsu / Undō", "en": "Sport / Exercise"}, "note": "スポーツをする = to play sport. 運動する (undō suru) = to exercise.", "badges": []},
            {"concept": "Cooking", "single": True, "polite": {"jp": "料理 (りょうり)", "rd": "Ryōri", "en": "Cooking"}, "note": "料理をする / 料理が好き = I like cooking. 料理が得意です = I'm good at cooking.", "badges": []},
            {"concept": "Travel", "single": True, "polite": {"jp": "旅行 (りょこう)", "rd": "Ryokō", "en": "Travel"}, "note": "旅行が好き = I like travel. 旅行に行く = to go travelling.", "badges": []},
            {"concept": "Gaming", "single": True, "polite": {"jp": "ゲーム", "rd": "Gēmu", "en": "Gaming / Video games"}, "note": "ゲームをする = to play games. テレビゲーム = video game. ボードゲーム = board game.", "badges": []},
            {"concept": "Photography", "single": True, "polite": {"jp": "写真 (しゃしん)", "rd": "Shashin", "en": "Photography"}, "note": "写真を撮る (shashin o toru) = to take photos. カメラ = camera.", "badges": []},
            {"concept": "Movies", "single": True, "polite": {"jp": "映画 (えいが)", "rd": "Eiga", "en": "Movies / Films"}, "note": "映画を見る = to watch a movie. 映画館 (eigakan) = cinema.", "badges": []},
        ]},
        {"title": "Social Phrases", "pairs": [
            {"concept": "Please treat me well", "single": True, "polite": {"jp": "よろしくお願いします。", "rd": "Yoroshiku onegaishimasu.", "en": "Please treat me well / I'm counting on you."}, "note": "No English equivalent. Said when meeting, asking favours, starting projects, sending emails. Ubiquitous.", "badges": ["key"]},
            {"concept": "Sorry to intrude", "single": True, "polite": {"jp": "お邪魔します。", "rd": "Ojama shimasu.", "en": "Sorry to intrude / May I come in?"}, "note": "Said every time you enter someone's home. A set expression — always polite.", "badges": ["cultural", "key"]},
            {"concept": "Keep in touch", "polite": {"jp": "またご連絡ください。", "rd": "Mata go-renraku kudasai.", "en": "Please do keep in touch."}, "casual": {"jp": "また連絡して。", "rd": "Mata renraku shite.", "en": "Keep in touch!"}, "note": "連絡 = contact/message. 連絡するね = I'll message you.", "badges": []},
            {"concept": "Congratulations", "single": True, "polite": {"jp": "おめでとうございます。", "rd": "Omedetō gozaimasu.", "en": "Congratulations."}, "note": "Drop gozaimasu for casual おめでとう. Used for birthdays, New Year, graduations, promotions.", "badges": ["key"]},
            {"concept": "Get well soon", "single": True, "polite": {"jp": "お大事に。", "rd": "Odaiji ni.", "en": "Get well soon / Take care of yourself."}, "note": "Said to someone who is ill. Also said by doctors and pharmacists when you leave.", "badges": ["key"]},
            {"concept": "That's too bad / I'm sorry to hear that", "polite": {"jp": "それはお気の毒に。", "rd": "Sore wa okino-doku ni.", "en": "I'm sorry to hear that."}, "casual": {"jp": "それは大変だったね。", "rd": "Sore wa taihen datta ne.", "en": "That sounds rough."}, "note": "大変だったね = that must have been tough. Used when someone shares bad news.", "badges": ["social"]},
        ]},
    ]
}

FAMILY = {
    "id": "family", "label": "Family",
    "icon": "ti-users", "color": "#FF2D55",
    "dark_color": "#FF375F", "subtitle": "Vocab, in/out-group, talking about family",
    "sections": [
        {"title": "The In-Group / Out-Group Rule", "pairs": [
            {"concept": "Uchi vs Soto rule", "single": True, "polite": {"jp": "内 (うち) と 外 (そと)", "rd": "Uchi to Soto", "en": "In-group (your family) vs Out-group (others' family)"}, "note": "Use HUMBLE words for YOUR OWN family when speaking to outsiders: 母 (haha), 父 (chichi). Use HONORIFIC words for OTHER PEOPLE's families: お母さん (okāsan), お父さん (otōsan). One of the most common learner mistakes.", "badges": ["key", "cultural"]},
        ]},
        {"title": "Parents", "pairs": [
            {"concept": "Father", "polite": {"jp": "お父さん (おとうさん)", "rd": "Otōsan", "en": "Father (other's) / Dad (addressing yours)"}, "casual": {"jp": "父 (ちち)", "rd": "Chichi", "en": "My father (talking to outsiders)"}, "note": "Use 父 when telling someone else about your father. Use お父さん for other people's fathers or to address your own dad directly.", "badges": ["key"]},
            {"concept": "Mother", "polite": {"jp": "お母さん (おかあさん)", "rd": "Okāsan", "en": "Mother (other's) / Mum (addressing yours)"}, "casual": {"jp": "母 (はは)", "rd": "Haha", "en": "My mother (talking to outsiders)"}, "note": "Same pattern as father. Use 母 when talking about your own mother to someone else.", "badges": ["key"]},
            {"concept": "Parents", "polite": {"jp": "ご両親 (ごりょうしん)", "rd": "Go-ryōshin", "en": "Your / someone else's parents"}, "casual": {"jp": "両親 (りょうしん)", "rd": "Ryōshin", "en": "My parents"}, "note": "ご prefix adds respect. Always use ご両親 when asking about someone else's parents.", "badges": []},
        ]},
        {"title": "Siblings", "pairs": [
            {"concept": "Older brother", "polite": {"jp": "お兄さん (おにいさん)", "rd": "Onīsan", "en": "Older brother (other's) / Big bro (addressing yours)"}, "casual": {"jp": "兄 (あに)", "rd": "Ani", "en": "My older brother"}, "note": "Use 兄 when talking about your own older brother to someone else.", "badges": []},
            {"concept": "Younger brother", "polite": {"jp": "弟さん (おとうとさん)", "rd": "Otōto-san", "en": "Younger brother (someone else's)"}, "casual": {"jp": "弟 (おとうと)", "rd": "Otōto", "en": "My younger brother"}, "note": "Add さん for other people's younger brothers. 弟 alone = your own.", "badges": []},
            {"concept": "Older sister", "polite": {"jp": "お姉さん (おねえさん)", "rd": "Onēsan", "en": "Older sister (other's) / Sis (addressing yours)"}, "casual": {"jp": "姉 (あね)", "rd": "Ane", "en": "My older sister"}, "note": "Use 姉 when talking about your own older sister to someone else.", "badges": []},
            {"concept": "Younger sister", "polite": {"jp": "妹さん (いもうとさん)", "rd": "Imōto-san", "en": "Younger sister (someone else's)"}, "casual": {"jp": "妹 (いもうと)", "rd": "Imōto", "en": "My younger sister"}, "note": "Add さん for other people's younger sisters.", "badges": []},
        ]},
        {"title": "Spouse & Partner", "pairs": [
            {"concept": "Husband", "polite": {"jp": "ご主人 (ごしゅじん)", "rd": "Go-shujin", "en": "Your / someone's husband"}, "casual": {"jp": "夫 (おっと)", "rd": "Otto", "en": "My husband"}, "note": "Use 夫 when talking about your own husband. ご主人 for others. 旦那 (danna) is a casual alternative.", "badges": []},
            {"concept": "Wife", "polite": {"jp": "奥さん (おくさん)", "rd": "Okusan", "en": "Your / someone's wife"}, "casual": {"jp": "妻 (つま)", "rd": "Tsuma", "en": "My wife"}, "note": "Use 妻 when talking about your own wife. 奥さん for others.", "badges": []},
            {"concept": "Boyfriend / Girlfriend", "polite": {"jp": "彼氏さん / 彼女さん", "rd": "Kareshi-san / Kanojo-san", "en": "Your boyfriend / girlfriend"}, "casual": {"jp": "彼氏 / 彼女", "rd": "Kareshi / Kanojo", "en": "My boyfriend / girlfriend"}, "note": "彼女 also means 'she/her'. パートナー (pātonā) is modern and gender-neutral.", "badges": []},
        ]},
        {"title": "Children & Grandparents", "pairs": [
            {"concept": "Son", "polite": {"jp": "息子さん (むすこさん)", "rd": "Musuko-san", "en": "Son (someone else's)"}, "casual": {"jp": "息子 (むすこ)", "rd": "Musuko", "en": "My son"}, "note": "Add さん for other people's sons.", "badges": []},
            {"concept": "Daughter", "polite": {"jp": "娘さん (むすめさん)", "rd": "Musume-san", "en": "Daughter (someone else's)"}, "casual": {"jp": "娘 (むすめ)", "rd": "Musume", "en": "My daughter"}, "note": "Add さん for other people's daughters.", "badges": []},
            {"concept": "Grandfather", "polite": {"jp": "おじいさん", "rd": "Ojīsan", "en": "Grandfather (other's) / Grandpa (addressing yours)"}, "casual": {"jp": "祖父 (そふ)", "rd": "Sofu", "en": "My grandfather"}, "note": "LONG vowel: おじいさん (grandfather) ≠ おじさん (uncle). The vowel length changes the meaning entirely.", "badges": ["key"]},
            {"concept": "Grandmother", "polite": {"jp": "おばあさん", "rd": "Obāsan", "en": "Grandmother (other's) / Grandma (addressing yours)"}, "casual": {"jp": "祖母 (そぼ)", "rd": "Sobo", "en": "My grandmother"}, "note": "LONG vowel: おばあさん (grandmother) ≠ おばさん (aunt/middle-aged woman).", "badges": ["key"]},
        ]},
        {"title": "Talking About Family", "pairs": [
            {"concept": "How many in your family", "polite": {"jp": "ご家族は何人いらっしゃいますか？", "rd": "Go-kazoku wa nannin irasshaimasu ka?", "en": "How many are in your family?"}, "casual": {"jp": "家族は何人ですか？", "rd": "Kazoku wa nannin desu ka?", "en": "How many in your family?"}, "note": "家族 = family. 何人 = how many people.", "badges": []},
            {"concept": "Do you have siblings", "polite": {"jp": "ご兄弟はいらっしゃいますか？", "rd": "Go-kyōdai wa irasshaimasu ka?", "en": "Do you have any siblings?"}, "casual": {"jp": "兄弟はいますか？", "rd": "Kyōdai wa imasu ka?", "en": "Any siblings?"}, "note": "One of the most common getting-to-know-you questions in Japan.", "badges": []},
            {"concept": "Are you married", "polite": {"jp": "ご結婚はされていますか？", "rd": "Go-kekkon wa sarete imasu ka?", "en": "Are you married?"}, "casual": {"jp": "結婚していますか？", "rd": "Kekkon shite imasu ka?", "en": "Are you married?"}, "note": "結婚する = to get married. ～ています = current ongoing state.", "badges": []},
            {"concept": "This is my mother", "polite": {"jp": "こちらは私の母でございます。", "rd": "Kochira wa watashi no haha de gozaimasu.", "en": "Allow me to introduce my mother."}, "casual": {"jp": "こちらは私の母です。", "rd": "Kochira wa watashi no haha desu.", "en": "This is my mother."}, "note": "こちらは = this is (for introductions). Always use humble 母, not お母さん, when introducing your own mother.", "badges": ["key"]},
        ]},
    ]
}

WORK_SCHOOL = {
    "id": "work", "label": "Work & School",
    "icon": "ti-briefcase", "color": "#5856D6",
    "dark_color": "#5E5CE6", "subtitle": "Office, meetings, classroom, learner phrases",
    "sections": [
        {"title": "Office Greetings", "pairs": [
            {"concept": "Good morning at work", "single": True, "polite": {"jp": "おはようございます。", "rd": "Ohayō gozaimasu.", "en": "Good morning. (used until noon at work)"}, "note": "Used until midday in offices even between strangers. Never say こんにちは to a colleague — always use お疲れ様です after noon.", "badges": ["key"]},
            {"concept": "Thanks for your effort", "single": True, "polite": {"jp": "お疲れ様です。", "rd": "Otsukaresama desu.", "en": "Good work / Thanks for your effort."}, "note": "The default office greeting any time of day — replaces こんにちは entirely in a work context. No casual alternative.", "badges": ["key"]},
            {"concept": "Leaving before others", "single": True, "polite": {"jp": "お先に失礼します。", "rd": "Osaki ni shitsurei shimasu.", "en": "I'll be leaving ahead of you."}, "note": "Essential office manners. Said to everyone as you leave for the day. No casual equivalent at work.", "badges": ["key", "cultural"]},
            {"concept": "Excuse me / goodbye", "polite": {"jp": "失礼いたします。", "rd": "Shitsurei itashimasu.", "en": "Please excuse me."}, "casual": {"jp": "失礼します。", "rd": "Shitsurei shimasu.", "en": "Excuse me."}, "note": "Entering a room, ending a call, leaving a meeting. いたします is the humble version.", "badges": []},
            {"concept": "Please take care of this", "polite": {"jp": "どうぞよろしくお願いいたします。", "rd": "Dōzo yoroshiku onegai itashimasu.", "en": "I humbly ask for your cooperation."}, "casual": {"jp": "よろしくお願いします。", "rd": "Yoroshiku onegaishimasu.", "en": "I'm counting on you."}, "note": "Starting projects, sending emails, making requests. Ubiquitous in Japanese workplaces.", "badges": ["key"]},
            {"concept": "Hard work (to subordinate)", "single": True, "polite": {"jp": "ご苦労様です。", "rd": "Gokurōsama desu.", "en": "Thanks for your hard work. (superior → subordinate only)"}, "note": "IMPORTANT: Only use this to people below you. Saying it to your boss is a serious etiquette mistake. お疲れ様です is safe for everyone.", "badges": ["key", "cultural"]},
        ]},
        {"title": "Meetings", "pairs": [
            {"concept": "Let's start the meeting", "polite": {"jp": "それでは会議を始めさせていただきます。", "rd": "Sore dewa kaigi o hajimesasete itadakimasu.", "en": "With your permission, let's begin."}, "casual": {"jp": "では、始めましょう。", "rd": "De wa, hajimemashō.", "en": "Let's get started."}, "note": "始める = to begin. 〜ましょう = let's.", "badges": []},
            {"concept": "You're right", "polite": {"jp": "おっしゃる通りでございます。", "rd": "Ossharu tōri de gozaimasu.", "en": "You are absolutely right."}, "casual": {"jp": "おっしゃる通りです。", "rd": "Ossharu tōri desu.", "en": "Exactly right."}, "note": "おっしゃる = honorific for 言う. Never use 言う about a superior.", "badges": []},
            {"concept": "Let me confirm", "polite": {"jp": "確認させていただけますか？", "rd": "Kakunin sasete itadakemasu ka?", "en": "Would you allow me to confirm?"}, "casual": {"jp": "確認させてください。", "rd": "Kakunin sasete kudasai.", "en": "Let me check on that."}, "note": "Buys time or signals you'll verify before answering.", "badges": []},
            {"concept": "Understood", "polite": {"jp": "承知いたしました。", "rd": "Shōchi itashimashita.", "en": "I fully understand."}, "casual": {"jp": "承知しました。", "rd": "Shōchi shimashita.", "en": "Understood."}, "note": "More formal than わかりました in business. Use with clients and seniors.", "badges": ["key"]},
            {"concept": "Email opener", "single": True, "polite": {"jp": "お世話になっております。", "rd": "Osewa ni natte orimasu.", "en": "Thank you for your continued support. (opens every business email)"}, "note": "Opens nearly every business email and phone call in Japan. Mandatory. No casual equivalent in professional writing.", "badges": ["key", "cultural"]},
        ]},
        {"title": "Requests & Deadlines", "pairs": [
            {"concept": "When do you need it", "polite": {"jp": "いつまでにご入用でしょうか？", "rd": "Itsu made ni go-nyūyō deshō ka?", "en": "By when would you need it?"}, "casual": {"jp": "いつまでに必要ですか？", "rd": "Itsu made ni hitsuyō desu ka?", "en": "When do you need it by?"}, "note": "いつまで = by when. 必要 = necessary/needed.", "badges": []},
            {"concept": "I'll send it by X", "polite": {"jp": "〜までにお送りいたします。", "rd": "... made ni ooksuri itashimasu.", "en": "I shall send it by [date]."}, "casual": {"jp": "〜までにお送りします。", "rd": "... made ni ooksuri shimasu.", "en": "I'll get it to you by [date]."}, "note": "Committing to a deadline. Replace 〜 with the time or date.", "badges": []},
            {"concept": "This is urgent", "polite": {"jp": "お急ぎでお願いできますでしょうか？", "rd": "Oisogi de onegai dekimasu deshō ka?", "en": "Could I ask you to prioritise this?"}, "casual": {"jp": "急ぎでお願いします。", "rd": "Isogi de onegaishimasu.", "en": "This is urgent."}, "note": "急ぎ = urgency/rush. The polite version softens the pressure significantly.", "badges": []},
        ]},
        {"title": "In the Classroom", "pairs": [
            {"concept": "I have a question", "polite": {"jp": "先生、質問がございます。", "rd": "Sensei, shitsumon ga gozaimasu.", "en": "Teacher, I have a question."}, "casual": {"jp": "先生、質問があります。", "rd": "Sensei, shitsumon ga arimasu.", "en": "Sensei, question!"}, "note": "Always address teachers as 先生, never by name + さん.", "badges": []},
            {"concept": "Please say it again", "polite": {"jp": "もう一度おっしゃっていただけますか？", "rd": "Mō ichido osshatte itadakemasu ka?", "en": "Could you please say that again?"}, "casual": {"jp": "もう一度言ってください。", "rd": "Mō ichido itte kudasai.", "en": "Please say that again."}, "note": "もう一度 = one more time. Essential learner phrase.", "badges": ["key"]},
            {"concept": "I don't understand", "polite": {"jp": "申し訳ありませんが、理解できません。", "rd": "Mōshiwake arimasen ga, rikai dekimasen.", "en": "I'm sorry, I'm unable to understand."}, "casual": {"jp": "わかりません。", "rd": "Wakarimasen.", "en": "I don't understand."}, "note": "わかる = to understand. The casual version is used even with teachers — it's direct and natural.", "badges": ["key"]},
            {"concept": "Please speak slowly", "polite": {"jp": "もう少しゆっくりお話しいただけますか？", "rd": "Mō sukoshi yukkuri ohanashi itadakemasu ka?", "en": "Could you speak a little more slowly?"}, "casual": {"jp": "ゆっくり話してください。", "rd": "Yukkuri hanashite kudasai.", "en": "Please speak slowly."}, "note": "ゆっくり = slowly. Essential for learners.", "badges": ["key"]},
        ]},
        {"title": "For Japanese Learners", "pairs": [
            {"concept": "I'm studying Japanese", "polite": {"jp": "日本語を勉強しております。", "rd": "Nihongo o benkyō shite orimasu.", "en": "I am studying Japanese."}, "casual": {"jp": "日本語を勉強しています。", "rd": "Nihongo o benkyō shite imasu.", "en": "I'm studying Japanese."}, "note": "Good opener when explaining your level. Gets instant warmth from Japanese people.", "badges": []},
            {"concept": "How do you say X in Japanese", "polite": {"jp": "〜は日本語で何とおっしゃいますか？", "rd": "... wa Nihongo de nanto osshaimasu ka?", "en": "How does one say [X] in Japanese?"}, "casual": {"jp": "日本語で何と言いますか？", "rd": "Nihongo de nanto iimasu ka?", "en": "How do you say it in Japanese?"}, "note": "Core learner question. Very useful in daily conversation.", "badges": ["key"]},
            {"concept": "Please write it down", "polite": {"jp": "書いていただけますか？", "rd": "Kaite itadakemasu ka?", "en": "Could you write that down?"}, "casual": {"jp": "書いてもらえますか？", "rd": "Kaite moraemasu ka?", "en": "Could you write it?"}, "note": "When you can't catch the spoken word. Most Japanese people are happy to write things out.", "badges": ["key"]},
            {"concept": "I can't read kanji", "polite": {"jp": "漢字が読めませんで。", "rd": "Kanji ga yomemasen de.", "en": "I'm unable to read kanji."}, "casual": {"jp": "漢字が読めません。", "rd": "Kanji ga yomemasen.", "en": "I can't read kanji."}, "note": "Most Japanese people will switch to hiragana or write it out for you.", "badges": ["key"]},
            {"concept": "Can you speak English", "polite": {"jp": "英語はお話しになれますか？", "rd": "Eigo wa ohanashi ni naremasu ka?", "en": "Are you able to speak English?"}, "casual": {"jp": "英語で話せますか？", "rd": "Eigo de hanasemasu ka?", "en": "Can you speak English?"}, "note": "Last resort when communication breaks down completely.", "badges": []},
        ]},
    ]
}

CONVERSATION_CATS = [SOCIAL, FAMILY, WORK_SCHOOL]

if __name__ == '__main__':
    for c in CONVERSATION_CATS:
        total = sum(len(s['pairs']) for s in c['sections'])
        print(f"{c['label']}: {total} pairs")
