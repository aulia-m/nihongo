HOME_ROUTINE = {
    "id": "home", "label": "Home & Routine",
    "icon": "ti-home", "color": "#FF9500",
    "dark_color": "#FF9F0A", "subtitle": "House, daily habits, household phrases",
    "sections": [
        {"title": "Morning Routine", "pairs": [
            {"concept": "Leaving home", "polite": {"jp": "行ってまいります。", "rd": "Itte mairimasu.", "en": "I shall be off now."}, "casual": {"jp": "行ってきます。", "rd": "Itte kimasu.", "en": "I'm heading out!"}, "note": "The person staying replies 行ってらっしゃい. This exchange happens every single day in Japanese homes.", "badges": ["key"]},
            {"concept": "See you off", "single": True, "polite": {"jp": "行ってらっしゃい。", "rd": "Itte rasshai.", "en": "Take care! / See you later."}, "note": "Reply to 行ってきます from the person staying home. No casual alternative — always warm.", "badges": ["key"]},
            {"concept": "I'm home", "single": True, "polite": {"jp": "ただいま。", "rd": "Tadaima.", "en": "I'm home!"}, "note": "Announced every time you enter your home. The reply is おかえり. A set expression.", "badges": ["key"]},
            {"concept": "Welcome back", "polite": {"jp": "おかえりなさい。", "rd": "Okaeri nasai.", "en": "Welcome back."}, "casual": {"jp": "おかえり。", "rd": "Okaeri.", "en": "You're back!"}, "note": "Reply to ただいま. Drop なさい with family.", "badges": ["key"]},
            {"concept": "Wake up", "polite": {"jp": "そろそろ起きてください。", "rd": "Sorosoro okite kudasai.", "en": "Please wake up now."}, "casual": {"jp": "もう起きて！", "rd": "Mō okite!", "en": "Get up already!"}, "note": "もう = already/enough. そろそろ = about time.", "badges": []},
            {"concept": "Brush teeth", "polite": {"jp": "歯を磨いてください。", "rd": "Ha o migaite kudasai.", "en": "Please brush your teeth."}, "casual": {"jp": "歯磨きした？", "rd": "Hamigaki shita?", "en": "Did you brush your teeth?"}, "note": "歯磨き (hamigaki) = tooth-brushing. 歯ブラシ (ha burashi) = toothbrush.", "badges": []},
            {"concept": "Wash your face", "polite": {"jp": "顔を洗ってください。", "rd": "Kao o aratte kudasai.", "en": "Please wash your face."}, "casual": {"jp": "顔洗った？", "rd": "Kao aratta?", "en": "Washed your face?"}, "note": "顔 = face. 洗う = to wash.", "badges": []},
            {"concept": "Eat breakfast", "polite": {"jp": "朝食をお召し上がりください。", "rd": "Chōshoku o omeshiagari kudasai.", "en": "Please have breakfast."}, "casual": {"jp": "朝ごはん食べた？", "rd": "Asa gohan tabeta?", "en": "Did you eat breakfast?"}, "note": "朝ごはん = breakfast (casual). 朝食 (chōshoku) = breakfast (formal).", "badges": []},
        ]},
        {"title": "Daily Routine Verbs", "pairs": [
            {"concept": "Wake up / get up", "single": True, "polite": {"jp": "起きる (おきる)", "rd": "Okiru", "en": "To wake up / get up"}, "note": "何時に起きますか (nanji ni okimasu ka) = what time do you wake up? 早起き (hayaoki) = early riser.", "badges": []},
            {"concept": "Sleep / go to bed", "single": True, "polite": {"jp": "寝る (ねる)", "rd": "Neru", "en": "To sleep / go to bed"}, "note": "何時に寝ますか = what time do you go to bed? 昼寝 (hirune) = nap.", "badges": []},
            {"concept": "Commute", "single": True, "polite": {"jp": "通勤する (つうきんする)", "rd": "Tsūkin suru", "en": "To commute to work"}, "note": "通勤時間 (tsūkin jikan) = commute time. 電車で通勤する = commute by train.", "badges": []},
            {"concept": "Return home", "single": True, "polite": {"jp": "帰宅する (きたくする)", "rd": "Kitaku suru", "en": "To return home"}, "note": "帰宅時間 = time of returning home. 帰る (kaeru) = to go/come home (casual).", "badges": []},
            {"concept": "Cook", "single": True, "polite": {"jp": "料理する (りょうりする)", "rd": "Ryōri suru", "en": "To cook"}, "note": "夕食を作る (yūshoku o tsukuru) = to make dinner. 料理が得意 = good at cooking.", "badges": []},
            {"concept": "Take a bath / shower", "polite": {"jp": "お風呂に入る", "rd": "Ofuro ni hairu", "en": "To take a bath (soaking)"}, "casual": {"jp": "シャワーを浴びる", "rd": "Shawā o abiru", "en": "To take a shower"}, "note": "Japanese homes usually have a separate soaking tub. The whole family uses the same water — shower before getting in.", "badges": ["cultural"]},
            {"concept": "Do laundry", "polite": {"jp": "洗濯をする", "rd": "Sentaku o suru", "en": "To do laundry"}, "casual": {"jp": "洗濯する", "rd": "Sentaku suru", "en": "Do the washing"}, "note": "洗濯物 = laundry/washing. 洗濯機 = washing machine. 干す (hosu) = to hang out to dry.", "badges": []},
            {"concept": "Clean / tidy", "polite": {"jp": "掃除をする", "rd": "Sōji o suru", "en": "To clean"}, "casual": {"jp": "片付ける", "rd": "Katazukeru", "en": "To tidy up"}, "note": "掃除 = cleaning. 片付ける = to put things away/tidy up. 掃除機をかける = to vacuum.", "badges": []},
        ]},
        {"title": "Household Instructions", "pairs": [
            {"concept": "Turn off the light", "polite": {"jp": "電気を消してください。", "rd": "Denki o keshite kudasai.", "en": "Please turn off the light."}, "casual": {"jp": "電気消して。", "rd": "Denki keshite.", "en": "Turn off the light."}, "note": "消す works for any appliance — TV, AC, stove, fan.", "badges": []},
            {"concept": "Turn on the light", "polite": {"jp": "電気をつけてください。", "rd": "Denki o tsukete kudasai.", "en": "Please turn on the light."}, "casual": {"jp": "電気つけて。", "rd": "Denki tsukete.", "en": "Turn on the light."}, "note": "つける = to switch on. Same verb for any device.", "badges": []},
            {"concept": "Take out the trash", "polite": {"jp": "ゴミを出してください。", "rd": "Gomi o dashite kudasai.", "en": "Please take out the rubbish."}, "casual": {"jp": "ゴミ出して。", "rd": "Gomi dashite.", "en": "Take out the trash."}, "note": "ゴミの日 = garbage day. Japan has strict recycling and sorting rules.", "badges": []},
            {"concept": "Don't forget your key", "polite": {"jp": "鍵をお忘れなく。", "rd": "Kagi o owasure naku.", "en": "Please don't forget your key."}, "casual": {"jp": "鍵、忘れずに。", "rd": "Kagi, wasurezu ni.", "en": "Don't forget your key."}, "note": "忘れずに = without forgetting.", "badges": []},
            {"concept": "The bath is ready", "single": True, "polite": {"jp": "お風呂が沸きました。", "rd": "Ofuro ga wakimashita.", "en": "The bath is ready."}, "note": "沸く = to heat up. A classic household announcement. Always said warmly.", "badges": ["cultural"]},
        ]},
        {"title": "Rooms & Home Vocabulary", "pairs": [
            {"concept": "Living room", "polite": {"jp": "居間 (いま)", "rd": "Ima", "en": "Living room (traditional)"}, "casual": {"jp": "リビング", "rd": "Ribingu", "en": "Living room (modern)"}, "note": "リビング is now more common. 居間 sounds more traditional.", "badges": []},
            {"concept": "Kitchen", "polite": {"jp": "台所 (だいどころ)", "rd": "Daidokoro", "en": "Kitchen (traditional)"}, "casual": {"jp": "キッチン", "rd": "Kichin", "en": "Kitchen (modern)"}, "note": "Both widely used. 台所 sounds more homely.", "badges": []},
            {"concept": "Bathroom / Toilet", "single": True, "polite": {"jp": "お風呂場 (おふろば) / トイレ", "rd": "Ofuroba / Toire", "en": "Bathing room / Toilet"}, "note": "In Japan these are SEPARATE rooms. お風呂場 = bathing only. トイレ = toilet only. お手洗い (otearai) = more polite word for toilet.", "badges": ["cultural", "key"]},
            {"concept": "Entryway", "single": True, "polite": {"jp": "玄関 (げんかん)", "rd": "Genkan", "en": "Front entryway — where shoes are removed"}, "note": "Always remove shoes at the 玄関 before stepping up into the home. A core part of Japanese home culture.", "badges": ["cultural", "key"]},
            {"concept": "Japanese tatami room", "single": True, "polite": {"jp": "和室 (わしつ) / 畳 (たたみ)", "rd": "Washitsu / Tatami", "en": "Japanese-style room / Tatami mat"}, "note": "和室 = Japanese-style room with tatami floors. 洋室 (yōshitsu) = Western-style room. Don't wear slippers on tatami.", "badges": ["cultural"]},
            {"concept": "Indoor slippers", "single": True, "polite": {"jp": "スリッパ", "rd": "Surippa", "en": "Indoor slippers"}, "note": "Worn after removing shoes at 玄関. Separate toilet slippers exist — swap when entering the toilet and remember to swap back. A classic visitor mistake.", "badges": ["cultural", "key"]},
        ]},
        {"title": "Household Phrases", "pairs": [
            {"concept": "Electricity bill is high", "polite": {"jp": "電気代がかなり高くなっております。", "rd": "Denkidai ga kanari takaku natte orimasu.", "en": "The electricity costs have risen considerably."}, "casual": {"jp": "電気代が高い。", "rd": "Denkidai ga takai.", "en": "The electricity bill is huge."}, "note": "〜代 = cost/fee. 水道代 = water bill. ガス代 = gas bill. ネット代 = internet bill.", "badges": []},
            {"concept": "The bulb has blown", "polite": {"jp": "電球が切れてしまったようです。", "rd": "Denkyū ga kirete shimatta yō desu.", "en": "It seems the light bulb has blown."}, "casual": {"jp": "電球が切れた。", "rd": "Denkyū ga kireta.", "en": "The bulb's gone."}, "note": "切れる = to snap/blow/run out. Also used for fuses, thread, phone battery.", "badges": []},
            {"concept": "Moving house", "polite": {"jp": "引っ越しをする予定です。", "rd": "Hikkoshi o suru yotei desu.", "en": "I'm planning to move house."}, "casual": {"jp": "引っ越しする。", "rd": "Hikkoshi suru.", "en": "I'm moving."}, "note": "引っ越し = moving house. 敷金 (shikikin) = security deposit. 礼金 (reikin) = key money.", "badges": []},
            {"concept": "How much is the rent", "polite": {"jp": "家賃はおいくらでしょうか？", "rd": "Yachin wa oikura deshō ka?", "en": "How much is the rent?"}, "casual": {"jp": "家賃はいくらですか？", "rd": "Yachin wa ikura desu ka?", "en": "What's the rent?"}, "note": "家賃 = rent. Essential when house-hunting in Japan.", "badges": []},
        ]},
    ]
}

WEATHER_NATURE = {
    "id": "weather", "label": "Weather & Nature",
    "icon": "ti-sun", "color": "#5AC8FA",
    "dark_color": "#5AC8F5", "subtitle": "Weather, seasons, animals, plants",
    "sections": [
        {"title": "Talking About Weather", "pairs": [
            {"concept": "Nice weather today", "polite": {"jp": "今日はいいお天気ですね。", "rd": "Kyō wa ii otenki desu ne.", "en": "It's lovely weather today, isn't it."}, "casual": {"jp": "今日いい天気だね。", "rd": "Kyō ii tenki da ne.", "en": "Nice day today!"}, "note": "Talking about weather is the #1 small talk opener in Japan. ね = seeking agreement. Very natural.", "badges": ["key"]},
            {"concept": "It's hot today", "polite": {"jp": "今日は暑いですね。", "rd": "Kyō wa atsui desu ne.", "en": "It's hot today, isn't it."}, "casual": {"jp": "今日は暑いね〜。", "rd": "Kyō wa atsui ne~.", "en": "So hot today!"}, "note": "暑い (atsui) = hot weather. 蒸し暑い (mushiatsui) = hot and humid. 猛暑 (mōsho) = extreme heat.", "badges": []},
            {"concept": "It's cold today", "polite": {"jp": "今日は寒いですね。", "rd": "Kyō wa samui desu ne.", "en": "It's cold today, isn't it."}, "casual": {"jp": "今日は寒いね〜。", "rd": "Kyō wa samui ne~.", "en": "So cold today!"}, "note": "寒い (samui) = cold weather. 冷たい (tsumetai) = cold to the touch (not weather).", "badges": []},
            {"concept": "It's raining", "polite": {"jp": "雨が降っています。", "rd": "Ame ga futte imasu.", "en": "It is raining."}, "casual": {"jp": "雨降ってる。", "rd": "Ame futteru.", "en": "It's raining."}, "note": "降る (furu) = to fall (rain, snow). 雨が降りそう = looks like it's going to rain.", "badges": []},
            {"concept": "Shall we bring an umbrella", "polite": {"jp": "傘をお持ちになりますか？", "rd": "Kasa o omochi ni narimasu ka?", "en": "Will you take an umbrella?"}, "casual": {"jp": "傘持って行く？", "rd": "Kasa motte iku?", "en": "Taking an umbrella?"}, "note": "傘 = umbrella. 折り畳み傘 = folding umbrella. Essential in Japan.", "badges": []},
            {"concept": "The weather forecast says", "polite": {"jp": "天気予報によりますと、〜だそうです。", "rd": "Tenki yohō ni yorimasu to, ... da sō desu.", "en": "According to the forecast, it will be [weather]."}, "casual": {"jp": "天気予報では〜らしい。", "rd": "Tenki yohō dewa ... rashii.", "en": "Forecast says it'll be [weather]."}, "note": "天気予報 (tenki yohō) = weather forecast. らしい = apparently/I heard.", "badges": []},
        ]},
        {"title": "Weather Vocabulary", "pairs": [
            {"concept": "Sunny / Fine", "single": True, "polite": {"jp": "晴れ (はれ)", "rd": "Hare", "en": "Sunny / Clear / Fine"}, "note": "晴れの日 = a sunny day. 快晴 (kaisei) = beautifully clear sky. Used in weather reports.", "badges": []},
            {"concept": "Cloudy", "single": True, "polite": {"jp": "曇り (くもり)", "rd": "Kumori", "en": "Cloudy / Overcast"}, "note": "曇る (kumoru) = to cloud over. 曇りがち = mostly cloudy.", "badges": []},
            {"concept": "Rain", "single": True, "polite": {"jp": "雨 (あめ)", "rd": "Ame", "en": "Rain"}, "note": "大雨 (ōame) = heavy rain. 小雨 (kosame) = light rain. 雨季 (uki) = rainy season.", "badges": []},
            {"concept": "Snow", "single": True, "polite": {"jp": "雪 (ゆき)", "rd": "Yuki", "en": "Snow"}, "note": "雪が積もる (yuki ga tsumoru) = snow piles up. 初雪 (hatsuyuki) = first snow of the season.", "badges": []},
            {"concept": "Wind", "single": True, "polite": {"jp": "風 (かぜ)", "rd": "Kaze", "en": "Wind"}, "note": "風が強い (kaze ga tsuyoi) = it's windy. 台風 (taifū) = typhoon. 突風 (toppū) = gust.", "badges": []},
            {"concept": "Thunder / Lightning", "single": True, "polite": {"jp": "雷 (かみなり) / 稲妻 (いなずま)", "rd": "Kaminari / Inazuma", "en": "Thunder / Lightning"}, "note": "雷 = thunder (sound). 稲妻 = lightning (flash). 雷雨 (raiu) = thunderstorm.", "badges": []},
            {"concept": "Humid", "single": True, "polite": {"jp": "蒸し暑い (むしあつい)", "rd": "Mushiatsui", "en": "Hot and humid"}, "note": "蒸す (musu) = to steam. Japanese summers are famously humid. 湿度 (shitsudo) = humidity.", "badges": []},
            {"concept": "Warm", "single": True, "polite": {"jp": "暖かい (あたたかい)", "rd": "Atatakai", "en": "Warm (weather / season)"}, "note": "暖かい = comfortably warm (weather). 温かい (atatakai) = warm to the touch (food, drink). Same pronunciation, different kanji.", "badges": []},
            {"concept": "Cool", "single": True, "polite": {"jp": "涼しい (すずしい)", "rd": "Suzushii", "en": "Cool / Pleasantly cool"}, "note": "涼しい describes a pleasant coolness. 秋は涼しい = autumn is cool. 寒い = cold (unpleasant).", "badges": []},
            {"concept": "Typhoon", "single": True, "polite": {"jp": "台風 (たいふう)", "rd": "Taifū", "en": "Typhoon"}, "note": "Japan's typhoon season is June–October. 台風が来る = a typhoon is coming. 台風警報 = typhoon warning.", "badges": ["cultural"]},
        ]},
        {"title": "Seasons", "pairs": [
            {"concept": "Spring", "single": True, "polite": {"jp": "春 (はる)", "rd": "Haru", "en": "Spring (March–May)"}, "note": "Cherry blossom season: 花見 (hanami). 花粉症 (kafunshō) = hay fever — extremely common in spring Japan.", "badges": []},
            {"concept": "Summer", "single": True, "polite": {"jp": "夏 (なつ)", "rd": "Natsu", "en": "Summer (June–August)"}, "note": "Very hot and humid. 夏祭り (natsu matsuri) = summer festivals. 花火 (hanabi) = fireworks. お盆 (Obon) = mid-August.", "badges": []},
            {"concept": "Autumn / Fall", "single": True, "polite": {"jp": "秋 (あき)", "rd": "Aki", "en": "Autumn (September–November)"}, "note": "紅葉 (kōyō) = autumn leaves. 食欲の秋 = the season for eating well. Considered the most pleasant season.", "badges": []},
            {"concept": "Winter", "single": True, "polite": {"jp": "冬 (ふゆ)", "rd": "Fuyu", "en": "Winter (December–February)"}, "note": "年末年始 (nenmatsu nenshi) = year-end and New Year. こたつの季節 = kotatsu season. Cold but dry.", "badges": []},
            {"concept": "Rainy season", "single": True, "polite": {"jp": "梅雨 (つゆ / ばいう)", "rd": "Tsuyu / Baiu", "en": "Rainy season (June–July)"}, "note": "Japan's annual rainy season. Very humid. Ajisai (紫陽花) hydrangeas bloom during 梅雨. 梅雨明け = end of rainy season.", "badges": ["cultural"]},
        ]},
        {"title": "Animals", "pairs": [
            {"concept": "Dog / Cat", "polite": {"jp": "犬 (いぬ) / 猫 (ねこ)", "rd": "Inu / Neko", "en": "Dog / Cat"}, "casual": {"jp": "ワンちゃん / ニャンコ", "rd": "Wan-chan / Nyanko", "en": "Doggy / Kitty (cute forms)"}, "note": "犬 = dog. 猫 = cat. The cute forms ワンちゃん / ニャンコ are used when talking to children or about pets adoringly.", "badges": []},
            {"concept": "Bird / Fish", "single": True, "polite": {"jp": "鳥 (とり) / 魚 (さかな)", "rd": "Tori / Sakana", "en": "Bird / Fish"}, "note": "鳥 = bird generally. 小鳥 (kotori) = small bird. 魚 = fish (live). さしみ = raw fish (food context).", "badges": []},
            {"concept": "Rabbit / Bear", "single": True, "polite": {"jp": "うさぎ / 熊 (くま)", "rd": "Usagi / Kuma", "en": "Rabbit / Bear"}, "note": "うさぎ = rabbit (often written in hiragana). 熊 = bear. 白熊 (shirokuma) = polar bear. 熊注意 = bear warning signs in mountain areas.", "badges": []},
            {"concept": "Monkey / Deer", "single": True, "polite": {"jp": "猿 (さる) / 鹿 (しか)", "rd": "Saru / Shika", "en": "Monkey / Deer"}, "note": "Both are found in Japan. 日光のサル = famous monkeys in Nikko. 奈良の鹿 = famous deer in Nara — they roam freely.", "badges": ["cultural"]},
            {"concept": "Cow / Horse / Pig", "single": True, "polite": {"jp": "牛 (うし) / 馬 (うま) / 豚 (ぶた)", "rd": "Ushi / Uma / Buta", "en": "Cow / Horse / Pig"}, "note": "牛肉 (gyūniku) = beef. 豚肉 (butaniku) = pork. 馬刺し (basashi) = horse sashimi (a delicacy in Kumamoto).", "badges": []},
            {"concept": "Fox / Raccoon dog", "single": True, "polite": {"jp": "狐 (きつね) / 狸 (たぬき)", "rd": "Kitsune / Tanuki", "en": "Fox / Raccoon dog"}, "note": "Both are deeply embedded in Japanese folklore. 狐 = associated with Inari shrines. 狸 = the jolly trickster figure seen at restaurant entrances.", "badges": ["cultural"]},
            {"concept": "Insect / Snake", "single": True, "polite": {"jp": "虫 (むし) / 蛇 (へび)", "rd": "Mushi / Hebi", "en": "Insect, bug / Snake"}, "note": "虫 = insect/bug/worm (broad term). ゴキブリ (gokiburi) = cockroach. 蛇 = snake. マムシ = Japanese pit viper (venomous).", "badges": []},
        ]},
        {"title": "Plants & Nature", "pairs": [
            {"concept": "Flower / Tree / Grass", "single": True, "polite": {"jp": "花 (はな) / 木 (き) / 草 (くさ)", "rd": "Hana / Ki / Kusa", "en": "Flower / Tree / Grass"}, "note": "花 = flower. 木 = tree/wood. 草 = grass/plant. 草花 (kusabana) = flowers and plants collectively.", "badges": []},
            {"concept": "Cherry blossom", "single": True, "polite": {"jp": "桜 (さくら)", "rd": "Sakura", "en": "Cherry blossom / Cherry tree"}, "note": "Japan's national symbol. 花見 (hanami) = viewing blossoms with food and drink. 満開 (mankai) = full bloom.", "badges": ["cultural", "key"]},
            {"concept": "Mountain / River / Sea", "single": True, "polite": {"jp": "山 (やま) / 川 (かわ) / 海 (うみ)", "rd": "Yama / Kawa / Umi", "en": "Mountain / River / Sea"}, "note": "富士山 (Fujisan) = Mt Fuji. 日本海 (Nihonkai) = Sea of Japan. 川 = river. 湖 (mizuumi) = lake.", "badges": []},
            {"concept": "Forest / Park", "single": True, "polite": {"jp": "森 (もり) / 公園 (こうえん)", "rd": "Mori / Kōen", "en": "Forest / Park"}, "note": "森 = forest. 林 (hayashi) = grove/small forest. 公園 = park. 国立公園 (kokusritsu kōen) = national park.", "badges": []},
            {"concept": "Sky / Moon / Star", "single": True, "polite": {"jp": "空 (そら) / 月 (つき) / 星 (ほし)", "rd": "Sora / Tsuki / Hoshi", "en": "Sky / Moon / Star"}, "note": "空 = sky. 月 = moon (also the kanji for Monday). 星 = star. 満月 (mangetsu) = full moon.", "badges": []},
        ]},
    ]
}

FOOD_DRINK = {
    "id": "food", "label": "Food & Drink",
    "icon": "ti-tools-kitchen-2", "color": "#34C759",
    "dark_color": "#30D158", "subtitle": "Dining, ingredients, fruits, vegetables, drinks",
    "sections": [
        {"title": "Entering & Ordering", "pairs": [
            {"concept": "How many in your party", "single": True, "polite": {"jp": "何名様でしょうか？", "rd": "Nannmei-sama deshō ka?", "en": "How many in your party? (Staff asks you)"}, "note": "Know this so you can answer naturally. Staff always say this on arrival.", "badges": ["key"]},
            {"concept": "Two people", "polite": {"jp": "二名でお願いします。", "rd": "Nimei de onegaishimasu.", "en": "Two of us, please."}, "casual": {"jp": "二人です。", "rd": "Futari desu.", "en": "Just the two of us."}, "note": "三人 (sannin)=3, 四人 (yonin)=4. Use 名 (mei) polite, 人 (nin/ri) casual.", "badges": ["key"]},
            {"concept": "Calling the server", "single": True, "polite": {"jp": "すみません！", "rd": "Sumimasen!", "en": "Excuse me! (to call a server)"}, "note": "The universal way to get attention. Raise your hand slightly. Works everywhere.", "badges": ["key"]},
            {"concept": "This one please", "polite": {"jp": "こちらをお願いします。", "rd": "Kochira o onegaishimasu.", "en": "This one, please."}, "casual": {"jp": "これをください。", "rd": "Kore o kudasai.", "en": "I'll have this."}, "note": "Point at the menu. More natural than reading the dish name aloud.", "badges": ["key"]},
            {"concept": "What do you recommend", "polite": {"jp": "おすすめをお聞きしてもよろしいですか？", "rd": "Osusume o okiki shite mo yoroshii desu ka?", "en": "May I ask for your recommendation?"}, "casual": {"jp": "おすすめは何ですか？", "rd": "Osusume wa nan desu ka?", "en": "What do you recommend?"}, "note": "Locals love being asked this.", "badges": []},
            {"concept": "Before eating", "single": True, "polite": {"jp": "いただきます。", "rd": "Itadakimasu.", "en": "Let's eat! (said before every meal)"}, "note": "A set expression of gratitude before eating. No English equivalent. Always said — never skip this.", "badges": ["key", "cultural"]},
            {"concept": "Delicious", "polite": {"jp": "大変美味しゅうございます。", "rd": "Taihen oishū gozaimasu.", "en": "This is wonderfully delicious."}, "casual": {"jp": "おいしい！", "rd": "Oishii!", "en": "Delicious!"}, "note": "The polite form is extremely formal. うまい (umai) is casual/masculine. おいしい is the everyday standard.", "badges": []},
            {"concept": "After eating", "single": True, "polite": {"jp": "ごちそうさまでした。", "rd": "Gochisōsama deshita.", "en": "Thank you for the meal."}, "note": "Said to staff on the way out. Always appreciated. A set expression.", "badges": ["key", "cultural"]},
            {"concept": "The bill please", "polite": {"jp": "お会計をお願いできますか？", "rd": "Okaikei o onegai dekimasu ka?", "en": "Could we have the bill?"}, "casual": {"jp": "お会計お願いします。", "rd": "Okaikei onegaishimasu.", "en": "Bill please."}, "note": "Most natural way to ask for the bill in Japan.", "badges": ["key"]},
            {"concept": "Let's split the bill", "polite": {"jp": "割り勘にさせていただきます。", "rd": "Warikan ni sasete itadakimasu.", "en": "We'll go Dutch, if you don't mind."}, "casual": {"jp": "割り勘にしよう。", "rd": "Warikan ni shiyō.", "en": "Let's split it."}, "note": "割り勘 = Dutch treat/splitting evenly. Very common among peers.", "badges": ["social"]},
        ]},
        {"title": "Dietary & Allergies", "pairs": [
            {"concept": "I have an allergy", "polite": {"jp": "〜アレルギーがございまして。", "rd": "... arerugī ga gozaimashite.", "en": "I have a [ingredient] allergy."}, "casual": {"jp": "〜アレルギーがあります。", "rd": "... arerugī ga arimasu.", "en": "I'm allergic to [ingredient]."}, "note": "Insert: ナッツ (nuts), 卵 (tamago/egg), 乳 (nyū/dairy), えび (shrimp), 小麦 (komugi/wheat).", "badges": ["key", "urgent"]},
            {"concept": "Does it contain X", "polite": {"jp": "〜は含まれておりますか？", "rd": "... wa fukumarete orimasu ka?", "en": "Does it contain [ingredient]?"}, "casual": {"jp": "〜は入っていますか？", "rd": "... wa haitte imasu ka?", "en": "Is there [ingredient] in this?"}, "note": "Critical for allergy checking. 入る = to be contained in.", "badges": ["key"]},
            {"concept": "I can't eat meat", "polite": {"jp": "お肉類はいただけないのですが。", "rd": "Oniku rui wa itadakenai no desu ga.", "en": "I'm unable to eat meat."}, "casual": {"jp": "お肉は食べられません。", "rd": "Oniku wa taberaremasen.", "en": "I can't eat meat."}, "note": "〜は食べられません = I cannot eat 〜. Adapt to any food.", "badges": []},
            {"concept": "Is it halal", "polite": {"jp": "ハラール対応はされていますか？", "rd": "Harāru taiō wa sarete imasu ka?", "en": "Do you have halal options?"}, "casual": {"jp": "ハラールですか？", "rd": "Harāru desu ka?", "en": "Is it halal?"}, "note": "Halal-certified restaurants are increasing across Japan.", "badges": []},
        ]},
        {"title": "Konbini & Takeout", "pairs": [
            {"concept": "Please heat it", "polite": {"jp": "温めていただけますか？", "rd": "Atatamete itadakemasu ka?", "en": "Could you heat this?"}, "casual": {"jp": "温めてください。", "rd": "Atatamete kudasai.", "en": "Please heat it."}, "note": "For bento, onigiri, or packaged food at the konbini counter.", "badges": ["key"]},
            {"concept": "No bag needed", "polite": {"jp": "袋はお断りします。", "rd": "Fukuro wa okotowari shimasu.", "en": "I'll decline a bag."}, "casual": {"jp": "袋はいりません。", "rd": "Fukuro wa irimasen.", "en": "No bag thanks."}, "note": "袋 = bag. irimasen = don't need.", "badges": []},
            {"concept": "Do you have a points card", "single": True, "polite": {"jp": "ポイントカードはお持ちですか？", "rd": "Pointo kādo wa omochi desu ka?", "en": "Do you have a points card? (Staff asks you)"}, "note": "Staff will always ask this. Answer: ありません or はい、あります。", "badges": ["key", "cultural"]},
            {"concept": "Takeout please", "polite": {"jp": "お持ち帰りでお願いします。", "rd": "Omochikaeri de onegaishimasu.", "en": "For takeout, please."}, "casual": {"jp": "テイクアウトでお願いします。", "rd": "Teikuauto de onegaishimasu.", "en": "Takeout please."}, "note": "お持ち帰り is the Japanese word. テイクアウト is the loanword. Both work.", "badges": []},
        ]},
        {"title": "Food Ingredients", "pairs": [
            {"concept": "Rice (cooked) / Bread", "single": True, "polite": {"jp": "ご飯 (ごはん) / パン", "rd": "Gohan / Pan", "en": "Cooked rice / Bread"}, "note": "ご飯 = cooked rice, also means 'meal'. お米 (okome) = uncooked rice. パン from Portuguese 'pão'.", "badges": ["key"]},
            {"concept": "Meat / Fish / Egg", "single": True, "polite": {"jp": "肉 (にく) / 魚 (さかな) / 卵 (たまご)", "rd": "Niku / Sakana / Tamago", "en": "Meat / Fish / Egg"}, "note": "牛肉 = beef. 豚肉 = pork. 鶏肉 = chicken. 卵 = egg (raw). 玉子 (tamago) = egg (cooked).", "badges": []},
            {"concept": "Tofu / Noodles / Soup", "single": True, "polite": {"jp": "豆腐 (とうふ) / 麺 (めん) / 汁 (しる)", "rd": "Tōfu / Men / Shiru", "en": "Tofu / Noodles / Soup"}, "note": "麺 = noodles generally. ラーメン / うどん / そば are all types of 麺. 味噌汁 (miso shiru) = miso soup.", "badges": []},
            {"concept": "Salt / Sugar / Soy sauce", "single": True, "polite": {"jp": "塩 (しお) / 砂糖 (さとう) / 醤油 (しょうゆ)", "rd": "Shio / Satō / Shōyu", "en": "Salt / Sugar / Soy sauce"}, "note": "醤油 = soy sauce — the most important condiment in Japanese cooking.", "badges": []},
        ]},
        {"title": "Fruits — 果物 (くだもの)", "pairs": [
            {"concept": "Apple / Banana", "single": True, "polite": {"jp": "りんご / バナナ", "rd": "Ringo / Banana", "en": "Apple / Banana"}, "note": "りんご is always in hiragana. アップル is also used but less common. Japan is famous for perfectly cultivated fruit.", "badges": []},
            {"concept": "Orange / Mandarin", "single": True, "polite": {"jp": "オレンジ / みかん", "rd": "Orenji / Mikan", "en": "Orange / Mandarin / Clementine"}, "note": "みかん = mandarin/satsuma — far more common in Japan than oranges. A classic winter fruit.", "badges": []},
            {"concept": "Strawberry / Grape", "single": True, "polite": {"jp": "いちご / ぶどう", "rd": "Ichigo / Budō", "en": "Strawberry / Grape"}, "note": "いちご = strawberry. ぶどう = grape. Japanese strawberries and grapes are prized for sweetness.", "badges": []},
            {"concept": "Peach / Watermelon", "single": True, "polite": {"jp": "桃 (もも) / スイカ", "rd": "Momo / Suika", "en": "Peach / Watermelon"}, "note": "桃 = peach. Okayama prefecture is famous for peaches. スイカ = watermelon — a summer staple.", "badges": []},
            {"concept": "Melon / Pineapple", "single": True, "polite": {"jp": "メロン / パイナップル", "rd": "Meron / Painappuru", "en": "Melon / Pineapple"}, "note": "Japanese melons (especially マスクメロン) can cost thousands of yen and are often given as luxury gifts.", "badges": []},
            {"concept": "Pear / Lemon / Cherry", "single": True, "polite": {"jp": "梨 (なし) / レモン / さくらんぼ", "rd": "Nashi / Remon / Sakuranbo", "en": "Pear / Lemon / Cherry"}, "note": "梨 = Japanese pear (round, crisp, different from European pears). さくらんぼ = cherry (not to be confused with 桜 = cherry blossom tree).", "badges": []},
        ]},
        {"title": "Vegetables — 野菜 (やさい)", "pairs": [
            {"concept": "Tomato / Carrot / Onion", "single": True, "polite": {"jp": "トマト / にんじん / たまねぎ", "rd": "Tomato / Ninjin / Tamanegi", "en": "Tomato / Carrot / Onion"}, "note": "All very common in Japanese cooking. にんじん from Dutch 'wortel' via Portuguese. 玉ねぎ = ball onion.", "badges": []},
            {"concept": "Potato / Sweet potato", "single": True, "polite": {"jp": "じゃがいも / さつまいも", "rd": "Jagaimo / Satsumaimo", "en": "Potato / Sweet potato"}, "note": "じゃがいも = regular potato (from 'Jacatra' = Jakarta, where it arrived from). さつまいも = sweet potato — popular in autumn.", "badges": []},
            {"concept": "Cucumber / Eggplant", "single": True, "polite": {"jp": "きゅうり / なす", "rd": "Kyūri / Nasu", "en": "Cucumber / Eggplant / Aubergine"}, "note": "きゅうり = cucumber. なす = eggplant/aubergine. Both used in pickles (漬物 tsukemono).", "badges": []},
            {"concept": "Cabbage / Lettuce", "single": True, "polite": {"jp": "キャベツ / レタス", "rd": "Kyabetsu / Retasu", "en": "Cabbage / Lettuce"}, "note": "キャベツ = cabbage — essential in tonkatsu and okonomiyaki. レタス = lettuce.", "badges": []},
            {"concept": "Mushroom / Radish / Garlic", "single": True, "polite": {"jp": "きのこ / 大根 (だいこん) / にんにく", "rd": "Kinoko / Daikon / Ninniku", "en": "Mushroom / Daikon radish / Garlic"}, "note": "きのこ = mushroom (general). 大根 = Japanese white radish — very common. にんにく = garlic.", "badges": []},
            {"concept": "Green pepper / Broccoli / Corn", "single": True, "polite": {"jp": "ピーマン / ブロッコリー / とうもろこし", "rd": "Pīman / Burokkorī / Tōmorokoshi", "en": "Green pepper / Broccoli / Corn"}, "note": "ピーマン from French 'piment'. とうもろこし = corn on the cob. コーン (kōn) = corn (canned/kernels).", "badges": []},
        ]},
        {"title": "Drinks — 飲み物 (のみもの)", "pairs": [
            {"concept": "Water / Tea", "polite": {"jp": "お水 (おみず) / お茶 (おちゃ)", "rd": "Omizu / Ocha", "en": "Water / Japanese tea"}, "casual": {"jp": "水 / お茶", "rd": "Mizu / Ocha", "en": "Water / Tea"}, "note": "Water is free at most Japanese restaurants. お茶 = green tea by default. 紅茶 (kōcha) = black tea.", "badges": ["key"]},
            {"concept": "Coffee / Juice", "single": True, "polite": {"jp": "コーヒー / ジュース", "rd": "Kōhī / Jūsu", "en": "Coffee / Juice"}, "note": "コーヒー = coffee. ブラック = black (no milk/sugar). ジュース = juice or any soft drink in casual speech.", "badges": []},
            {"concept": "Milk / Soda", "single": True, "polite": {"jp": "牛乳 (ぎゅうにゅう) / 炭酸水 (たんさんすい)", "rd": "Gyūnyū / Tansansui", "en": "Milk / Sparkling water"}, "note": "牛乳 = cow's milk. ミルク (miruku) = milk in a drink context. 炭酸水 = sparkling water. ソーダ (sōda) = soda.", "badges": []},
            {"concept": "Beer / Wine", "single": True, "polite": {"jp": "ビール / ワイン", "rd": "Bīru / Wain", "en": "Beer / Wine"}, "note": "ビール = beer. 生ビール (nama bīru) = draft beer. ワイン = wine. 赤 (aka) = red. 白 (shiro) = white.", "badges": []},
            {"concept": "Sake / Shochu", "single": True, "polite": {"jp": "日本酒 (にほんしゅ) / 焼酎 (しょうちゅう)", "rd": "Nihonshu / Shōchū", "en": "Japanese sake / Shochu"}, "note": "日本酒 = rice wine. お酒 (osake) = alcohol generally. 焼酎 = distilled spirit, often potato or barley-based.", "badges": ["cultural"]},
        ]},
    ]
}

CLOTHING_HEALTH = {
    "id": "clothing", "label": "Clothing & Health",
    "icon": "ti-shirt", "color": "#AF52DE",
    "dark_color": "#BF5AF2", "subtitle": "Clothing, verbs, body, health phrases",
    "sections": [
        {"title": "Putting On & Taking Off", "pairs": [
            {"concept": "Upper body — 着る・脱ぐ", "polite": {"jp": "着てください。/ 脱いでください。", "rd": "Kite kudasai. / Nuide kudasai.", "en": "Please put it on. / Please take it off."}, "casual": {"jp": "着て。/ 脱いで。", "rd": "Kite. / Nuide.", "en": "Put it on. / Take it off."}, "note": "着る (kiru) = put on upper body. 脱ぐ (nugu) = take off. Shirts, jackets, coats, dresses, kimono.", "badges": ["key"]},
            {"concept": "Lower body & feet — 履く・脱ぐ", "polite": {"jp": "履いてください。/ 脱いでください。", "rd": "Haite kudasai. / Nuide kudasai.", "en": "Please put them on. / Please take them off."}, "casual": {"jp": "履いて。/ 脱いで。", "rd": "Haite. / Nuide.", "en": "Put them on. / Take them off."}, "note": "履く (haku) = put on lower body/feet. 脱ぐ removes all clothing. Trousers, skirts, socks, shoes.", "badges": ["key"]},
            {"concept": "Head items — 被る・取る", "polite": {"jp": "被ってください。/ 取ってください。", "rd": "Kabutte kudasai. / Totte kudasai.", "en": "Please put it on. / Please take it off."}, "casual": {"jp": "被って。/ 取って。", "rd": "Kabutte. / Totte.", "en": "Put your hat on. / Take it off."}, "note": "被る (kaburu) = poured over head. 取る (toru) = remove. Caps, beanies, helmets, hoods.", "badges": []},
            {"concept": "Accessories — する・外す", "polite": {"jp": "お付けください。/ 外してください。", "rd": "Otsuke kudasai. / Hazushite kudasai.", "en": "Please put it on. / Please take it off."}, "casual": {"jp": "する。/ 外して。", "rd": "Suru. / Hazushite.", "en": "Wear it. / Take it off."}, "note": "する (suru) = wear small accessories. 外す (hazusu) = remove/unfasten. Glasses, earrings, rings, watches.", "badges": ["key"]},
        ]},
        {"title": "Clothing Items", "pairs": [
            {"concept": "Shirts", "polite": {"jp": "ワイシャツ", "rd": "Waishatsu", "en": "Dress shirt / Button-up"}, "casual": {"jp": "Tシャツ / シャツ", "rd": "T-shatsu / Shatsu", "en": "T-shirt / Casual shirt"}, "note": "ワイシャツ = formal dress shirt (from 'white shirt'). Tシャツ = t-shirt.", "badges": []},
            {"concept": "Trousers — IMPORTANT", "polite": {"jp": "ズボン", "rd": "Zubon", "en": "Trousers (the correct word)"}, "casual": {"jp": "⚠️ パンツ = UNDERWEAR", "rd": "Pantsu = underwear in Japan!", "en": "NEVER say パンツ when you mean trousers"}, "note": "This is a critical false friend. パンツ = underwear in Japan. Always say ズボン for trousers. Saying パンツ when you mean trousers will cause laughter.", "badges": ["key", "urgent"]},
            {"concept": "Dress / Skirt", "polite": {"jp": "ドレス / スカート", "rd": "Doresu / Sukāto", "en": "Formal dress / Skirt"}, "casual": {"jp": "ワンピース / スカート", "rd": "Wanpīsu / Sukāto", "en": "Casual dress / Skirt"}, "note": "ワンピース (from 'one-piece') = everyday dress. ドレス = formal/evening wear.", "badges": []},
            {"concept": "Coat / Jacket", "single": True, "polite": {"jp": "コート / ジャケット / 上着 (うわぎ)", "rd": "Kōto / Jaketto / Uwagi", "en": "Coat / Jacket / Any outer layer"}, "note": "上着 = literally 'top clothing' — any outer layer. ダウンジャケット = puffer jacket. カーディガン = cardigan.", "badges": []},
            {"concept": "Shoes", "single": True, "polite": {"jp": "靴 (くつ)", "rd": "Kutsu", "en": "Shoes"}, "note": "Always removed at 玄関. スニーカー = sneakers. ヒール = heels. ブーツ = boots. 靴下 (kutsushita) = socks.", "badges": ["cultural", "key"]},
        ]},
        {"title": "Sizes & Shopping for Clothes", "pairs": [
            {"concept": "Can I try this on", "polite": {"jp": "試着させていただけますか？", "rd": "Shichaku sasete itadakemasu ka?", "en": "May I try this on?"}, "casual": {"jp": "試着してもいいですか？", "rd": "Shichaku shite mo ii desu ka?", "en": "Can I try this on?"}, "note": "試着 = fitting/trying on clothing. 試着室 = fitting room.", "badges": []},
            {"concept": "Too big / too small", "polite": {"jp": "少し大きすぎる / 小さすぎるようです。", "rd": "Sukoshi ōkisugiru / chīsasugiru yō desu.", "en": "It seems a little too big / small."}, "casual": {"jp": "大きすぎます。/ 小さすぎます。", "rd": "Ōkisugimasu. / Chīsasugimasu.", "en": "Too big. / Too small."}, "note": "〜すぎる = too [adj]. Core pattern: adjective stem + すぎる.", "badges": ["key"]},
            {"concept": "Just right", "polite": {"jp": "ちょうどよいサイズです。", "rd": "Chōdo yoi saizu desu.", "en": "It's just the right size."}, "casual": {"jp": "ちょうどいい！", "rd": "Chōdo ii!", "en": "Perfect fit!"}, "note": "ちょうど = exactly/just. One of the most satisfying phrases to say.", "badges": []},
            {"concept": "Tight / Loose", "polite": {"jp": "少々きつい / ゆるい感じです。", "rd": "Shōshō kitsui / yurui kanji desu.", "en": "It feels a little tight / loose."}, "casual": {"jp": "きつい。/ ゆるい。", "rd": "Kitsui. / Yurui.", "en": "Tight. / Loose."}, "note": "きつい = tight/snug. ゆるい = loose/baggy.", "badges": ["key"]},
            {"concept": "That looks good on you", "polite": {"jp": "とてもよくお似合いです。", "rd": "Totemo yoku oniai desu.", "en": "That suits you very well."}, "casual": {"jp": "それ、似合ってるよ。", "rd": "Sore, niatteru yo.", "en": "That looks great on you!"}, "note": "似合う = to suit someone. A genuine and much-appreciated compliment.", "badges": ["social"]},
        ]},
        {"title": "Colours", "pairs": [
            {"concept": "Red / Blue", "polite": {"jp": "赤 (あか) / 青 (あお)", "rd": "Aka / Ao", "en": "Red / Blue (nouns)"}, "casual": {"jp": "赤い / 青い", "rd": "Akai / Aoi", "en": "Red / Blue (adjectives)"}, "note": "Add い to make an adjective: 赤い車 = red car. 青 historically covered both blue and green — traffic lights are 青 even though they look green.", "badges": ["key", "cultural"]},
            {"concept": "White / Black", "polite": {"jp": "白 (しろ) / 黒 (くろ)", "rd": "Shiro / Kuro", "en": "White / Black (nouns)"}, "casual": {"jp": "白い / 黒い", "rd": "Shiroi / Kuroi", "en": "White / Black (adjectives)"}, "note": "白い = white adjective. 黒い = black adjective. 白黒 = black and white.", "badges": ["key"]},
            {"concept": "Green / Yellow / Orange", "single": True, "polite": {"jp": "緑 (みどり) / 黄色 (きいろ) / オレンジ", "rd": "Midori / Kiiro / Orenji", "en": "Green / Yellow / Orange"}, "note": "緑色 (midori-iro) = green colour. 黄色い (kiiroi) = yellow adjective. オレンジ = orange (loanword).", "badges": []},
            {"concept": "Brown / Grey / Pink / Purple", "single": True, "polite": {"jp": "茶色 / 灰色 / ピンク / 紫", "rd": "Chairo / Haiiro / Pinku / Murasaki", "en": "Brown / Grey / Pink / Purple"}, "note": "茶 = tea (brown = tea colour). 灰 = ash (grey = ash colour). グレー (gurē) = modern loanword for grey. 紫 was historically associated with nobility.", "badges": []},
        ]},
        {"title": "Body & Health", "pairs": [
            {"concept": "I feel unwell", "polite": {"jp": "気分が優れません。", "rd": "Kibun ga suguremasen.", "en": "I'm not feeling well."}, "casual": {"jp": "気分が悪い。", "rd": "Kibun ga warui.", "en": "I feel sick."}, "note": "気分 = feeling/mood. 悪い = bad. General unwellness.", "badges": ["key"]},
            {"concept": "Body part hurts", "polite": {"jp": "〜が痛いのですが。", "rd": "... ga itai no desu ga.", "en": "[Body part] hurts."}, "casual": {"jp": "〜が痛い。", "rd": "... ga itai.", "en": "My [body part] hurts."}, "note": "Pattern: body part + が + 痛い. 頭 (atama) = head. お腹 (onaka) = stomach. のど = throat. 背中 = back.", "badges": ["key"]},
            {"concept": "I have a fever", "polite": {"jp": "熱があるかもしれません。", "rd": "Netsu ga aru kamo shiremasen.", "en": "I may have a fever."}, "casual": {"jp": "熱あるかも。", "rd": "Netsu aru kamo.", "en": "I think I have a fever."}, "note": "熱を測る = to take temperature. 解熱剤 (genestu-zai) = fever reducer.", "badges": []},
            {"concept": "I have a cold", "polite": {"jp": "風邪をひいてしまいました。", "rd": "Kaze o hiite shimaimashita.", "en": "I've caught a cold."}, "casual": {"jp": "風邪ひいた。", "rd": "Kaze hiita.", "en": "I've got a cold."}, "note": "風邪をひく = to catch a cold. 風邪薬 = cold medicine. ひどい風邪 = bad cold.", "badges": []},
            {"concept": "I'm hungry / thirsty", "polite": {"jp": "お腹が空いてまいりました。/ 喉が渇いております。", "rd": "Onaka ga suite mairimashita. / Nodo ga kawaite orimasu.", "en": "I've become hungry. / I'm thirsty."}, "casual": {"jp": "お腹空いた。/ 喉渇いた。", "rd": "Onaka suita. / Nodo kawaita.", "en": "I'm hungry. / I'm thirsty."}, "note": "お腹 = stomach. のど = throat. 渇く = to dry up/be parched.", "badges": ["key"]},
            {"concept": "Head / Stomach / Throat", "single": True, "polite": {"jp": "頭 (あたま) / お腹 (おなか) / のど", "rd": "Atama / Onaka / Nodo", "en": "Head / Stomach / Throat"}, "note": "Core body parts for health conversations. 背中 (senaka) = back. 足 (ashi) = leg/foot. 手 (te) = hand.", "badges": []},
        ]},
    ]
}

DAILY_CATS = [HOME_ROUTINE, WEATHER_NATURE, FOOD_DRINK, CLOTHING_HEALTH]

if __name__ == '__main__':
    for c in DAILY_CATS:
        total = sum(len(s['pairs']) for s in c['sections'])
        print(f"{c['label']}: {total} pairs")
