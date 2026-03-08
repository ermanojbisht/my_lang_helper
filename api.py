#!/usr/bin/env python3
"""PWD Uttarakhand - HTTP API for Laravel integration.

Run: python3 api.py
Serves on: http://localhost:8000
"""

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

from core import process_input, lookup_abbreviation, search_abbreviations, list_abbreviations, translate

app = FastAPI(title="PWD Uttarakhand Language Helper")

# Allow Laravel (or any frontend) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class TranslateRequest(BaseModel):
    text: str
    mode: Optional[str] = "auto"


@app.get("/api/translate")
def translate_get(text: str = Query(...), mode: str = Query("auto")):
    """Translate English text to Hindi. Also checks abbreviations first."""
    return process_input(text, mode)


@app.post("/api/translate")
def translate_post(req: TranslateRequest):
    """Translate English text to Hindi (JSON body)."""
    return process_input(req.text, req.mode)


@app.get("/api/abbreviation")
def abbreviation_get(q: str = Query(...)):
    """Look up a single PWD abbreviation."""
    result = lookup_abbreviation(q)
    if result:
        return {"found": True, "abbreviation": q.upper().strip(), **result}
    return {"found": False, "abbreviation": q.upper().strip()}


@app.get("/api/abbreviations")
def abbreviations_list():
    """List all PWD abbreviations."""
    return list_abbreviations()


@app.get("/api/search")
def abbreviations_search(q: str = Query(...)):
    """Search abbreviations by partial match."""
    return search_abbreviations(q)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
