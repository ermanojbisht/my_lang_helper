#!/usr/bin/env python3
"""PWD Uttarakhand - Language Helper CLI"""

from core import process_input, list_abbreviations


def main():
    print("=== PWD Uttarakhand - Language Helper ===")
    print("Type English text   -> get Hindi translation")
    print("Type an abbreviation -> get PWD meaning + Hindi")
    print("Type 'list'         -> show all abbreviations")
    print("Type 'mode offline' -> use offline only")
    print("Type 'mode online'  -> use online only")
    print("Type 'mode auto'    -> offline first, online fallback (default)")
    print("Type 'exit'         -> quit\n")

    mode = "auto"

    while True:
        try:
            text = input(f"[{mode}] >> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not text:
            continue
        if text.lower() == "exit":
            break

        if text.lower().startswith("mode "):
            new_mode = text.split(None, 1)[1].lower()
            if new_mode in ("offline", "online", "auto"):
                mode = new_mode
                print(f"  Switched to {mode} mode")
            else:
                print("  Invalid mode. Use: offline, online, auto")
            continue

        if text.lower() == "list":
            for abbr, info in sorted(list_abbreviations().items()):
                print(f"  [{info['category']}] {abbr} = {info['meaning']}")
            continue

        try:
            result = process_input(text, mode)
            if result["type"] == "abbreviation":
                print(f"  [{result['category']}] {result['input']} = {result['meaning']}")
            else:
                print(f"  Hindi ({result['method']}): {result['translation']}")
        except Exception as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    main()
