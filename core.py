"""Core logic: PWD abbreviation lookup + English to Hindi translation."""

import json
import os
import warnings
import logging

# Suppress noisy dependency warnings (torch deprecations, stanza package info)
os.environ["STANZA_LOG_LEVEL"] = "ERROR"
warnings.filterwarnings("ignore", category=UserWarning, module="torch.*")
logging.getLogger("stanza").setLevel(logging.ERROR)
logging.getLogger("argostranslate").setLevel(logging.ERROR)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DICT_FILE = os.path.join(SCRIPT_DIR, "pwd_dict.json")

_pwd_dict = None
_argos_translator = None


def get_pwd_dict():
    """Load and flatten the PWD abbreviation dictionary."""
    global _pwd_dict
    if _pwd_dict is not None:
        return _pwd_dict

    with open(DICT_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    _pwd_dict = {}
    for category, terms in data.items():
        for abbr, meaning in terms.items():
            _pwd_dict[abbr.upper()] = {"category": category, "meaning": meaning}
    return _pwd_dict


def lookup_abbreviation(text):
    """Exact match lookup for a PWD abbreviation."""
    pwd_dict = get_pwd_dict()
    key = text.upper().strip()
    if key in pwd_dict:
        return pwd_dict[key]
    return None


def search_abbreviations(query):
    """Partial match search across abbreviations."""
    pwd_dict = get_pwd_dict()
    query = query.upper().strip()
    return {k: v for k, v in pwd_dict.items() if query in k or query in v["meaning"].upper()}


def list_abbreviations():
    """Return all abbreviations."""
    return get_pwd_dict()


def _get_argos_translator():
    """Lazily load the argos offline translator."""
    global _argos_translator
    if _argos_translator is not None:
        return _argos_translator

    try:
        import argostranslate.translate
        installed = argostranslate.translate.get_installed_languages()
        en = next((l for l in installed if l.code == "en"), None)
        hi = next((l for l in installed if l.code == "hi"), None)
        if en and hi:
            _argos_translator = en.get_translation(hi)
            return _argos_translator
    except Exception:
        pass
    return None


def translate_offline(text):
    """Translate using argos-translate (offline)."""
    translator = _get_argos_translator()
    if translator is None:
        raise RuntimeError("Offline model not installed. Run: python3 setup_offline.py")
    return translator.translate(text)


def translate_online(text):
    """Translate using Google Translate (online)."""
    from deep_translator import GoogleTranslator
    return GoogleTranslator(source="en", target="hi").translate(text)


def translate(text, mode="auto"):
    """
    Translate English text to Hindi.
    mode: 'offline', 'online', or 'auto' (tries offline first, falls back to online)
    """
    if mode == "offline":
        return {"translation": translate_offline(text), "method": "offline"}

    if mode == "online":
        return {"translation": translate_online(text), "method": "online"}

    # auto mode
    try:
        result = translate_offline(text)
        return {"translation": result, "method": "offline"}
    except Exception:
        result = translate_online(text)
        return {"translation": result, "method": "online"}


def process_input(text, mode="auto"):
    """
    Main entry point: check abbreviation first, then translate.
    Returns a dict with the result.
    """
    # Check abbreviation
    abbr = lookup_abbreviation(text)
    if abbr:
        return {"type": "abbreviation", "input": text.upper().strip(), **abbr}

    # Translate
    result = translate(text, mode)
    return {"type": "translation", "input": text, **result}
