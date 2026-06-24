# 日本語 Master

A fast, offline-capable Japanese phrase and grammar reference for learners and travellers who need the right word in a hurry. No login, no internet required, no fluff — just clean, usable Japanese organised the way real situations demand it.

---

## What it does

Every phrase comes in two forms — **polite** and **casual** — stacked together so you immediately understand not just what to say, but *when* to say it. Japanese is a language where register matters enormously; saying the wrong form in the wrong context is as awkward as showing up to a job interview in flip flops.

- **412 searchable entries** across 11 categories
- **226 phrase concepts** each with both polite and casual forms
- **15 grammar patterns** with construction rules and real examples
- **Global search** across every phrase, reading, English meaning, usage note, and grammar pattern
- **Recently viewed** categories for quick re-access
- **Offline first** — works with no internet once loaded
- **Installable** as a PWA on iOS and Android

---

## Categories

| | Category | What's inside |
|---|---|---|
| 🏠 | Daily Life | Greetings, household instructions, health, evening routine, social phrases |
| 🚃 | Transport | Taxi, bus, train, airport, directions, driving and parking |
| 🍜 | Food & Dining | Ordering, dietary needs, allergies, paying, konbini and takeout |
| 💼 | Work | Office greetings, meetings, phone and email, requests and deadlines |
| 📚 | School | Classroom phrases, school life, essential phrases for Japanese learners |
| 🛍️ | Shopping | General shopping, pharmacy, bank and ATM, emergencies |
| 👨‍👩‍👧 | Family | In/out-group vocabulary, talking about family, introductions |
| 🏡 | Home & House | Rooms, furniture, kitchen, bathroom, household phrases, Japanese home specifics |
| 👕 | Clothing | Vocabulary, putting-on verbs, colours, sizes and fit, getting dressed |
| 🔢 | Numbers & Time | Days, weeks, months, years, seasons, calendar irregulars, counters, money |
| 📝 | Grammar Patterns | 15 essential patterns for tense, ability, permission, conditions and more |

---

## The register system

Japanese has distinct levels of formality. This app shows them as stacked pairs:

```
┌─────────────────────────────────┐
│ Polite                          │  ← safe with strangers, colleagues,
│ お会計をお願いできますか？          │    anyone you're not close to
│ Okaikei o onegai dekimasu ka?   │
│ Could we have the bill?         │
├ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┤
│ Casual                          │  ← friends, family, people your
│ お会計お願いします。               │    own age or younger
│ Okaikei onegaishimasu.          │
│ Bill please.                    │
└─────────────────────────────────┘
  Usage note explaining context and nuance
```

Some phrases — greetings, set expressions, and emergencies — only exist in one form. A note at the top of each category explains this once so you won't see it repeated on every card.

### Badges

| Badge | Meaning |
|---|---|
| 🟡 Key | Essential — you'll need this constantly |
| 🔴 Urgent | Emergency situations — direct and unambiguous |
| 🟣 Cultural | Japan-specific concept with no direct English equivalent |
| 🟢 Social | Relationship-building, small talk, compliments |

---

## Grammar patterns tab

The grammar tab uses a different card format — each card covers one pattern you apply to any verb, rather than a fixed phrase:

```
〜たい / 〜たいです  ·  Want to do something
────────────────────────────────────────────
Construction: verb stem + たい (casual)
              verb stem + たいです (polite)
Note: たい acts like an い-adjective. Past: たかった.
      Negative: たくない. Only for your own desires.

  日本に行きたいです。        [Polite]
  Nihon ni ikitai desu.
  I want to go to Japan.

  もう帰りたい。              [Casual]
  Mō kaeritai.
  I want to go home already.
```

### Patterns covered

| # | Pattern | Concept |
|---|---|---|
| 1 | 〜ています | Currently doing / ongoing state |
| 2 | 〜ました / 〜た | Past tense |
| 3 | 〜ません / 〜ない | Negative present |
| 4 | 〜ませんでした / 〜なかった | Negative past |
| 5 | 〜たい | Want to do something |
| 6 | 〜できる / 〜られる | Can / able to do something |
| 7 | 〜なければならない | Must / have to do something |
| 8 | 〜た方がいい | Should / shouldn't do something |
| 9 | 〜たことがある | Have / haven't done before |
| 10 | 〜てみる | Try doing something |
| 11 | 〜るところ / 〜たところ | About to / just did something |
| 12 | 〜から / 〜ので | Because / the reason is |
| 13 | 〜たら | If / when (condition) |
| 14 | あげる / もらう / くれる | Giving and receiving |
| 15 | 〜てもいい / 〜てはいけない | Permission and prohibition |

---

## How to use it

### Option A — Standalone HTML (simplest)

Download `nihongo-master-offline.html` and open it in any browser. No server, no internet, no installation required. Works on desktop and mobile.

### Option B — PWA (installable, full offline support)

1. Download `nihongo-final.zip` and unzip it
2. Deploy the contents to any static HTTPS host:
   - **GitHub Pages** — push the files to the root of a repo with Pages enabled
   - **Netlify** — drag the folder into netlify.com/drop
   - **Vercel** — `vercel deploy` from the folder
3. Open the URL in your browser
4. Install to your home screen:
   - **Android / Chrome** — tap the install banner or browser menu → "Add to Home Screen"
   - **iOS / Safari** — tap Share ↑ → "Add to Home Screen"

Once installed, the app works fully offline. All 412 entries are cached on first load.

> **GitHub Pages note:** The deployment files must be at the **root** of your repository, not inside a subfolder. `index.html`, `manifest.json`, `sw.js`, and `icons/` should all sit at the top level.

---

## Search

Search works across every piece of content in the app — Japanese text, romaji readings, English meanings, usage notes, grammar pattern names, and examples. You can search in any language or script:

- `疲れた` finds the exhaustion phrase
- `bill` finds restaurant paying phrases
- `Monday` finds 月曜日
- `want to` finds the 〜たい grammar pattern
- `ついたち` finds the 1st of the month
- `because` finds both 〜から and 〜ので

---

## Adding or editing content

The phrase data lives in Python files included in the zip. Each category is a separate file:

```
data_daily.py
data_transport.py
data_food.py
data_work.py
data_remaining.py   ← school, shopping, family, home, clothing
```

Each phrase follows this structure:

```python
{
  "concept": "The bill please",
  "polite": {
    "jp": "お会計をお願いできますか？",
    "rd": "Okaikei o onegai dekimasu ka?",
    "en": "Could we have the bill?"
  },
  "casual": {
    "jp": "お会計お願いします。",
    "rd": "Okaikei onegaishimasu.",
    "en": "Bill please."
  },
  "note": "Most natural way to ask for the bill in Japan.",
  "badges": ["key"]
}
```

For single-register entries (set expressions, emergencies), add `"single": True` and omit the `casual` field.

After editing the data files, run the build script to regenerate the HTML:

```bash
python3 build_v5.py
```

> **Note:** The Numbers & Time tab and Grammar Patterns tab are hardcoded directly in the build script rather than in data files. If you add content to those panels, also add matching entries to the `SD` search array in the same script so they remain searchable.

---

## Tech

- Pure HTML, CSS, and JavaScript — no frameworks, no dependencies, no build tools required to use
- Single file for the standalone version (~300KB uncompressed, ~65KB gzipped)
- Service worker for full offline caching in the PWA version
- Event delegation for all interactions — reliable across browsers and protocols including `file://`
- All phrase data embedded as JSON at build time — no API calls, no network requests at runtime
- 412-entry search index covers every visible piece of content in every category

---

## Project structure

```
nihongo-pwa/
├── index.html              ← PWA entry point (built output)
├── manifest.json           ← PWA manifest
├── sw.js                   ← Service worker
├── icons/
│   ├── icon-192.png
│   └── icon-512.png
├── data_daily.py           ← Daily Life phrases
├── data_transport.py       ← Transport phrases
├── data_food.py            ← Food & Dining phrases
├── data_work.py            ← Work phrases
├── data_remaining.py       ← School, Shopping, Family, Home, Clothing
└── build_v5.py             ← Build script → generates index.html

nihongo-master-offline.html ← Standalone single-file version (no server needed)
```

---

## License

**Software** (HTML, CSS, JavaScript, build scripts): [MIT License](./LICENSE-MIT)

**Content** (phrase pairs, usage notes, cultural explanations, grammar patterns, translations): [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](./LICENSE-CC-BY-NC)

You are free to use this app for personal and educational purposes. Commercial use of the content requires permission. Attribution required for redistribution.

© Aulia Masna 2026 — github.com/aulia-m/nihongo

---

## Contributing

Corrections, missing phrases, and additional categories are welcome. Open an issue or pull request on [github.com/[your-username]/nihongo](https://github.com/[your-username]/nihongo).

When contributing phrases, please include both polite and casual forms where they meaningfully differ, and a usage note explaining context. If adding to the Numbers or Grammar tabs, add a corresponding entry to the search index in `build_v5.py`.
