# PWD Uttarakhand - Language Helper

## The Problem

In PWD (Public Works Department) Uttarakhand, officers and staff regularly need to:

- **Translate** English text to Hindi for official documents, letters, and reports
- **Understand PWD-specific abbreviations** like EE, NIT, SOR, MB — which general translators don't know in the PWD context
- Do this **without relying on internet** (many field offices have poor connectivity)

Existing solutions (Google Translate, etc.) don't understand PWD terminology and require constant internet access.

## The Solution

A lightweight Python tool that:

1. **Translates English to Hindi offline** — no internet needed (uses a downloaded language model)
2. **Knows 45+ PWD abbreviations** with Hindi meanings — EE, SE, NIT, SOR, BOQ, RCC, PMGSY, etc.
3. Works as both a **CLI** (for personal use) and an **HTTP API** (for Laravel or any web app)
4. Falls back to **Google Translate** (online) when available for better accuracy
5. **Fully portable** — copy the folder to any computer and it works

---

## Installation

### Prerequisites

- Python 3.8 or higher

### Steps

```bash
# 1. Clone or copy the project folder
cd my_lang_helper

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Download the offline Hindi translation model (~200MB, one-time)
python3 setup_offline.py
```

That's it. You're ready to use it.

---

## Usage

### CLI (Command Line)

```bash
python3 cli.py
```

**Example session:**

```
=== PWD Uttarakhand - Language Helper ===
Type English text   -> get Hindi translation
Type an abbreviation -> get PWD meaning + Hindi
Type 'list'         -> show all abbreviations
Type 'mode offline' -> use offline only
Type 'mode online'  -> use online only
Type 'mode auto'    -> offline first, online fallback (default)
Type 'exit'         -> quit

[auto] >> EE
  [officers] EE = Executive Engineer (अधिशासी अभियंता)

[auto] >> NIT
  [documents] NIT = Notice Inviting Tender (निविदा आमंत्रण सूचना)

[auto] >> Bridge Construction
  Hindi (offline): पुल निर्माण

[auto] >> Road widening work
  Hindi (offline): सड़क चौड़ी कार्य

[auto] >> mode offline
  Switched to offline mode

[offline] >> list
  [officers] AE = Assistant Engineer (सहायक अभियंता)
  [officers] CE = Chief Engineer (मुख्य अभियंता)
  [documents] SOR = Schedule of Rates (दरों की अनुसूची)
  ... (45+ abbreviations)

[auto] >> exit
```

### HTTP API (For Laravel Integration)

Start the API server:

```bash
python3 api.py
# Runs on http://localhost:8000
```

#### API Endpoints

| Method | Endpoint | Description | Example |
|--------|----------|-------------|---------|
| GET | `/api/translate?text=...&mode=auto` | Translate text or lookup abbreviation | `/api/translate?text=Bridge+Construction` |
| POST | `/api/translate` | Same, with JSON body | `{"text": "Road work", "mode": "offline"}` |
| GET | `/api/abbreviation?q=EE` | Look up a single abbreviation | `/api/abbreviation?q=NIT` |
| GET | `/api/abbreviations` | List all abbreviations | — |
| GET | `/api/search?q=Engineer` | Search abbreviations (partial match) | `/api/search?q=Road` |

#### Example API Responses

**Translation:**
```bash
curl 'http://localhost:8000/api/translate?text=Bridge+Construction'
```
```json
{
  "type": "translation",
  "input": "Bridge Construction",
  "translation": "पुल निर्माण",
  "method": "offline"
}
```

**Abbreviation lookup:**
```bash
curl 'http://localhost:8000/api/abbreviation?q=EE'
```
```json
{
  "found": true,
  "abbreviation": "EE",
  "category": "officers",
  "meaning": "Executive Engineer (अधिशासी अभियंता)"
}
```

**Search:**
```bash
curl 'http://localhost:8000/api/search?q=Engineer'
```
```json
{
  "E-IN-C": {"category": "officers", "meaning": "Engineer-in-Chief (प्रमुख अभियंता)"},
  "CE": {"category": "officers", "meaning": "Chief Engineer (मुख्य अभियंता)"},
  "SE": {"category": "officers", "meaning": "Superintending Engineer (अधीक्षण अभियंता)"},
  "EE": {"category": "officers", "meaning": "Executive Engineer (अधिशासी अभियंता)"},
  "AE": {"category": "officers", "meaning": "Assistant Engineer (सहायक अभियंता)"},
  "JE": {"category": "officers", "meaning": "Junior Engineer (अवर अभियंता)"}
}
```

#### Laravel Integration Example

```php
use Illuminate\Support\Facades\Http;

// Translate text
$response = Http::get('http://localhost:8000/api/translate', [
    'text' => 'Bridge Construction',
    'mode' => 'auto',
]);
$hindi = $response->json()['translation'];  // पुल निर्माण

// Lookup abbreviation
$response = Http::get('http://localhost:8000/api/abbreviation', [
    'q' => 'EE',
]);
$meaning = $response->json()['meaning'];  // Executive Engineer (अधिशासी अभियंता)

// Search
$response = Http::get('http://localhost:8000/api/search', [
    'q' => 'Engineer',
]);
$results = $response->json();  // All matching abbreviations
```

---

## Adding New Abbreviations

Edit `pwd_dict.json` — no code changes needed:

```json
{
  "officers": {
    "EE": "Executive Engineer (अधिशासी अभियंता)",
    "YOUR_NEW_TERM": "Full Form (हिंदी अर्थ)"
  },
  "documents": { ... },
  "schemes": { ... },
  "technical": { ... }
}
```

Restart the CLI or API after editing.

---

## Translation Modes

| Mode | How it works | When to use |
|------|-------------|-------------|
| `auto` (default) | Tries offline first, falls back to online | Best for most cases |
| `offline` | Uses downloaded model only | No internet available |
| `online` | Uses Google Translate only | Need highest accuracy |

---

## Copying to Another Computer

```bash
# 1. Copy the entire folder (USB, zip, git, etc.)
cp -r my_lang_helper /destination/

# 2. On the new computer, install dependencies
cd my_lang_helper
pip install -r requirements.txt
python3 setup_offline.py

# 3. Ready to use
python3 cli.py
```

---

## Project Structure

```
my_lang_helper/
├── README.md              # This file
├── CLAUDE.md              # Development plan and conventions
├── requirements.txt       # Python dependencies
├── pwd_dict.json          # PWD abbreviation dictionary (editable)
├── core.py                # Shared logic: translation + abbreviation lookup
├── cli.py                 # CLI interface
├── api.py                 # HTTP API (FastAPI) for Laravel
└── setup_offline.py       # One-time offline model download
```
