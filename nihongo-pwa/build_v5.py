# ── Data: all phrase pairs ─────────────────────────────────────────────
# Format: { section, pairs: [{concept, polite:{jp,rd,en}, casual:{jp,rd,en}, note, badges, single}] }
# single=True means only one register exists

CATEGORIES = [
  {
    "id": "daily",
    "icon": "ti-home",
    "label": "Daily Life",
    "count_label": "Greetings, home, social",
    "sections": [
      {
        "title": "Morning Greetings",
        "pairs": [
          {"concept":"Good morning","polite":{"jp":"おはようございます。","rd":"Ohayō gozaimasu.","en":"Good morning."},"casual":{"jp":"おはよう。","rd":"Ohayō.","en":"Morning!"},"note":"Use polite with neighbours, colleagues, anyone you're not close to.","badges":["key"]},
          {"concept":"Leaving home","polite":{"jp":"行ってまいります。","rd":"Itte mairimasu.","en":"I shall be off now."},"casual":{"jp":"行ってきます。","rd":"Itte kimasu.","en":"I'm heading out!"},"note":"The person staying replies 行ってらっしゃい. This exchange happens every single day in Japanese homes.","badges":["key"]},
          {"concept":"See you off","single":True,"polite":{"jp":"行ってらっしゃい。","rd":"Itte rasshai.","en":"Take care! / See you later."},"note":"Reply to 行ってきます. Said by whoever stays home. No casual alternative — this phrase is always warm.","badges":["key"]},
          {"concept":"I'm home","single":True,"polite":{"jp":"ただいま。","rd":"Tadaima.","en":"I'm home!"},"note":"Announced every time you enter your home. The reply is おかえり. This is a set expression with no formal/casual split.","badges":["key"]},
          {"concept":"Welcome back","polite":{"jp":"おかえりなさい。","rd":"Okaeri nasai.","en":"Welcome back."},"casual":{"jp":"おかえり。","rd":"Okaeri.","en":"You're back!"},"note":"Reply to ただいま. Drop なさい with family.","badges":["key"]},
          {"concept":"Did you eat breakfast","polite":{"jp":"朝食はお済みですか？","rd":"Chōshoku wa osumi desu ka?","en":"Have you had breakfast?"},"casual":{"jp":"朝ごはん食べた？","rd":"Asa gohan tabeta?","en":"Did you eat?"},"note":"The polite version is rarely used at home — shown here for completeness.","badges":["casual"]},
          {"concept":"Get up","polite":{"jp":"そろそろ起きてください。","rd":"Sorosoro okite kudasai.","en":"Please wake up now."},"casual":{"jp":"もう起きて！","rd":"Mō okite!","en":"Get up already!"},"note":"もう = already/enough. そろそろ = about time.","badges":["casual"]},
        ]
      },
      {
        "title": "Household Instructions",
        "pairs": [
          {"concept":"Turn off the light","polite":{"jp":"電気を消してください。","rd":"Denki o keshite kudasai.","en":"Please turn off the light."},"casual":{"jp":"電気消して。","rd":"Denki keshite.","en":"Turn off the light."},"note":"消す works for any appliance — TV, AC, stove.","badges":[]},
          {"concept":"Turn on the light","polite":{"jp":"電気をつけてください。","rd":"Denki o tsukete kudasai.","en":"Please turn on the light."},"casual":{"jp":"電気つけて。","rd":"Denki tsukete.","en":"Turn on the light."},"note":"つける = to switch on. Same verb for any device.","badges":[]},
          {"concept":"Can I use the AC","polite":{"jp":"エアコンをつけてもよろしいですか？","rd":"Eakon o tsukete mo yoroshii desu ka?","en":"May I turn on the air conditioning?"},"casual":{"jp":"エアコンつけていい？","rd":"Eakon tsukete ii?","en":"Can I put the AC on?"},"note":"〜ていい? is the casual permission frame. 〜てもよろしいですか is very polite.","badges":[]},
          {"concept":"Take out the trash","polite":{"jp":"ゴミを出してください。","rd":"Gomi o dashite kudasai.","en":"Please take out the rubbish."},"casual":{"jp":"ゴミ出して。","rd":"Gomi dashite.","en":"Take out the trash."},"note":"ゴミの日 (gomi no hi) = garbage day. Japan has strict sorting rules.","badges":[]},
          {"concept":"The bath is ready","single":True,"polite":{"jp":"お風呂が沸きました。","rd":"Ofuro ga wakimashita.","en":"The bath is ready."},"note":"沸く = to heat up/boil. A set household announcement. Always said warmly.","badges":["cultural"]},
          {"concept":"Bring in the laundry","polite":{"jp":"洗濯物を取り込んでください。","rd":"Sentakumono o torikomonde kudasai.","en":"Please bring in the laundry."},"casual":{"jp":"洗濯物、取り込んで。","rd":"Sentakumono, torikomonde.","en":"Bring the laundry in."},"note":"取り込む = to bring inside. Said when rain is approaching.","badges":[]},
          {"concept":"Don't forget your key","polite":{"jp":"鍵をお忘れなく。","rd":"Kagi o owasure naku.","en":"Please don't forget your key."},"casual":{"jp":"鍵、忘れずに。","rd":"Kagi, wasurezu ni.","en":"Don't forget your key."},"note":"忘れずに = without forgetting. A gentle reminder.","badges":[]},
          {"concept":"Did you lock up","polite":{"jp":"戸締まりはよろしいですか？","rd":"Tojimari wa yoroshii desu ka?","en":"Have you locked up properly?"},"casual":{"jp":"戸締まりした？","rd":"Tojimari shita?","en":"Did you lock up?"},"note":"戸締まり = locking all doors and windows. Essential before trips.","badges":[]},
          {"concept":"Tidy up","polite":{"jp":"片付けていただけますか？","rd":"Katazukete itadakemasu ka?","en":"Would you mind tidying up?"},"casual":{"jp":"片付けて。","rd":"Katazukete.","en":"Tidy up."},"note":"片付ける = to put away/tidy. Very common instruction to children.","badges":[]},
          {"concept":"Vacuum","polite":{"jp":"掃除機をかけてください。","rd":"Sōjiki o kakete kudasai.","en":"Please run the vacuum."},"casual":{"jp":"掃除機かけて。","rd":"Sōjiki kakete.","en":"Vacuum, please."},"note":"掃除機 = vacuum cleaner. かける = to apply/run.","badges":[]},
        ]
      },
      {
        "title": "Evening & Night",
        "pairs": [
          {"concept":"Good night","polite":{"jp":"おやすみなさい。","rd":"Oyasumi nasai.","en":"Good night."},"casual":{"jp":"おやすみ。","rd":"Oyasumi.","en":"Night!"},"note":"Drop なさい with close family. Both are warm and common.","badges":["key"]},
          {"concept":"I'm exhausted","polite":{"jp":"大変疲れました。","rd":"Taihen tsukaremashita.","en":"I'm very tired."},"casual":{"jp":"疲れた〜。","rd":"Tsukareta~.","en":"I'm wiped out."},"note":"The tilde on casual shows a drawn-out sound. うちに帰ってから言う典型的なセリフ.","badges":[]},
          {"concept":"Today was tough","polite":{"jp":"今日は大変な一日でした。","rd":"Kyō wa taihen na ichinichi deshita.","en":"Today was a very hard day."},"casual":{"jp":"今日しんどかった。","rd":"Kyō shindo katta.","en":"Today was rough."},"note":"しんどい = exhausting/tough. Kansai dialect, now used nationwide.","badges":[]},
          {"concept":"Did you take a bath","polite":{"jp":"お風呂はお済みですか？","rd":"Ofuro wa osumi desu ka?","en":"Have you taken your bath?"},"casual":{"jp":"お風呂入った？","rd":"Ofuro haitta?","en":"Did you shower?"},"note":"Evening routine check. Very common in Japanese households.","badges":[]},
          {"concept":"Early start tomorrow","polite":{"jp":"明日は早いのでお休みください。","rd":"Ashita wa hayai no de oyasumi kudasai.","en":"We have an early start, please rest."},"casual":{"jp":"明日早いよ。","rd":"Ashita hayai yo.","en":"Early one tomorrow."},"note":"よ at the end adds a gentle assertion. A nudge to sleep.","badges":[]},
          {"concept":"I'm going to sleep","polite":{"jp":"先に休ませていただきます。","rd":"Saki ni yasumasete itadakimasu.","en":"I'll retire for the night."},"casual":{"jp":"もう寝る。","rd":"Mō neru.","en":"I'm off to bed."},"note":"The polite version is very formal — used in traditional households or with guests.","badges":[]},
        ]
      },
      {
        "title": "Health at Home",
        "pairs": [
          {"concept":"I feel unwell","polite":{"jp":"気分が優れません。","rd":"Kibun ga suguremasen.","en":"I'm not feeling well."},"casual":{"jp":"気分が悪い。","rd":"Kibun ga warui.","en":"I feel sick."},"note":"気分 = feeling/mood. 悪い = bad. General unwellness.","badges":["key"]},
          {"concept":"I have a headache","polite":{"jp":"頭が痛いのですが。","rd":"Atama ga itai no desu ga.","en":"I have a headache."},"casual":{"jp":"頭痛い。","rd":"Atama itai.","en":"My head hurts."},"note":"Body part + が + 痛い = body part hurts. Works for any part: お腹、のど、背中.","badges":["key"]},
          {"concept":"I might have a fever","polite":{"jp":"熱があるかもしれません。","rd":"Netsu ga aru kamo shiremasen.","en":"I may have a fever."},"casual":{"jp":"熱あるかも。","rd":"Netsu aru kamo.","en":"I think I have a fever."},"note":"かも(しれない) = maybe/might. 熱を測る = to take temperature.","badges":[]},
          {"concept":"I'm hungry","polite":{"jp":"お腹が空いてまいりました。","rd":"Onaka ga suite mairimashita.","en":"I've become rather hungry."},"casual":{"jp":"お腹空いた。","rd":"Onaka suita.","en":"I'm hungry."},"note":"The polite version is almost comically formal — rarely used. Casual is standard.","badges":["key"]},
          {"concept":"I'm thirsty","polite":{"jp":"喉が渇いております。","rd":"Nodo ga kawaite orimasu.","en":"I am rather thirsty."},"casual":{"jp":"喉渇いた。","rd":"Nodo kawaita.","en":"I'm thirsty."},"note":"喉 = throat. 渇く = to be parched. Same pattern as hunger.","badges":[]},
          {"concept":"Where is the medicine","polite":{"jp":"お薬はどちらにありますか？","rd":"Okusuri wa dochira ni arimasu ka?","en":"Where might the medicine be?"},"casual":{"jp":"薬どこ？","rd":"Kusuri doko?","en":"Where's the medicine?"},"note":"Quick household question, usually casual. Polite if asking a guest or elder.","badges":[]},
        ]
      },
      {
        "title": "Key Social Phrases",
        "pairs": [
          {"concept":"Thank you","polite":{"jp":"ありがとうございます。","rd":"Arigatō gozaimasu.","en":"Thank you very much."},"casual":{"jp":"ありがとう。","rd":"Arigatō.","en":"Thanks!"},"note":"Universal. Drop gozaimasu with friends. どうもありがとう = extra warm casual.","badges":["key"]},
          {"concept":"Excuse me / Sorry","polite":{"jp":"申し訳ございません。","rd":"Mōshiwake gozaimasen.","en":"I'm terribly sorry."},"casual":{"jp":"すみません。","rd":"Sumimasen.","en":"Sorry / Excuse me."},"note":"すみません is itself already polite. 申し訳ない is deeper apology or business use.","badges":["key"]},
          {"concept":"You're welcome","polite":{"jp":"どういたしまして。","rd":"Dō itashimashite.","en":"You're welcome."},"casual":{"jp":"いえいえ。","rd":"Ie ie.","en":"Not at all!"},"note":"いえいえ dismisses the thanks warmly. 全然 (zenzen) = no worries, very casual.","badges":[]},
          {"concept":"Please treat me well","single":True,"polite":{"jp":"よろしくお願いします。","rd":"Yoroshiku onegaishimasu.","en":"Please treat me well / I'm counting on you."},"note":"No real English equivalent and no casual alternative — even between friends this phrase stays as-is, just shortened to よろしく.","badges":["key"]},
          {"concept":"Long time no see","polite":{"jp":"お久しぶりです。","rd":"Ohisashiburi desu.","en":"It's been a long time."},"casual":{"jp":"久しぶり！","rd":"Hisashiburi!","en":"Long time no see!"},"note":"Used after a separation of weeks or more, not as a daily greeting.","badges":["social"]},
          {"concept":"Sorry to intrude","single":True,"polite":{"jp":"お邪魔します。","rd":"Ojama shimasu.","en":"Sorry to intrude / May I come in?"},"note":"Said every time you enter someone's home. A set expression — always polite, no casual form.","badges":["cultural","key"]},
          {"concept":"Take care","polite":{"jp":"お気をつけていってらっしゃい。","rd":"Okiwotsukete itte rasshai.","en":"Please take care on your way."},"casual":{"jp":"気をつけてね。","rd":"Ki o tsukete ne.","en":"Take care!"},"note":"Said when someone leaves for a journey or in bad weather. ね softens the casual form.","badges":[]},
          {"concept":"Keep in touch","polite":{"jp":"またご連絡ください。","rd":"Mata go-renraku kudasai.","en":"Please do keep in touch."},"casual":{"jp":"また連絡して。","rd":"Mata renraku shite.","en":"Keep in touch!"},"note":"連絡 = contact. 連絡するね = I'll message you (making a promise).","badges":[]},
        ]
      },
    ]
  },
  {
    "id": "transport",
    "icon": "ti-train",
    "label": "Transport",
    "count_label": "Taxi, bus, train, airport",
    "sections": [
      {
        "title": "Taxi",
        "pairs": [
          {"concept":"Take me here","polite":{"jp":"こちらまでお願いできますか？","rd":"Kochira made onegai dekimasu ka?","en":"Could you take me here?"},"casual":{"jp":"ここまでお願いします。","rd":"Koko made onegaishimasu.","en":"Here, please."},"note":"Show the address on your phone. Most natural taxi opener.","badges":["key"]},
          {"concept":"Drop me off here","polite":{"jp":"こちらで降ろしていただけますか？","rd":"Kochira de oroshite itadakemasu ka?","en":"Could you drop me off here?"},"casual":{"jp":"ここで降ろしてください。","rd":"Koko de oroshite kudasai.","en":"Stop here please."},"note":"Said when you spot your destination.","badges":[]},
          {"concept":"Go straight","polite":{"jp":"まっすぐ進んでいただけますか？","rd":"Massugu susunde itadakemasu ka?","en":"Could you go straight ahead?"},"casual":{"jp":"まっすぐ行ってください。","rd":"Massugu itte kudasai.","en":"Straight ahead please."},"note":"まっすぐ = straight ahead.","badges":[]},
          {"concept":"Turn left / right","polite":{"jp":"左 / 右にお曲がりください。","rd":"Hidari / Migi ni omagari kudasai.","en":"Please turn left / right."},"casual":{"jp":"左 / 右に曲がってください。","rd":"Hidari / Migi ni magatte kudasai.","en":"Turn left / right."},"note":"Hidari 左 = Left. Migi 右 = Right. Core direction words.","badges":["key"]},
          {"concept":"I'm in a hurry","polite":{"jp":"急いでおりまして。","rd":"Isoide orimashite.","en":"I'm in rather a hurry."},"casual":{"jp":"急いでいます。","rd":"Isoide imasu.","en":"I'm in a hurry."},"note":"Politely signals you need speed without being rude to the driver.","badges":[]},
          {"concept":"Can I pay by card","polite":{"jp":"カードでのお支払いは可能ですか？","rd":"Kādo de no oshiharai wa kanō desu ka?","en":"Is card payment possible?"},"casual":{"jp":"カードで払えますか？","rd":"Kādo de haraemasu ka?","en":"Can I pay by card?"},"note":"Most taxis now accept cards. Always worth checking.","badges":[]},
          {"concept":"Receipt please","polite":{"jp":"領収書をいただけますか？","rd":"Ryōshūsho o itadakemasu ka?","en":"Could I have a receipt?"},"casual":{"jp":"領収書をください。","rd":"Ryōshūsho o kudasai.","en":"Receipt please."},"note":"Important for business expenses.","badges":[]},
        ]
      },
      {
        "title": "Bus",
        "pairs": [
          {"concept":"Where is the bus stop","polite":{"jp":"バス停はどちらでしょうか？","rd":"Basu tei wa dochira deshō ka?","en":"Where might the bus stop be?"},"casual":{"jp":"バス停はどこですか？","rd":"Basu tei wa doko desu ka?","en":"Where's the bus stop?"},"note":"バス停 = bus stop. どちら is more polite than どこ.","badges":[]},
          {"concept":"Which bus goes to X","polite":{"jp":"〜行きのバスはどちらでしょうか？","rd":"...yuki no basu wa dochira deshō ka?","en":"Which bus would go to [destination]?"},"casual":{"jp":"〜行きのバスはどれですか？","rd":"...yuki no basu wa dore desu ka?","en":"Which bus goes to [place]?"},"note":"Replace 〜 with your destination. e.g. 駅行き = bound for the station.","badges":["key"]},
          {"concept":"Does this bus stop at X","polite":{"jp":"このバスは〜に停車しますか？","rd":"Kono basu wa ... ni teisha shimasu ka?","en":"Does this bus stop at [place]?"},"casual":{"jp":"このバス、〜に止まりますか？","rd":"Kono basu, ... ni tomarimasu ka?","en":"Does this stop at [place]?"},"note":"止まる = to stop. Confirm before sitting down.","badges":[]},
          {"concept":"Tell me when we arrive","polite":{"jp":"〜に着きましたら教えていただけますか？","rd":"... ni tsukimashitara oshiete itadakemasu ka?","en":"Could you let me know when we reach [place]?"},"casual":{"jp":"〜に着いたら教えてください。","rd":"... ni tsuitara oshiete kudasai.","en":"Tell me when we get to [place]."},"note":"Ask the driver or a kind fellow passenger.","badges":[]},
          {"concept":"What time is the last bus","polite":{"jp":"終バスは何時でしょうか？","rd":"Shū basu wa nanji deshō ka?","en":"What time is the last bus?"},"casual":{"jp":"終バスは何時ですか？","rd":"Shū basu wa nanji desu ka?","en":"When's the last bus?"},"note":"終バス = last bus of the day. Critical for night outings.","badges":["key"]},
        ]
      },
      {
        "title": "Train & Metro",
        "pairs": [
          {"concept":"One ticket to X","polite":{"jp":"〜駅まで一枚お願いできますか？","rd":"... eki made ichimai onegai dekimasu ka?","en":"One ticket to [station], please."},"casual":{"jp":"〜駅まで一枚ください。","rd":"... eki made ichimai kudasai.","en":"One to [station]."},"note":"At ticket machines or counters. 一枚 = one flat item.","badges":["key"]},
          {"concept":"Which platform","polite":{"jp":"何番線でしょうか？","rd":"Nanbansen deshō ka?","en":"Which platform would it be?"},"casual":{"jp":"どのホームですか？","rd":"Dono hōmu desu ka?","en":"Which platform?"},"note":"ホーム = platform. 番線 = numbered track.","badges":[]},
          {"concept":"Is there a transfer","polite":{"jp":"乗り換えはございますか？","rd":"Norikae wa gozaimasu ka?","en":"Is there a connection?"},"casual":{"jp":"乗り換えありますか？","rd":"Norikae arimasu ka?","en":"Do I need to transfer?"},"note":"乗り換え = train transfer. ございます is the very polite form of あります.","badges":[]},
          {"concept":"Last train","polite":{"jp":"終電は何時でしょうか？","rd":"Shūden wa nanji deshō ka?","en":"What time is the last train?"},"casual":{"jp":"終電何時？","rd":"Shūden nanji?","en":"When's the last train?"},"note":"終電 = last train. Critical to know on nights out.","badges":["key"]},
          {"concept":"Is this seat taken","polite":{"jp":"こちらの席はよろしいでしょうか？","rd":"Kochira no seki wa yoroshii deshō ka?","en":"Is this seat available?"},"casual":{"jp":"この席、空いていますか？","rd":"Kono seki, aite imasu ka?","en":"Is this seat free?"},"note":"空く = to become empty/free.","badges":[]},
          {"concept":"Coin lockers","polite":{"jp":"コインロッカーはどちらでしょうか？","rd":"Koin rokkā wa dochira deshō ka?","en":"Where might the coin lockers be?"},"casual":{"jp":"コインロッカーはどこですか？","rd":"Koin rokkā wa doko desu ka?","en":"Where are the coin lockers?"},"note":"At most large stations. Great for day trips with luggage.","badges":[]},
        ]
      },
      {
        "title": "Airport",
        "pairs": [
          {"concept":"Take me to the airport","polite":{"jp":"空港までお願いできますか？","rd":"Kūkō made onegai dekimasu ka?","en":"Could you take me to the airport?"},"casual":{"jp":"空港まで行きたいのですが。","rd":"Kūkō made ikitai no desu ga.","en":"I need to get to the airport."},"note":"〜のですが = polite opener inviting help.","badges":[]},
          {"concept":"Where is check-in","polite":{"jp":"チェックインカウンターはどちらでしょうか？","rd":"Chekkuin kauntā wa dochira deshō ka?","en":"Where is the check-in counter?"},"casual":{"jp":"チェックインはどこですか？","rd":"Chekkuin wa doko desu ka?","en":"Where's check-in?"},"note":"At the airport entrance or information desk.","badges":[]},
          {"concept":"Where is the gate","polite":{"jp":"搭乗口はどちらでしょうか？","rd":"Tōjōguchi wa dochira deshō ka?","en":"Where is the boarding gate?"},"casual":{"jp":"搭乗口はどこですか？","rd":"Tōjōguchi wa doko desu ka?","en":"Where's the gate?"},"note":"搭乗口 = boarding gate. Check your boarding pass for the gate number.","badges":[]},
          {"concept":"The flight is delayed","single":True,"polite":{"jp":"フライトが遅延しております。","rd":"Furaito ga chien shite orimasu.","en":"The flight is delayed."},"note":"This is an announcement you hear from staff. 遅延 is the formal word; 遅れている is casual but both register the same in context.","badges":["key"]},
          {"concept":"Anything to declare","single":True,"polite":{"jp":"申告するものはございますか？","rd":"Shinkoku suru mono wa gozaimasu ka?","en":"Do you have anything to declare?"},"note":"Customs staff say this to you. Answer: ありません (nothing). A set phrase — always formal.","badges":["key"]},
        ]
      },
      {
        "title": "Directions",
        "pairs": [
          {"concept":"Where is X","polite":{"jp":"〜はどちらでしょうか？","rd":"... wa dochira deshō ka?","en":"Where might [place] be?"},"casual":{"jp":"〜はどこですか？","rd":"... wa doko desu ka?","en":"Where is [place]?"},"note":"Always open with すみません. どちら is more polite than どこ.","badges":["key"]},
          {"concept":"How far on foot","polite":{"jp":"徒歩でどのくらいかかりますでしょうか？","rd":"Toho de dono kurai kakarimasu deshō ka?","en":"How long would it take on foot?"},"casual":{"jp":"歩いてどのくらいですか？","rd":"Aruite dono kurai desu ka?","en":"How far is it walking?"},"note":"どのくらい = how much/how long.","badges":[]},
          {"concept":"Could you draw a map","polite":{"jp":"地図を描いていただけますか？","rd":"Chizu o kaite itadakemasu ka?","en":"Could you draw me a map?"},"casual":{"jp":"地図を描いてもらえますか？","rd":"Chizu o kaite moraemasu ka?","en":"Could you sketch the way?"},"note":"Most Japanese people are happy to draw directions. Very effective.","badges":[]},
        ]
      },
    ]
  },
  {
    "id": "food",
    "icon": "ti-tools-kitchen-2",
    "label": "Food & Dining",
    "count_label": "Ordering, allergies, paying",
    "sections": [
      {
        "title": "Entering & Seating",
        "pairs": [
          {"concept":"How many in your party","single":True,"polite":{"jp":"何名様でしょうか？","rd":"Nannmei-sama deshō ka?","en":"How many in your party? (Staff asks you)"},"note":"Know this so you can answer naturally. Staff always say this on arrival.","badges":["key"]},
          {"concept":"Two people","polite":{"jp":"二名でお願いします。","rd":"Nimei de onegaishimasu.","en":"Two of us, please."},"casual":{"jp":"二人です。","rd":"Futari desu.","en":"Just the two of us."},"note":"三人 (sannin) = 3. 四人 (yonin) = 4. Use 名 (mei) in polite, 人 (nin/ri) casual.","badges":["key"]},
          {"concept":"Just me","polite":{"jp":"一名でお願いします。","rd":"Ichimei de onegaishimasu.","en":"Just one, please."},"casual":{"jp":"一人です。","rd":"Hitori desu.","en":"Just me."},"note":"Solo dining (一人飯) is completely normal and accepted in Japan.","badges":[]},
          {"concept":"Non-smoking please","polite":{"jp":"禁煙席をお願いできますか？","rd":"Kin'en-seki o onegai dekimasu ka?","en":"Could we have a non-smoking table?"},"casual":{"jp":"禁煙席をお願いします。","rd":"Kin'en-seki o onegaishimasu.","en":"Non-smoking please."},"note":"禁煙 = no smoking. 喫煙 (kitsuen) = smoking section.","badges":[]},
          {"concept":"I have a reservation","polite":{"jp":"〜という名前で予約しております。","rd":"... to iu namae de yoyaku shite orimasu.","en":"I have a reservation under the name [name]."},"casual":{"jp":"〜で予約しています。","rd":"... de yoyaku shite imasu.","en":"Reservation for [name]."},"note":"予約 = reservation. Insert your name before で.","badges":[]},
        ]
      },
      {
        "title": "Ordering",
        "pairs": [
          {"concept":"Calling the server","single":True,"polite":{"jp":"すみません！","rd":"Sumimasen!","en":"Excuse me! (to call a server)"},"note":"The universal way to get attention. Raise your hand slightly. すみません works everywhere — no need to shout.","badges":["key"]},
          {"concept":"Can we order","polite":{"jp":"注文をお願いできますか？","rd":"Chūmon o onegai dekimasu ka?","en":"Could we order please?"},"casual":{"jp":"注文してもいいですか？","rd":"Chūmon shite mo ii desu ka?","en":"Can we order now?"},"note":"Signal you're ready. Staff in busy restaurants may come to you first.","badges":[]},
          {"concept":"This one please","polite":{"jp":"こちらをお願いします。","rd":"Kochira o onegaishimasu.","en":"This one, please."},"casual":{"jp":"これをください。","rd":"Kore o kudasai.","en":"I'll have this."},"note":"Point at the menu. More natural than reading the dish name aloud.","badges":["key"]},
          {"concept":"What do you recommend","polite":{"jp":"おすすめをお聞きしてもよろしいですか？","rd":"Osusume o okiki shite mo yoroshii desu ka?","en":"May I ask for your recommendation?"},"casual":{"jp":"おすすめは何ですか？","rd":"Osusume wa nan desu ka?","en":"What do you recommend?"},"note":"おすすめ = recommendation. Locals love being asked this.","badges":[]},
          {"concept":"Give us more time","polite":{"jp":"もう少しお時間をいただけますか？","rd":"Mō sukoshi ojikan o itadakemasu ka?","en":"Could we have a little more time?"},"casual":{"jp":"もう少し時間をください。","rd":"Mō sukoshi jikan o kudasai.","en":"Give us a moment."},"note":"When you haven't decided yet.","badges":[]},
        ]
      },
      {
        "title": "Dietary & Allergies",
        "pairs": [
          {"concept":"I have an allergy","polite":{"jp":"〜アレルギーがございまして。","rd":"... arerugī ga gozaimashite.","en":"I have a [ingredient] allergy."},"casual":{"jp":"〜アレルギーがあります。","rd":"... arerugī ga arimasu.","en":"I'm allergic to [ingredient]."},"note":"Insert: ナッツ (nuts), 卵 (tamago/egg), 乳 (nyū/dairy), えび (shrimp), 小麦 (komugi/wheat).","badges":["key","urgent"]},
          {"concept":"Does it contain X","polite":{"jp":"〜は含まれておりますか？","rd":"... wa fukumarete orimasu ka?","en":"Does it contain [ingredient]?"},"casual":{"jp":"〜は入っていますか？","rd":"... wa haitte imasu ka?","en":"Is there [ingredient] in this?"},"note":"Critical for allergy checking. 入る = to be contained in.","badges":["key"]},
          {"concept":"I can't eat meat","polite":{"jp":"お肉類はいただけないのですが。","rd":"Oniku rui wa itadakenai no desu ga.","en":"I'm unable to eat meat."},"casual":{"jp":"お肉は食べられません。","rd":"Oniku wa taberaremasen.","en":"I can't eat meat."},"note":"〜は食べられません = I cannot eat 〜. Adapt to any food.","badges":[]},
          {"concept":"Is it spicy","polite":{"jp":"辛くないものはございますか？","rd":"Karakunai mono wa gozaimasu ka?","en":"Is there anything not spicy?"},"casual":{"jp":"辛くないものはありますか？","rd":"Karakunai mono wa arimasu ka?","en":"Is there something mild?"},"note":"辛い (karai) = spicy. 辛くない = not spicy.","badges":[]},
          {"concept":"Is it halal","polite":{"jp":"ハラール対応はされていますか？","rd":"Harāru taiō wa sarete imasu ka?","en":"Do you have halal options?"},"casual":{"jp":"ハラールですか？","rd":"Harāru desu ka?","en":"Is it halal?"},"note":"Halal-certified restaurants are increasing across Japan.","badges":[]},
        ]
      },
      {
        "title": "During the Meal",
        "pairs": [
          {"concept":"Before eating","single":True,"polite":{"jp":"いただきます。","rd":"Itadakimasu.","en":"Let's eat! (said before every meal)"},"note":"A set expression of gratitude before eating. No English equivalent and no casual version. Always said.","badges":["key","cultural"]},
          {"concept":"Delicious","polite":{"jp":"大変美味しゅうございます。","rd":"Taihen oishū gozaimasu.","en":"This is wonderfully delicious."},"casual":{"jp":"おいしい！","rd":"Oishii!","en":"Delicious!"},"note":"The polite form is extremely formal. うまい (umai) is casual/masculine. おいしい is the everyday standard.","badges":[]},
          {"concept":"Water please","polite":{"jp":"お水をいただけますか？","rd":"Omizu o itadakemasu ka?","en":"Could I have some water?"},"casual":{"jp":"お水をください。","rd":"Omizu o kudasai.","en":"Water please."},"note":"Water is free at most Japanese restaurants.","badges":[]},
          {"concept":"Refill please","polite":{"jp":"おかわりをいただけますか？","rd":"Okawari o itadakemasu ka?","en":"Could I have a refill?"},"casual":{"jp":"おかわりをください。","rd":"Okawari o kudasai.","en":"Another one please."},"note":"おかわり = second helping or refill. Works for rice, drinks, soup.","badges":[]},
          {"concept":"I dropped my chopsticks","polite":{"jp":"お箸を落としてしまいました。","rd":"Ohashi o otoshite shimaimashita.","en":"I'm afraid I've dropped my chopsticks."},"casual":{"jp":"お箸、落としました。","rd":"Ohashi, otoshimashita.","en":"I dropped my chopsticks."},"note":"落とす = to drop. 〜てしまう adds regret. A new pair will be brought.","badges":[]},
          {"concept":"It's too spicy","polite":{"jp":"少々辛すぎるようでして。","rd":"Shōshō karasugiru yō deshite.","en":"It's a little on the spicy side."},"casual":{"jp":"辛すぎます。","rd":"Karasugimasu.","en":"It's too spicy."},"note":"〜すぎる = too [adj]. 甘すぎる = too sweet. 塩辛すぎる = too salty.","badges":[]},
          {"concept":"Could I get a fork","polite":{"jp":"フォークをいただけますか？","rd":"Fōku o itadakemasu ka?","en":"Could I have a fork?"},"casual":{"jp":"フォークをもらえますか？","rd":"Fōku o moraemasu ka?","en":"Can I get a fork?"},"note":"No shame in asking. Most restaurants have them for visitors.","badges":[]},
        ]
      },
      {
        "title": "Paying & Leaving",
        "pairs": [
          {"concept":"The bill please","polite":{"jp":"お会計をお願いできますか？","rd":"Okaikei o onegai dekimasu ka?","en":"Could we have the bill?"},"casual":{"jp":"お会計お願いします。","rd":"Okaikei onegaishimasu.","en":"Bill please."},"note":"Most natural way to ask for the bill in Japan.","badges":["key"]},
          {"concept":"After eating","single":True,"polite":{"jp":"ごちそうさまでした。","rd":"Gochisōsama deshita.","en":"Thank you for the meal. (said when leaving)"},"note":"Said to staff on the way out. Always appreciated. A set expression — no casual alternative.","badges":["key","cultural"]},
          {"concept":"Can we pay separately","polite":{"jp":"別々でお支払いできますか？","rd":"Betsubetsu de oshiharai dekimasu ka?","en":"Could we pay separately?"},"casual":{"jp":"別々に払えますか？","rd":"Betsubetsu ni haraemasu ka?","en":"Can we split it?"},"note":"別々 = separately. Some smaller restaurants prefer not to split.","badges":[]},
          {"concept":"Let's split evenly","polite":{"jp":"割り勘にさせていただきます。","rd":"Warikan ni sasete itadakimasu.","en":"We'll go Dutch, if you don't mind."},"casual":{"jp":"割り勘にしよう。","rd":"Warikan ni shiyō.","en":"Let's split it."},"note":"割り勘 = Dutch treat/splitting evenly. Very common among peers.","badges":["social"]},
          {"concept":"Can I use a card","polite":{"jp":"クレジットカードはご利用いただけますか？","rd":"Kurejitto kādo wa goriyō itadakemasu ka?","en":"Is credit card payment accepted?"},"casual":{"jp":"カードで払えますか？","rd":"Kādo de haraemasu ka?","en":"Can I pay by card?"},"note":"現金のみ (genkin nomi) = cash only. Always worth asking.","badges":[]},
        ]
      },
      {
        "title": "Konbini & Takeout",
        "pairs": [
          {"concept":"Please heat it","polite":{"jp":"温めていただけますか？","rd":"Atatamete itadakemasu ka?","en":"Could you heat this?"},"casual":{"jp":"温めてください。","rd":"Atatamete kudasai.","en":"Please heat it."},"note":"For bento, onigiri, or packaged food at the konbini counter.","badges":["key"]},
          {"concept":"No bag needed","polite":{"jp":"袋はお断りします。","rd":"Fukuro wa okotowari shimasu.","en":"I'll decline a bag."},"casual":{"jp":"袋はいりません。","rd":"Fukuro wa irimasen.","en":"No bag thanks."},"note":"袋 = bag. Eco-conscious. irimasen = don't need.","badges":[]},
          {"concept":"Do you have a points card","single":True,"polite":{"jp":"ポイントカードはお持ちですか？","rd":"Pointo kādo wa omochi desu ka?","en":"Do you have a points card? (Staff asks you)"},"note":"Staff will always ask this. Answer: ありません or はい、あります。 A set retail exchange.","badges":["key","cultural"]},
          {"concept":"Takeout please","polite":{"jp":"お持ち帰りでお願いします。","rd":"Omochikaeri de onegaishimasu.","en":"For takeout, please."},"casual":{"jp":"テイクアウトでお願いします。","rd":"Teikuauto de onegaishimasu.","en":"Takeout please."},"note":"お持ち帰り is the Japanese word. テイクアウト is the loanword version. Both work.","badges":[]},
        ]
      },
    ]
  },
  {
    "id": "work",
    "icon": "ti-briefcase",
    "label": "Work",
    "count_label": "Office, meetings, email",
    "sections": [
      {
        "title": "Office Greetings",
        "pairs": [
          {"concept":"Good morning at work","single":True,"polite":{"jp":"おはようございます。","rd":"Ohayō gozaimasu.","en":"Good morning. (used until noon at work)"},"note":"Used until midday in offices, even between strangers. Never say こんにちは to a colleague — always use お疲れ様です after noon.","badges":["key"]},
          {"concept":"Thanks for your effort","single":True,"polite":{"jp":"お疲れ様です。","rd":"Otsukaresama desu.","en":"Good work / Thanks for your effort."},"note":"The default workplace greeting at any time of day. Replace こんにちは entirely with this. No casual alternative — this is always used as-is.","badges":["key"]},
          {"concept":"Leaving before others","single":True,"polite":{"jp":"お先に失礼します。","rd":"Osaki ni shitsurei shimasu.","en":"I'll be leaving ahead of you. (said when leaving work first)"},"note":"Essential office manners. Said to everyone as you leave. No casual equivalent in a work context.","badges":["key","cultural"]},
          {"concept":"Excuse me / goodbye","polite":{"jp":"失礼いたします。","rd":"Shitsurei itashimasu.","en":"Please excuse me."},"casual":{"jp":"失礼します。","rd":"Shitsurei shimasu.","en":"Excuse me."},"note":"Entering a room, ending a call, leaving a meeting. いたします is the humble version.","badges":[]},
          {"concept":"Please take care of this","polite":{"jp":"どうぞよろしくお願いいたします。","rd":"Dōzo yoroshiku onegai itashimasu.","en":"I humbly ask for your cooperation."},"casual":{"jp":"よろしくお願いします。","rd":"Yoroshiku onegaishimasu.","en":"I'm counting on you."},"note":"Starting projects, sending emails, making requests. Ubiquitous in Japanese workplaces.","badges":["key"]},
        ]
      },
      {
        "title": "Meetings",
        "pairs": [
          {"concept":"Let's start the meeting","polite":{"jp":"それでは会議を始めさせていただきます。","rd":"Sore dewa kaigi o hajimesasete itadakimasu.","en":"With your permission, let's begin the meeting."},"casual":{"jp":"では、始めましょう。","rd":"De wa, hajimemashō.","en":"Let's get started."},"note":"始める = to begin. 〜ましょう = let's. The polite version is very common in formal meetings.","badges":[]},
          {"concept":"You're right","polite":{"jp":"おっしゃる通りでございます。","rd":"Ossharu tōri de gozaimasu.","en":"You are absolutely right."},"casual":{"jp":"おっしゃる通りです。","rd":"Ossharu tōri desu.","en":"Exactly right."},"note":"おっしゃる = honorific for 言う (to say). Strong agreement. Never use 言う about a superior.","badges":[]},
          {"concept":"Let me confirm","polite":{"jp":"確認させていただけますか？","rd":"Kakunin sasete itadakemasu ka?","en":"Would you allow me to confirm that?"},"casual":{"jp":"確認させてください。","rd":"Kakunin sasete kudasai.","en":"Let me check on that."},"note":"Buys time or signals you'll verify before answering.","badges":[]},
          {"concept":"That concludes my presentation","polite":{"jp":"以上でご説明を終わらせていただきます。","rd":"Ijō de go-setsumei o owarasete itadakimasu.","en":"That concludes my presentation."},"casual":{"jp":"以上です。","rd":"Ijō desu.","en":"That's all from me."},"note":"Clean way to end a presentation or status update.","badges":[]},
          {"concept":"Understood","polite":{"jp":"承知いたしました。","rd":"Shōchi itashimashita.","en":"I fully understand."},"casual":{"jp":"承知しました。","rd":"Shōchi shimashita.","en":"Understood."},"note":"More formal than わかりました in business. Use this with clients and seniors.","badges":["key"]},
        ]
      },
      {
        "title": "Phone & Email",
        "pairs": [
          {"concept":"Email opener","single":True,"polite":{"jp":"お世話になっております。","rd":"Osewa ni natte orimasu.","en":"Thank you for your continued support. (opens every business email)"},"note":"Opens nearly every business email and phone call in Japan. Mandatory. No casual equivalent in professional writing.","badges":["key","cultural"]},
          {"concept":"Self-introduction on phone","polite":{"jp":"〜会社の〜と申します。","rd":"... kaisha no ... to mōshimasu.","en":"This is [name] from [company]."},"casual":{"jp":"〜会社の〜です。","rd":"... kaisha no ... desu.","en":"It's [name] from [company]."},"note":"申す = humble form of 言う. Standard phone introduction.","badges":["key"]},
          {"concept":"Is [person] available","polite":{"jp":"〜様はいらっしゃいますでしょうか？","rd":"... sama wa irasshaimasu deshō ka?","en":"Is [person] available?"},"casual":{"jp":"〜さんはいらっしゃいますか？","rd":"... san wa irasshaimasu ka?","en":"Is [person] there?"},"note":"いらっしゃる = honorific for いる (to be present). Always use honorific for the other company's staff.","badges":[]},
          {"concept":"Thank you for your reply","polite":{"jp":"ご返信いただきありがとうございます。","rd":"Go-henshin itadaki arigatō gozaimasu.","en":"Thank you for your reply."},"casual":{"jp":"ご返信ありがとうございます。","rd":"Go-henshin arigatō gozaimasu.","en":"Thanks for getting back to me."},"note":"Opens a response email. Very standard opener.","badges":[]},
        ]
      },
      {
        "title": "Requests & Deadlines",
        "pairs": [
          {"concept":"When do you need it","polite":{"jp":"いつまでにご入用でしょうか？","rd":"Itsu made ni go-nyūyō deshō ka?","en":"By when would you need it?"},"casual":{"jp":"いつまでに必要ですか？","rd":"Itsu made ni hitsuyō desu ka?","en":"When do you need it by?"},"note":"いつまで = by when. 必要 = necessary/needed.","badges":[]},
          {"concept":"I'll send it by X","polite":{"jp":"〜までにお送りいたします。","rd":"... made ni ooksuri itashimasu.","en":"I shall send it by [date]."},"casual":{"jp":"〜までにお送りします。","rd":"... made ni ooksuri shimasu.","en":"I'll get it to you by [date]."},"note":"Committing to a deadline. Replace 〜 with the time/date.","badges":[]},
          {"concept":"This is urgent","polite":{"jp":"お急ぎでお願いできますでしょうか？","rd":"Oisogi de onegai dekimasu deshō ka?","en":"Could I ask you to prioritise this?"},"casual":{"jp":"急ぎでお願いします。","rd":"Isogi de onegaishimasu.","en":"This is urgent."},"note":"急ぎ = urgency/rush. The polite version softens the pressure significantly.","badges":[]},
          {"concept":"I'll contact you once confirmed","polite":{"jp":"確認が取れ次第、ご連絡いたします。","rd":"Kakunin ga tore shidai, go-renraku itashimasu.","en":"I shall contact you as soon as I've confirmed."},"casual":{"jp":"確認次第ご連絡します。","rd":"Kakunin shidai go-renraku shimasu.","en":"I'll let you know once I've checked."},"note":"〜次第 = as soon as 〜. Professional follow-up phrase.","badges":[]},
        ]
      },
    ]
  },
  {
    "id": "family",
    "icon": "ti-users",
    "label": "Family",
    "count_label": "Vocab, talking about family",
    "sections": [
      {
        "title": "The In-Group / Out-Group Rule",
        "pairs": [
          {"concept":"Uchi vs Soto rule","single":True,"polite":{"jp":"内 (うち) と 外 (そと)","rd":"Uchi to Soto","en":"In-group (your family) vs Out-group (others' family)"},"note":"Use humble words for your own family when speaking to outsiders (母 haha, 父 chichi). Use honorific words for other people's families (お母さん okāsan, お父さん otōsan). This is one of the most common learner mistakes.","badges":["key","cultural"]},
        ]
      },
      {
        "title": "Parents",
        "pairs": [
          {"concept":"Father","polite":{"jp":"お父さん","rd":"Otōsan","en":"Father (other's) / Dad (addressing your own)"},"casual":{"jp":"父 (ちち)","rd":"Chichi","en":"My father (when talking about him to others)"},"note":"Use 父 when telling someone about your father. Use お父さん when talking to or about someone else's father.","badges":["key"]},
          {"concept":"Mother","polite":{"jp":"お母さん","rd":"Okāsan","en":"Mother (other's) / Mum (addressing your own)"},"casual":{"jp":"母 (はは)","rd":"Haha","en":"My mother (when talking about her to others)"},"note":"Same pattern as father. 母 when referring to your own mother in conversation. お母さん for others.","badges":["key"]},
          {"concept":"Parents","polite":{"jp":"ご両親","rd":"Go-ryōshin","en":"Your / someone else's parents"},"casual":{"jp":"両親 (りょうしん)","rd":"Ryōshin","en":"My parents"},"note":"ご prefix adds respect. Always use ご両親 when asking about or referring to someone else's parents.","badges":[]},
        ]
      },
      {
        "title": "Siblings",
        "pairs": [
          {"concept":"Older brother","polite":{"jp":"お兄さん","rd":"Onīsan","en":"Older brother (other's) / Big bro (addressing your own)"},"casual":{"jp":"兄 (あに)","rd":"Ani","en":"My older brother"},"note":"Use 兄 when talking about your own older brother to someone else.","badges":[]},
          {"concept":"Younger brother","polite":{"jp":"弟さん","rd":"Otōto-san","en":"Younger brother (someone else's)"},"casual":{"jp":"弟 (おとうと)","rd":"Otōto","en":"My younger brother / Younger brother"},"note":"Add さん for other people's younger brothers. 弟 alone = your own.","badges":[]},
          {"concept":"Older sister","polite":{"jp":"お姉さん","rd":"Onēsan","en":"Older sister (other's) / Sis (addressing your own)"},"casual":{"jp":"姉 (あね)","rd":"Ane","en":"My older sister"},"note":"Use 姉 when talking about your own older sister to someone else.","badges":[]},
          {"concept":"Younger sister","polite":{"jp":"妹さん","rd":"Imōto-san","en":"Younger sister (someone else's)"},"casual":{"jp":"妹 (いもうと)","rd":"Imōto","en":"My younger sister"},"note":"Add さん for other people's younger sisters.","badges":[]},
        ]
      },
      {
        "title": "Spouse & Partner",
        "pairs": [
          {"concept":"Husband","polite":{"jp":"ご主人","rd":"Go-shujin","en":"Your / someone's husband"},"casual":{"jp":"夫 (おっと)","rd":"Otto","en":"My husband"},"note":"Use 夫 when talking about your own husband. ご主人 for others. 旦那 (danna) is a casual alternative.","badges":[]},
          {"concept":"Wife","polite":{"jp":"奥さん","rd":"Okusan","en":"Your / someone's wife"},"casual":{"jp":"妻 (つま)","rd":"Tsuma","en":"My wife"},"note":"Use 妻 when talking about your own wife. 奥さん for others.","badges":[]},
          {"concept":"Boyfriend / Girlfriend","polite":{"jp":"彼氏さん / 彼女さん","rd":"Kareshi-san / Kanojo-san","en":"Your boyfriend / girlfriend"},"casual":{"jp":"彼氏 / 彼女","rd":"Kareshi / Kanojo","en":"My boyfriend / girlfriend"},"note":"彼女 also means 'she/her' — context determines meaning. パートナー (pātonā) is a modern gender-neutral option.","badges":[]},
        ]
      },
      {
        "title": "Children & Grandparents",
        "pairs": [
          {"concept":"Son","polite":{"jp":"息子さん","rd":"Musuko-san","en":"Son (someone else's)"},"casual":{"jp":"息子 (むすこ)","rd":"Musuko","en":"My son"},"note":"Add さん for other people's sons.","badges":[]},
          {"concept":"Daughter","polite":{"jp":"娘さん","rd":"Musume-san","en":"Daughter (someone else's)"},"casual":{"jp":"娘 (むすめ)","rd":"Musume","en":"My daughter"},"note":"Add さん for other people's daughters.","badges":[]},
          {"concept":"Grandfather","polite":{"jp":"おじいさん","rd":"Ojīsan","en":"Grandfather (other's) / Grandpa (addressing your own)"},"casual":{"jp":"祖父 (そふ)","rd":"Sofu","en":"My grandfather"},"note":"Long vowel: おじいさん (grandfather) ≠ おじさん (uncle). The difference matters!","badges":["key"]},
          {"concept":"Grandmother","polite":{"jp":"おばあさん","rd":"Obāsan","en":"Grandmother (other's) / Grandma (addressing your own)"},"casual":{"jp":"祖母 (そぼ)","rd":"Sobo","en":"My grandmother"},"note":"Long vowel: おばあさん (grandmother) ≠ おばさん (aunt/middle-aged woman).","badges":["key"]},
        ]
      },
      {
        "title": "Talking About Family",
        "pairs": [
          {"concept":"How many in your family","polite":{"jp":"ご家族は何人いらっしゃいますか？","rd":"Go-kazoku wa nannin irasshaimasu ka?","en":"How many are in your family?"},"casual":{"jp":"家族は何人ですか？","rd":"Kazoku wa nannin desu ka?","en":"How many people in your family?"},"note":"家族 = family. 何人 = how many people. ご prefix = respectful.","badges":[]},
          {"concept":"Do you have siblings","polite":{"jp":"ご兄弟はいらっしゃいますか？","rd":"Go-kyōdai wa irasshaimasu ka?","en":"Do you have any siblings?"},"casual":{"jp":"兄弟はいますか？","rd":"Kyōdai wa imasu ka?","en":"Any siblings?"},"note":"One of the most common getting-to-know-you questions in Japan.","badges":[]},
          {"concept":"Are you married","polite":{"jp":"ご結婚はされていますか？","rd":"Go-kekkon wa sarete imasu ka?","en":"Are you married?"},"casual":{"jp":"結婚していますか？","rd":"Kekkon shite imasu ka?","en":"Are you married?"},"note":"結婚する = to get married. ～ています = current ongoing state.","badges":[]},
          {"concept":"Do you have children","polite":{"jp":"お子さんはいらっしゃいますか？","rd":"O-ko-san wa irasshaimasu ka?","en":"Do you have children?"},"casual":{"jp":"子どもはいますか？","rd":"Kodomo wa imasu ka?","en":"Do you have kids?"},"note":"いる is used for living things — people and animals. Not いない (don't have).","badges":[]},
          {"concept":"Where is your family home","polite":{"jp":"ご実家はどちらですか？","rd":"Go-jikka wa dochira desu ka?","en":"Where is your family home?"},"casual":{"jp":"実家はどこですか？","rd":"Jikka wa doko desu ka?","en":"Where's your hometown?"},"note":"実家 = parents' home / hometown. Very common question.","badges":[]},
          {"concept":"This is my mother","polite":{"jp":"こちらは私の母でございます。","rd":"Kochira wa watashi no haha de gozaimasu.","en":"Allow me to introduce my mother."},"casual":{"jp":"こちらは私の母です。","rd":"Kochira wa watashi no haha desu.","en":"This is my mother."},"note":"こちらは = this is (for introductions). Always use humble 母, not お母さん when introducing your own mother.","badges":["key"]},
        ]
      },
    ]
  },
  {
    "id": "shopping",
    "icon": "ti-shopping-bag",
    "label": "Shopping",
    "count_label": "Stores, pharmacy, emergencies",
    "sections": [
      {
        "title": "General Shopping",
        "pairs": [
          {"concept":"How much is it","polite":{"jp":"おいくらでしょうか？","rd":"Oikura deshō ka?","en":"How much might this be?"},"casual":{"jp":"いくらですか？","rd":"Ikura desu ka?","en":"How much?"},"note":"Universal price check. おいくら is the polite form of いくら.","badges":["key"]},
          {"concept":"Do you have X","polite":{"jp":"〜はございますか？","rd":"... wa gozaimasu ka?","en":"Do you carry [item]?"},"casual":{"jp":"〜はありますか？","rd":"... wa arimasu ka?","en":"Do you have [item]?"},"note":"ございます is the polite form of あります. Most useful shopping question.","badges":["key"]},
          {"concept":"Can I try this on","polite":{"jp":"試着させていただけますか？","rd":"Shichaku sasete itadakemasu ka?","en":"May I try this on?"},"casual":{"jp":"試着してもいいですか？","rd":"Shichaku shite mo ii desu ka?","en":"Can I try this on?"},"note":"試着 = fitting/trying on clothing.","badges":[]},
          {"concept":"Different size","polite":{"jp":"別のサイズはございますか？","rd":"Betsu no saizu wa gozaimasu ka?","en":"Do you have a different size?"},"casual":{"jp":"別のサイズはありますか？","rd":"Betsu no saizu wa arimasu ka?","en":"Any other sizes?"},"note":"別の = different/another. S / M / L / LL = XL in Japan.","badges":[]},
          {"concept":"Just looking","polite":{"jp":"拝見しているだけでございます。","rd":"Haiken shite iru dake de gozaimasu.","en":"I'm merely browsing."},"casual":{"jp":"見ているだけです。","rd":"Mite iru dake desu.","en":"Just looking, thanks."},"note":"Politely deflects overly attentive staff. The casual version is used almost universally.","badges":[]},
          {"concept":"I'll take this","polite":{"jp":"こちらをいただきます。","rd":"Kochira o itadakimasu.","en":"I'll take this one."},"casual":{"jp":"これをください。","rd":"Kore o kudasai.","en":"I'll take this."},"note":"いただきます here means 'I'll receive/take'. Simple direct purchase.","badges":[]},
          {"concept":"Tax-free","polite":{"jp":"免税のお手続きはできますか？","rd":"Menzei no otetsuzuki wa dekimasu ka?","en":"Could I process tax exemption?"},"casual":{"jp":"免税できますか？","rd":"Menzei dekimasu ka?","en":"Can I get tax-free?"},"note":"Show your passport. Available for visitors spending ¥5,000+.","badges":["key"]},
          {"concept":"Can I return this","polite":{"jp":"返品させていただけますか？","rd":"Henpin sasete itadakemasu ka?","en":"Could I return this?"},"casual":{"jp":"返品できますか？","rd":"Henpin dekimasu ka?","en":"Can I return this?"},"note":"返品 = return of goods. Policies vary by store.","badges":[]},
        ]
      },
      {
        "title": "Pharmacy",
        "pairs": [
          {"concept":"Cold medicine","polite":{"jp":"風邪薬をいただけますか？","rd":"Kaze gusuri o itadakemasu ka?","en":"Could I have cold medicine?"},"casual":{"jp":"風邪薬をください。","rd":"Kaze gusuri o kudasai.","en":"Cold medicine please."},"note":"風邪 = cold (illness). 薬 = medicine. ドラッグストア = drugstore.","badges":[]},
          {"concept":"Pain killers","polite":{"jp":"痛み止めはございますか？","rd":"Itamidome wa gozaimasu ka?","en":"Do you have pain relief?"},"casual":{"jp":"痛み止めはありますか？","rd":"Itamidome wa arimasu ka?","en":"Any pain killers?"},"note":"痛み止め = pain relief/analgesic.","badges":[]},
          {"concept":"Do I need a prescription","polite":{"jp":"処方箋は必要でしょうか？","rd":"Shohōsen wa hitsuyō deshō ka?","en":"Would a prescription be needed?"},"casual":{"jp":"処方箋が必要ですか？","rd":"Shohōsen ga hitsuyō desu ka?","en":"Do I need a prescription?"},"note":"処方箋 = prescription.","badges":[]},
        ]
      },
      {
        "title": "Emergencies",
        "pairs": [
          {"concept":"Help me","single":True,"polite":{"jp":"助けてください！","rd":"Tasukete kudasai!","en":"Help me!"},"note":"Most urgent help call. 助ける = to save/help. Emergency — always direct. Japan police: 110. Ambulance/Fire: 119.","badges":["urgent","key"]},
          {"concept":"Call an ambulance","single":True,"polite":{"jp":"救急車を呼んでください！","rd":"Kyūkyūsha o yonde kudasai!","en":"Please call an ambulance!"},"note":"救急車 = ambulance. Japan emergency: 119. A set urgent phrase.","badges":["urgent","key"]},
          {"concept":"Call the police","single":True,"polite":{"jp":"警察を呼んでください！","rd":"Keisatsu o yonde kudasai!","en":"Please call the police!"},"note":"警察 = police. Japan: 110. A set urgent phrase.","badges":["urgent","key"]},
          {"concept":"I'm lost","polite":{"jp":"道に迷ってしまいました。","rd":"Michi ni mayotte shimaimashita.","en":"I'm afraid I've gotten lost."},"casual":{"jp":"道に迷いました。","rd":"Michi ni mayoimashita.","en":"I'm lost."},"note":"迷う = to get lost/wander. 〜てしまう adds a sense of regret.","badges":["key"]},
          {"concept":"My X was stolen","polite":{"jp":"〜を盗まれてしまいました。","rd":"... o nusumarete shimaimashita.","en":"My [item] has been stolen."},"casual":{"jp":"〜を盗まれました。","rd":"... o nusumaremashita.","en":"My [item] was stolen."},"note":"Passive theft construction. 財布 (saifu) = wallet. パスポート = passport.","badges":["urgent"]},
          {"concept":"I lost my X","polite":{"jp":"〜をなくしてしまいました。","rd":"... o nakushite shimaimashita.","en":"I'm afraid I've lost my [item]."},"casual":{"jp":"〜をなくしました。","rd":"... o nakushimashita.","en":"I lost my [item]."},"note":"なくす = to lose. パスポートをなくしました = I lost my passport.","badges":["key"]},
        ]
      },
    ]
  },
  {
    "id": "home",
    "icon": "ti-door",
    "label": "Home & House",
    "count_label": "Rooms, furniture, household",
    "sections": [
      {
        "title": "Rooms",
        "pairs": [
          {"concept":"Living room","polite":{"jp":"居間 (いま)","rd":"Ima","en":"Living room (traditional)"},"casual":{"jp":"リビング","rd":"Ribingu","en":"Living room (modern)"},"note":"リビング is now more common in daily speech. 居間 appears in older homes and literature.","badges":[]},
          {"concept":"Kitchen","polite":{"jp":"台所 (だいどころ)","rd":"Daidokoro","en":"Kitchen (traditional word)"},"casual":{"jp":"キッチン","rd":"Kichin","en":"Kitchen (modern loanword)"},"note":"Both are widely used. 台所 sounds more traditional/homely.","badges":[]},
          {"concept":"Bedroom","single":True,"polite":{"jp":"寝室 (しんしつ)","rd":"Shinshitsu","en":"Bedroom"},"note":"寝 = sleep. 室 = room. No meaningful register split for room names.","badges":[]},
          {"concept":"Bathroom (bathing)","single":True,"polite":{"jp":"お風呂場 (おふろば)","rd":"Ofuroba","en":"Bathing room"},"note":"In Japan, the bathing room and the toilet are usually separate rooms. お風呂場 = where you bathe. トイレ = toilet (separate).","badges":["cultural","key"]},
          {"concept":"Toilet","single":True,"polite":{"jp":"トイレ / お手洗い","rd":"Toire / Otearai","en":"Toilet / Restroom"},"note":"トイレ is universal. お手洗い (otearai) is more polite. 手洗い = handwashing room. Always separate from the bath.","badges":["key"]},
          {"concept":"Entryway","single":True,"polite":{"jp":"玄関 (げんかん)","rd":"Genkan","en":"Front entryway"},"note":"Where shoes are removed before entering. A culturally significant space unique to Japanese homes. Always remove shoes here.","badges":["cultural","key"]},
        ]
      },
      {
        "title": "Furniture & Fittings",
        "pairs": [
          {"concept":"Table","polite":{"jp":"テーブル","rd":"Tēburu","en":"Dining or coffee table"},"casual":{"jp":"机 (つくえ)","rd":"Tsukue","en":"Desk / Study table"},"note":"テーブル = general/dining table. 机 = a desk you work or study at. Different objects!","badges":[]},
          {"concept":"Bed","polite":{"jp":"ベッド","rd":"Beddo","en":"Bed (Western-style)"},"casual":{"jp":"布団 (ふとん)","rd":"Futon","en":"Futon / Floor mattress (Japanese-style)"},"note":"布団 is rolled out at night and stored in the 押し入れ during the day. ベッド is fixed.","badges":["cultural"]},
          {"concept":"Closet","polite":{"jp":"クローゼット","rd":"Kurōzetto","en":"Western-style wardrobe"},"casual":{"jp":"押し入れ (おしいれ)","rd":"Oshiire","en":"Japanese built-in closet (for futons)"},"note":"押し入れ is the traditional deep built-in closet. クローゼット is the modern wardrobe.","badges":["cultural"]},
          {"concept":"Japanese heated table","single":True,"polite":{"jp":"こたつ","rd":"Kotatsu","en":"Heated table with blanket"},"note":"Low table with a heater underneath and a blanket draped over it. A winter essential in Japanese homes. No English equivalent.","badges":["cultural","key"]},
        ]
      },
      {
        "title": "Kitchen Items",
        "pairs": [
          {"concept":"Refrigerator","single":True,"polite":{"jp":"冷蔵庫 (れいぞうこ)","rd":"Reizōko","en":"Refrigerator"},"note":"冷蔵 = cold storage. 庫 = storage unit. 冷凍庫 (reitōko) = freezer.","badges":[]},
          {"concept":"Microwave","single":True,"polite":{"jp":"電子レンジ","rd":"Denshi renji","en":"Microwave"},"note":"電子 = electronic. Often shortened to just レンジ in daily speech.","badges":[]},
          {"concept":"Rice cooker","single":True,"polite":{"jp":"炊飯器 (すいはんき)","rd":"Suihanki","en":"Rice cooker"},"note":"炊く = to cook rice. An essential appliance in almost every Japanese home.","badges":["cultural","key"]},
          {"concept":"Cooking pot / frying pan","polite":{"jp":"鍋 (なべ)","rd":"Nabe","en":"Pot / saucepan"},"casual":{"jp":"フライパン","rd":"Furaipan","en":"Frying pan"},"note":"鍋 = pot. Also refers to hot-pot dishes (鍋料理). フライパン from English 'frying pan'.","badges":[]},
        ]
      },
      {
        "title": "Around the House — Phrases",
        "pairs": [
          {"concept":"Can I open the window","polite":{"jp":"窓を開けてもよろしいですか？","rd":"Mado o akete mo yoroshii desu ka?","en":"May I open the window?"},"casual":{"jp":"窓を開けてもいい？","rd":"Mado o akete mo ii?","en":"Can I open the window?"},"note":"窓 = window. 開ける = to open. 閉める = to close.","badges":[]},
          {"concept":"Electricity bill is high","polite":{"jp":"電気代がかなり高くなっております。","rd":"Denkidai ga kanari takaku natte orimasu.","en":"The electricity costs have risen considerably."},"casual":{"jp":"電気代が高い。","rd":"Denkidai ga takai.","en":"The electricity bill is huge."},"note":"〜代 = cost/fee. 水道代 = water bill. ガス代 = gas bill.","badges":[]},
          {"concept":"The bulb has blown","polite":{"jp":"電球が切れてしまったようです。","rd":"Denkyū ga kirete shimatta yō desu.","en":"It seems the light bulb has blown."},"casual":{"jp":"電球が切れた。","rd":"Denkyū ga kireta.","en":"Bulb's blown."},"note":"切れる = to snap/blow/run out. Also used for fuses, thread, patience.","badges":[]},
          {"concept":"Moving house","polite":{"jp":"引っ越しをする予定です。","rd":"Hikkoshi o suru yotei desu.","en":"I'm planning to move house."},"casual":{"jp":"引っ越しする。","rd":"Hikkoshi suru.","en":"I'm moving."},"note":"引っ越し = moving house. 引っ越し業者 = moving company.","badges":[]},
          {"concept":"How much is the rent","polite":{"jp":"家賃はおいくらでしょうか？","rd":"Yachin wa oikura deshō ka?","en":"How much is the rent?"},"casual":{"jp":"家賃はいくらですか？","rd":"Yachin wa ikura desu ka?","en":"What's the rent?"},"note":"家賃 = rent. Essential when house-hunting.","badges":[]},
        ]
      },
      {
        "title": "Japanese Home Specifics",
        "pairs": [
          {"concept":"Tatami","single":True,"polite":{"jp":"畳 (たたみ)","rd":"Tatami","en":"Woven straw floor mat"},"note":"Traditional Japanese flooring. 畳の部屋 (tatami no heya) = Japanese-style room. 和室 (washitsu) = Japanese-style room.","badges":["cultural"]},
          {"concept":"Sliding screen","polite":{"jp":"障子 (しょうじ)","rd":"Shōji","en":"Translucent paper sliding screen"},"casual":{"jp":"ふすま","rd":"Fusuma","en":"Opaque sliding room divider"},"note":"障子 = paper panels, lets light through. ふすま = opaque panels, divides rooms fully. Different but often confused.","badges":["cultural"]},
          {"concept":"Indoor slippers","single":True,"polite":{"jp":"スリッパ","rd":"Surippa","en":"Indoor slippers"},"note":"Worn after removing shoes at 玄関. Crucially: separate toilet slippers exist. Swap when entering the toilet and remember to swap back!","badges":["cultural","key"]},
        ]
      },
    ]
  },
  {
    "id": "clothing",
    "icon": "ti-shirt",
    "label": "Clothing",
    "count_label": "Vocab, verbs, colours, sizes",
    "sections": [
      {
        "title": "Putting On & Taking Off — The Verb System",
        "pairs": [
          {"concept":"Upper body (shirts, coats, kimono)","polite":{"jp":"着てください。/ 脱いでください。","rd":"Kite kudasai. / Nuide kudasai.","en":"Please put it on. / Please take it off."},"casual":{"jp":"着て。/ 脱いで。","rd":"Kite. / Nuide.","en":"Put it on. / Take it off."},"note":"着る (kiru) = to put on upper body clothing. 脱ぐ (nugu) = to take off. Works for shirts, jackets, coats, kimono.","badges":["key"]},
          {"concept":"Lower body & feet (trousers, shoes, socks)","polite":{"jp":"履いてください。/ 脱いでください。","rd":"Haite kudasai. / Nuide kudasai.","en":"Please put them on. / Please take them off."},"casual":{"jp":"履いて。/ 脱いで。","rd":"Haite. / Nuide.","en":"Put them on. / Take them off."},"note":"履く (haku) = to put on lower body/feet items. 脱ぐ removes all clothing. Trousers, skirts, socks, shoes.","badges":["key"]},
          {"concept":"Head (hats, helmets)","polite":{"jp":"被ってください。/ 取ってください。","rd":"Kabutte kudasai. / Totte kudasai.","en":"Please put it on. / Please take it off."},"casual":{"jp":"被って。/ 取って。","rd":"Kabutte. / Totte.","en":"Put your hat on. / Take it off."},"note":"被る (kaburu) = poured over the head. 取る (toru) = to remove (hat). Caps, beanies, helmets, hoods.","badges":["key"]},
          {"concept":"Accessories (glasses, rings, watches)","polite":{"jp":"お付けください。/ 外してください。","rd":"Otsuke kudasai. / Hazushite kudasai.","en":"Please put it on. / Please take it off."},"casual":{"jp":"する。/ 外して。","rd":"Suru. / Hazushite.","en":"Wear it. / Take it off."},"note":"する (suru) = to wear small accessories. 外す (hazusu) = to remove/unfasten accessories. Glasses, earrings, rings, watches, necklaces.","badges":["key"]},
          {"concept":"Ties, belts, obi","polite":{"jp":"締めてください。/ 外してください。","rd":"Shimete kudasai. / Hazushite kudasai.","en":"Please fasten it. / Please unfasten it."},"casual":{"jp":"締めて。/ 外して。","rd":"Shimete. / Hazushite.","en":"Do it up. / Take it off."},"note":"締める (shimeru) = to tighten/fasten. For ties, belts, obi sashes. 外す = to unfasten.","badges":[]},
          {"concept":"Scarves (wrapping)","polite":{"jp":"巻いてください。/ 取ってください。","rd":"Maite kudasai. / Totte kudasai.","en":"Please wrap it. / Please take it off."},"casual":{"jp":"巻いて。/ 取って。","rd":"Maite. / Totte.","en":"Wrap it around. / Take it off."},"note":"巻く (maku) = to wind/wrap. Used for scarves wound around the neck. する also works for scarves.","badges":[]},
        ]
      },
      {
        "title": "Basic Clothing Items",
        "pairs": [
          {"concept":"Shirt","polite":{"jp":"ワイシャツ","rd":"Waishatsu","en":"Dress shirt / Button-up"},"casual":{"jp":"Tシャツ / シャツ","rd":"T-shatsu / Shatsu","en":"T-shirt / Shirt"},"note":"ワイシャツ = formal dress shirt (from 'white shirt'). Tシャツ = t-shirt. シャツ = shirt generally.","badges":[]},
          {"concept":"Trousers — IMPORTANT","polite":{"jp":"ズボン","rd":"Zubon","en":"Trousers / Pants (the correct word)"},"casual":{"jp":"⚠️ パンツ","rd":"Pantsu","en":"UNDERWEAR — not trousers!"},"note":"This is a critical false friend. パンツ = underwear in Japan, not trousers. Always say ズボン for trousers.","badges":["key","urgent"]},
          {"concept":"Dress","polite":{"jp":"ドレス","rd":"Doresu","en":"Formal dress"},"casual":{"jp":"ワンピース","rd":"Wanpīsu","en":"Casual dress / One-piece"},"note":"ワンピース (from 'one-piece') = everyday dress. ドレス = formal/evening dress.","badges":[]},
          {"concept":"Jacket / Outer layer","polite":{"jp":"ジャケット","rd":"Jaketto","en":"Jacket (smart)"},"casual":{"jp":"上着 (うわぎ)","rd":"Uwagi","en":"Any outer layer / Top layer"},"note":"上着 = literally 'top clothing'. Any jacket, cardigan, or coat worn on top. ジャケット = specifically a jacket.","badges":[]},
          {"concept":"Socks","single":True,"polite":{"jp":"靴下 (くつした)","rd":"Kutsushita","en":"Socks"},"note":"靴 (kutsu) = shoes + 下 (shita) = under. Literally 'under-shoe'. Remove with shoes at the 玄関 — make sure they're presentable!","badges":["cultural"]},
        ]
      },
      {
        "title": "Shoes & Accessories",
        "pairs": [
          {"concept":"Shoes","single":True,"polite":{"jp":"靴 (くつ)","rd":"Kutsu","en":"Shoes"},"note":"Always removed at the 玄関. スニーカー = sneakers. ヒール = heels. ブーツ = boots. サンダル = sandals.","badges":["cultural","key"]},
          {"concept":"Bag","polite":{"jp":"バッグ","rd":"Baggu","en":"Bag (stylish)"},"casual":{"jp":"かばん","rd":"Kaban","en":"Bag (any kind)"},"note":"バッグ = fashionable bag. かばん = any bag, satchel, briefcase. リュック = backpack.","badges":[]},
          {"concept":"Umbrella","single":True,"polite":{"jp":"傘 (かさ)","rd":"Kasa","en":"Umbrella"},"note":"Essential in Japan. 折り畳み傘 (orittatami kasa) = folding umbrella. Konbini sell cheap ones for ¥500.","badges":["key"]},
          {"concept":"Gloves","single":True,"polite":{"jp":"手袋 (てぶくろ)","rd":"Tebukuro","en":"Gloves"},"note":"手 = hand + 袋 = bag/pouch. Literally 'hand bags'. Charming etymology.","badges":[]},
        ]
      },
      {
        "title": "Colours",
        "pairs": [
          {"concept":"Red / Blue","polite":{"jp":"赤 (あか) / 青 (あお)","rd":"Aka / Ao","en":"Red / Blue"},"casual":{"jp":"赤い / 青い","rd":"Akai / Aoi","en":"Red (adj.) / Blue (adj.)"},"note":"Add い to make an adjective. 青 historically covered both blue and green — traffic lights are technically 青 even though they look green.","badges":["key","cultural"]},
          {"concept":"White / Black","polite":{"jp":"白 (しろ) / 黒 (くろ)","rd":"Shiro / Kuro","en":"White / Black (nouns)"},"casual":{"jp":"白い / 黒い","rd":"Shiroi / Kuroi","en":"White / Black (adjectives)"},"note":"白 = white. 黒 = black. Add い for adjective form.","badges":["key"]},
          {"concept":"Green / Yellow","polite":{"jp":"緑 (みどり) / 黄色 (きいろ)","rd":"Midori / Kiiro","en":"Green / Yellow (nouns)"},"casual":{"jp":"緑色の / 黄色い","rd":"Midori-iro no / Kiiroi","en":"Green (adj.) / Yellow (adj.)"},"note":"緑色の = greenish/green-coloured. 黄色い = yellow adjective.","badges":[]},
          {"concept":"Brown / Grey","polite":{"jp":"茶色 (ちゃいろ) / 灰色 (はいいろ)","rd":"Chairo / Haiiro","en":"Brown / Grey"},"casual":{"jp":"茶色い / グレー","rd":"Chairoi / Gurē","en":"Brown (adj.) / Grey (loanword)"},"note":"茶 = tea — brown is 'tea colour'. 灰 = ash — grey is 'ash colour'. グレー is the modern loanword for grey.","badges":[]},
          {"concept":"Pink / Purple","single":True,"polite":{"jp":"ピンク / 紫 (むらさき)","rd":"Pinku / Murasaki","en":"Pink / Purple"},"note":"ピンク is universal now. 桃色 (momoiro) = peach/pink traditional word. 紫 was historically associated with nobility in Japan.","badges":[]},
        ]
      },
      {
        "title": "Sizes & Fit",
        "pairs": [
          {"concept":"What size is this","polite":{"jp":"こちらは何サイズでしょうか？","rd":"Kochira wa nan saizu deshō ka?","en":"What size would this be?"},"casual":{"jp":"サイズは何ですか？","rd":"Saizu wa nan desu ka?","en":"What size is this?"},"note":"Japanese sizes run smaller than European/US sizes.","badges":[]},
          {"concept":"Too big / too small","polite":{"jp":"少し大きすぎるようです。/ 小さすぎるようです。","rd":"Sukoshi ōkisugiru yō desu. / Chīsasugiru yō desu.","en":"It seems a little too big. / Too small."},"casual":{"jp":"大きすぎます。/ 小さすぎます。","rd":"Ōkisugimasu. / Chīsasugimasu.","en":"Too big. / Too small."},"note":"〜すぎる = too [adjective]. Core pattern: adj-stem + すぎる.","badges":["key"]},
          {"concept":"Just right","polite":{"jp":"ちょうどよいサイズです。","rd":"Chōdo yoi saizu desu.","en":"It's just the right size."},"casual":{"jp":"ちょうどいい！","rd":"Chōdo ii!","en":"Perfect fit!"},"note":"ちょうど = exactly/just. One of the most satisfying phrases to say.","badges":[]},
          {"concept":"Tight / Loose","polite":{"jp":"少々きつい / ゆるい感じです。","rd":"Shōshō kitsui / yurui kanji desu.","en":"It feels a little tight / loose."},"casual":{"jp":"きつい。/ ゆるい。","rd":"Kitsui. / Yurui.","en":"Tight. / Loose."},"note":"きつい = tight/snug. ゆるい = loose/baggy.","badges":["key"]},
          {"concept":"Fitting room","polite":{"jp":"試着室はどちらでしょうか？","rd":"Shichakushitsu wa dochira deshō ka?","en":"Where might the fitting room be?"},"casual":{"jp":"試着室はどこですか？","rd":"Shichakushitsu wa doko desu ka?","en":"Where's the fitting room?"},"note":"試着室 = fitting/changing room.","badges":[]},
        ]
      },
      {
        "title": "Getting Dressed — Phrases",
        "pairs": [
          {"concept":"What should I wear","polite":{"jp":"何を着ていけばよいでしょうか？","rd":"Nani o kite ikeba yoi deshō ka?","en":"What would be appropriate to wear?"},"casual":{"jp":"何着て行けばいい？","rd":"Nani kite ikeba ii?","en":"What should I wear?"},"note":"〜ばいい = what should I…? Natural way to ask for advice.","badges":[]},
          {"concept":"What's the dress code","polite":{"jp":"服装の規定はございますか？","rd":"Fukusō no kitei wa gozaimasu ka?","en":"Is there a dress code?"},"casual":{"jp":"今日の服装は何ですか？","rd":"Kyō no fukusō wa nan desu ka?","en":"What's the dress code today?"},"note":"服装 = attire/dress. Useful before events or office situations.","badges":[]},
          {"concept":"That looks good on you","polite":{"jp":"とてもよくお似合いです。","rd":"Totemo yoku oniai desu.","en":"That suits you very well."},"casual":{"jp":"それ、似合ってるよ。","rd":"Sore, niatteru yo.","en":"That looks great on you!"},"note":"似合う = to suit someone. A genuine and appreciated compliment.","badges":["social"]},
          {"concept":"Where did you buy that","polite":{"jp":"それはどちらでお求めになりましたか？","rd":"Sore wa dochira de otoméni narimashita ka?","en":"Where did you purchase that?"},"casual":{"jp":"それ、どこで買ったの？","rd":"Sore, doko de katta no?","en":"Where'd you get that?"},"note":"A genuine compliment opener. の at the end = casual question marker.","badges":["social"]},
        ]
      },
    ]
  },
  {
    "id": "school",
    "icon": "ti-school",
    "label": "School",
    "count_label": "Classroom, learner phrases",
    "sections": [
      {
        "title": "In the Classroom",
        "pairs": [
          {"concept":"I have a question","polite":{"jp":"先生、質問がございます。","rd":"Sensei, shitsumon ga gozaimasu.","en":"Teacher, I have a question."},"casual":{"jp":"先生、質問があります。","rd":"Sensei, shitsumon ga arimasu.","en":"Sensei, question!"},"note":"Always address teachers as 先生, never by name + さん in a Japanese school.","badges":[]},
          {"concept":"Please say it again","polite":{"jp":"もう一度おっしゃっていただけますか？","rd":"Mō ichido osshatte itadakemasu ka?","en":"Could you please say that again?"},"casual":{"jp":"もう一度言ってください。","rd":"Mō ichido itte kudasai.","en":"Please say that again."},"note":"もう一度 = one more time. Essential learner phrase.","badges":["key"]},
          {"concept":"I don't understand","polite":{"jp":"申し訳ありませんが、理解できません。","rd":"Mōshiwake arimasen ga, rikai dekimasen.","en":"I'm sorry, but I'm unable to understand."},"casual":{"jp":"わかりません。","rd":"Wakarimasen.","en":"I don't understand."},"note":"わかる = to understand. The casual version is used even with teachers — it's direct and natural.","badges":["key"]},
          {"concept":"Please speak slowly","polite":{"jp":"もう少しゆっくりお話しいただけますか？","rd":"Mō sukoshi yukkuri ohanashi itadakemasu ka?","en":"Could you speak a little more slowly?"},"casual":{"jp":"ゆっくり話してください。","rd":"Yukkuri hanashite kudasai.","en":"Please speak slowly."},"note":"ゆっくり = slowly/leisurely. Essential for learners.","badges":["key"]},
          {"concept":"When is homework due","polite":{"jp":"宿題の提出期限はいつでしょうか？","rd":"Shukudai no teishutsu kigen wa itsu deshō ka?","en":"What is the submission deadline for the homework?"},"casual":{"jp":"宿題はいつまでですか？","rd":"Shukudai wa itsu made desu ka?","en":"When's the homework due?"},"note":"宿題 = homework. いつまで = by when.","badges":[]},
        ]
      },
      {
        "title": "For Japanese Learners",
        "pairs": [
          {"concept":"I'm studying Japanese","polite":{"jp":"日本語を勉強しております。","rd":"Nihongo o benkyō shite orimasu.","en":"I am studying Japanese."},"casual":{"jp":"日本語を勉強しています。","rd":"Nihongo o benkyō shite imasu.","en":"I'm studying Japanese."},"note":"Good opener when explaining your level to a Japanese person.","badges":[]},
          {"concept":"My Japanese isn't great yet","polite":{"jp":"日本語はまだ十分ではございませんが。","rd":"Nihongo wa mada jūbun dewa gozaimasen ga.","en":"My Japanese is not yet sufficient, but..."},"casual":{"jp":"日本語はまだ上手くないです。","rd":"Nihongo wa mada umaku nai desu.","en":"My Japanese isn't great yet."},"note":"Self-deprecating opener. Gets instant goodwill from Japanese people.","badges":[]},
          {"concept":"How do you say X in Japanese","polite":{"jp":"〜は日本語で何とおっしゃいますか？","rd":"... wa Nihongo de nanto osshaimasu ka?","en":"How does one say [X] in Japanese?"},"casual":{"jp":"日本語で何と言いますか？","rd":"Nihongo de nanto iimasu ka?","en":"How do you say it in Japanese?"},"note":"Core learner question. Very useful in daily conversation.","badges":["key"]},
          {"concept":"Please write it down","polite":{"jp":"書いていただけますか？","rd":"Kaite itadakemasu ka?","en":"Could you write that down?"},"casual":{"jp":"書いてもらえますか？","rd":"Kaite moraemasu ka?","en":"Could you write it?"},"note":"When you can't catch the spoken word. Most Japanese people are happy to write things out.","badges":["key"]},
          {"concept":"Can you speak English","polite":{"jp":"英語はお話しになれますか？","rd":"Eigo wa ohanashi ni naremasu ka?","en":"Are you able to speak English?"},"casual":{"jp":"英語で話せますか？","rd":"Eigo de hanasemasu ka?","en":"Can you speak English?"},"note":"Last resort when communication breaks down. Many Japanese people will try even with limited English.","badges":[]},
          {"concept":"I can't read kanji","polite":{"jp":"漢字が読めませんで。","rd":"Kanji ga yomemasen de.","en":"I'm unable to read kanji, I'm afraid."},"casual":{"jp":"漢字が読めません。","rd":"Kanji ga yomemasen.","en":"I can't read kanji."},"note":"Most Japanese people will switch to hiragana or write romaji if you say this.","badges":["key"]},
        ]
      },
    ]
  },
  {
    "id": "numbers",
    "icon": "ti-hash",
    "label": "Numbers & Time",
    "count_label": "Dates, counters, money",
    "sections": []
  },
]

print(f"Data defined: {len(CATEGORIES)} categories")
total_pairs = sum(len(s['pairs']) for c in CATEGORIES for s in c.get('sections',[]))
print(f"Total phrase concepts: {total_pairs}")
