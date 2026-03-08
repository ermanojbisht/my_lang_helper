# PWD Uttarakhand - Language Helper

## What This Project Does

A portable tool that does two things:
1. **Translates** English words/sentences to Hindi (offline + online fallback)
2. **Expands PWD abbreviations** (like EE, SE, NIT, MB) with Hindi meanings specific to PWD Uttarakhand context

Works as both a **CLI** and an **HTTP API** (for Laravel or any web app to consume).

---

## Project Structure

```
my_lang_helper/
├── CLAUDE.md              # This file - project plan and conventions
├── requirements.txt       # Python dependencies
├── pwd_dict.json          # PWD abbreviation dictionary (editable JSON)
├── core.py                # Shared logic: translation + abbreviation lookup
├── cli.py                 # CLI interface (terminal usage)
├── api.py                 # HTTP API (FastAPI - for Laravel to call)
└── setup_offline.py       # One-time script to download Hindi language model
```

## Architecture

```
┌─────────────┐     ┌─────────────┐
│   CLI User  │     │   Laravel   │
│  (cli.py)   │     │  (HTTP call)│
└──────┬──────┘     └──────┬──────┘
       │                   │
       ▼                   ▼
┌──────────────────────────────────┐
│           core.py                │
│  ┌────────────┐ ┌──────────────┐ │
│  │ PWD Dict   │ │ Translator   │ │
│  │ (JSON)     │ │ (offline     │ │
│  │            │ │  first, then │ │
│  │            │ │  online)     │ │
│  └────────────┘ └──────────────┘ │
└──────────────────────────────────┘
```

## Translation Strategy

1. **Primary: Offline** — `argos-translate` with downloaded Hindi model (~200MB one-time download)
2. **Fallback: Online** — `deep-translator` (Google Translate) if offline gives poor results
3. User can choose mode: `offline`, `online`, or `auto` (default)

## API Endpoints (for Laravel)

```
GET  /api/translate?text=bridge+construction&mode=auto
GET  /api/abbreviation?q=EE
GET  /api/abbreviations              (list all)
POST /api/translate                   (JSON body: {"text": "...", "mode": "auto"})
```

### Laravel Integration

From Laravel, call the Python API using HTTP:
```php
$response = Http::get('http://localhost:8000/api/translate', [
    'text' => 'Bridge Construction',
    'mode' => 'auto'
]);
$hindi = $response->json()['translation'];
```

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download offline Hindi model (one-time, ~200MB)
python3 setup_offline.py

# 3a. Use CLI
python3 cli.py

# 3b. Start API server (for Laravel)
python3 api.py
# Runs on http://localhost:8000
```

## PWD Abbreviation Categories

### Officers / Designations
- E-IN-C, CE, SE, EE, AE, JE, HOD, SDO, XEN

### Documents / Processes
- SOR, MB, NIT, AS, TS, RA Bill, Final Bill, HR, BOQ, DPR, EOI, LOI, WO, CC, NOC, UC

### Schemes / Organizations
- PMGSY, NHAI, ADB, NABARD, RIDF, PMC, CRF, SCSP, TSP, SIDCUL

### Technical Terms
- RCC, PCC, WBM, GSB, DBM, BC, SDBC, MSS, PC, TC, EMD, SD, BM, RL, RW, ROW, CD, LSCD

## Coding Conventions

- Python 3.8+ compatible
- All PWD terms in `pwd_dict.json`, not hardcoded
- UTF-8 encoding everywhere
- `core.py` has no UI code — shared between CLI and API
- API returns JSON always

## Future Enhancements

- [ ] Reverse translation (Hindi to English)
- [ ] Search within abbreviations (partial match) — done
- [ ] Bulk translation (multiple sentences)
- [ ] Laravel Blade component for the translation widget
