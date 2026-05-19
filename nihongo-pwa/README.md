# 日本語 Master

A fast, offline-capable Japanese phrase reference for learners and travellers who need the right word in a hurry. No login, no internet required, no fluff — just clean, usable Japanese organised the way real situations demand it.

![日本語 Master](./icons/icon-192.png)

---

## What it does

Every phrase comes in two forms — **polite** and **casual** — stacked together so you immediately understand not just what to say, but *when* to say it. Japanese is a language where register matters enormously; saying the wrong form in the wrong context is as awkward as showing up to a job interview in flip flops.

- **283 phrase concepts** across 10 categories, each with both polite and casual forms
- **~570 total entries** including paired registers and single-form expressions
- **Global search** across every phrase, reading, English meaning, and usage note
- **Recently viewed** categories for quick re-access
- **Offline first** — works with no internet once loaded
- **Installable** as a PWA on iOS and Android

---

## Categories

| # | Category | What's inside |
|---|---|---|
| 🏠 | Daily Life | Greetings, household instructions, health, social phrases |
| 🚃 | Transport | Taxi, bus, train, airport, directions, driving |
| 🍜 | Food & Dining | Ordering, dietary needs, allergies, paying, konbini |
| 💼 | Work | Office greetings, meetings, phone and email, deadlines |
| 📚 | School | Classroom, school life, phrases for Japanese learners |
| 🛍️ | Shopping | General shopping, pharmacy, bank, emergencies |
| 👨‍👩‍👧 | Family | In/out-group vocabulary, talking about family, introductions |
| 🏡 | Home & House | Rooms, furniture, kitchen, bathroom, household phrases |
| 👕 | Clothing | Vocab, putting-on verbs, colours, sizes, getting dressed |
| 🔢 | Numbers & Time | Days, weeks, calendar irregulars, counters, money |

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

Some phrases — greetings, set expressions, and emergencies — only exist in one form. A note at the top of each category explains this once, so you won't see it repeated on every card.

### Badges

| Badge | Meaning |
|---|---|
| 🟡 Key | Essential — you'll need this constantly |
| 🔴 Urgent | Emergency situations — direct and unambiguous |
| 🟣 Cultural | Japan-specific concept with no direct English equivalent |
| 🟢 Social | Relationship-building, small talk, compliments |

---

## How to use it

### Option A — Standalone HTML (simplest)

Download `nihongo-master-offline.html` and open it in any browser. That's it. No server, no internet, no installation. Works on desktop and mobile.

### Option B — PWA (installable, full offline support)

1. Download `nihongo-pwa-v8.zip` and unzip it
2. Deploy the contents to any static HTTPS host:
   - **GitHub Pages** — push to a repo with Pages enabled
   - **Netlify** — drag the folder into netlify.com/drop
   - **Vercel** — `vercel deploy` from the folder
3. Open the URL in your browser
4. Install to your home screen:
   - **Android / Chrome** — tap the install banner or browser menu → "Add to Home Screen"
   - **iOS / Safari** — tap Share ↑ → "Add to Home Screen"

Once installed, the app works fully offline. All content is cached on first load.

---

## Adding or editing content

The phrase data lives in Python files inside the zip. Each category is a separate file:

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

After editing, run the build script to regenerate the HTML:

```bash
python3 build_v5.py
```

---

## Tech

- Pure HTML, CSS, and JavaScript — no frameworks, no dependencies, no build tools required to use it
- Single file for the standalone version (~249KB uncompressed, ~50KB gzipped)
- Service worker for full offline caching in the PWA version
- Event delegation pattern for all interactions — reliable across browsers and protocols
- All phrase data embedded as JSON at build time — no API calls, works anywhere

---

## Project structure

```
nihongo-pwa/
├── index.html              # PWA entry point (built output)
├── manifest.json           # PWA manifest
├── sw.js                   # Service worker
├── icons/
│   ├── icon-192.png
│   └── icon-512.png
├── data_daily.py           # Daily Life phrases
├── data_transport.py       # Transport phrases
├── data_food.py            # Food & Dining phrases
├── data_work.py            # Work phrases
├── data_remaining.py       # School, Shopping, Family, Home, Clothing
└── build_v5.py             # Build script → generates index.html

nihongo-master-offline.html # Standalone single-file version
```

---

## License

**Software** (HTML, CSS, JavaScript, build scripts): [MIT License](./LICENSE-MIT)

**Content** (phrase pairs, usage notes, cultural explanations, translations): [Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](./LICENSE-CC-BY-NC)

You are free to use this app for personal and educational purposes. Commercial use of the content requires permission. Attribution required for redistribution.

© Aulia Masna 2026 — https://github.com/aulia-m/nihongo

---

## Contributing

Corrections, missing phrases, and additional categories are welcome. Open an issue or pull request on [https://github.com/aulia-m/nihongo](https://github.com/aulia-m/nihongo).

When contributing phrases, please include both polite and casual forms where they meaningfully differ, and a usage note explaining the context.
