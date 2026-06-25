# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project is

日本語 Master is an offline-capable Japanese phrase reference PWA. All phrase data is embedded as JSON at build time — no runtime API calls, no framework, no dependencies. The author is not a software engineer, so this file includes explicit guardrails alongside technical notes.

---

## The only files you should ever edit for content changes

```
nihongo-pwa/data_conversation.py   ← Social, Family, Work/School
nihongo-pwa/data_dailylife.py      ← Home/Routine, Weather, Food/Drink, Clothing/Health
nihongo-pwa/data_outabout.py       ← Getting Around (transport), Shopping/Services
nihongo-pwa/build_ios.py           ← Numbers & Time and Grammar Patterns are hardcoded here
```

**Never edit `index.html` directly** — it is generated output and will be overwritten on the next build.

The files `build_v5.py`, `data_daily.py`, `data_food.py`, `data_transport.py`, `data_work.py`, and `data_remaining.py` are older/inactive versions and are **not used by the build**. Do not edit them expecting changes to appear in the app.

> **On versioning:** The `v5` suffix in `build_v5.py` is a sign that previous iterations were saved as `build_v1.py`, `build_v2.py`, etc. — a common habit but one that leads to confusion about which file is current. This repository uses **git** for versioning: every time you commit, the full history is saved and any version can be recovered. There is no need to rename files with version numbers. The canonical filenames are `build_ios.py` and the three `data_*.py` files above — those are always the current versions, and git tracks their history automatically.

---

## How to build

```bash
cd nihongo-pwa
python3 build_ios.py
```

**Before running for the first time locally:** The output path in `build_ios.py` is hardcoded to `/mnt/user-data/outputs/` (a Claude.ai sandbox path). Change lines 1282 and 1292 to write to a local directory instead:

```python
# Line 1282 — change to:
out_pwa = "./nihongo-pwa-output"

# Line 1292 — change to:
with open("./nihongo-master-offline.html", "w", encoding="utf-8") as f:
```

To preview the PWA locally after building, serve the output directory over HTTP (required for the service worker):

```bash
python3 -m http.server 8000 --directory nihongo-pwa-output/
```

---

## Phrase data schema — the rules that must not be broken

Each phrase entry in the data files is a Python dictionary. Python is strict — one wrong character will crash the build.

### Standard phrase (two registers)

```python
{
    "concept": "The bill please",
    "polite":  {"jp": "お会計をお願いできますか？", "rd": "Okaikei o onegai dekimasu ka?", "en": "Could we have the bill?"},
    "casual":  {"jp": "お会計お願いします。", "rd": "Okaikei onegaishimasu.", "en": "Bill please."},
    "note": "Most natural way to ask for the bill in Japan.",
    "badges": ["key"]
}
```

### Single-register phrase (greetings, set expressions, emergencies)

```python
{
    "concept": "Before eating",
    "single": True,
    "polite":  {"jp": "いただきます。", "rd": "Itadakimasu.", "en": "Let's eat!"},
    "note": "Always said before eating. No casual alternative.",
    "badges": ["key", "cultural"]
}
```

### Rules

- Every phrase needs `"concept"`, `"polite"`, and `"note"`. The `"casual"` field is required unless `"single": True`.
- `True` is capitalised. Python will reject `true`.
- Badges must be from this exact list: `"key"`, `"urgent"`, `"cultural"`, `"social"`. Any other value is silently ignored.
- Every string must be wrapped in matching quote marks. Mixing `"` and `'` within one string will crash the build.
- Every entry in a list needs a comma after the closing `}` — except the very last one. If in doubt, add the comma; Python tolerates trailing commas.

### Adding a phrase to an existing section

Find the correct section in the right data file. Add the new entry inside the `"pairs": [...]` list, after the last existing entry. A trailing comma after the last item is fine:

```python
{"concept": "New phrase", "polite": {...}, "casual": {...}, "note": "...", "badges": []},
```

---

## Numbers & Time and Grammar Patterns

These two tabs are **hardcoded directly in `build_ios.py`** — they are not in the data files. If you add entries to these sections, you must add them in the right place inside `build_ios.py`. Search for `NUMBERS_SD` for the Numbers & Time content and `GRAMMAR_SD` or `grammar` for the Grammar Patterns content.

---

## Architecture

`build_ios.py` imports the data variables from the three active data files, serialises them to JSON, and inlines everything — all CSS, JavaScript, and phrase data — into a single `index.html`. There is no framework, no package manager, and no separate runtime.

Navigation has three states handled entirely in JavaScript: **HOME** (category list) → **CATEGORY** (phrase cards) → **SEARCH** (global results across all categories).

---

## Deployment

The PWA output must be served from the **root** of a static HTTPS host for the service worker and install-to-home-screen to work. `index.html`, `manifest.json`, `sw.js`, and `icons/` must all be at the top level — not inside a subfolder. GitHub Pages, Netlify drop, and Vercel all work for this.
