#!/usr/bin/env python3
"""One-time setup: downloads the English->Hindi model for offline translation."""

import os
import warnings
import logging

# Suppress noisy dependency warnings
os.environ["STANZA_LOG_LEVEL"] = "ERROR"
warnings.filterwarnings("ignore", category=UserWarning, module="torch.*")
logging.getLogger("stanza").setLevel(logging.ERROR)
logging.getLogger("argostranslate").setLevel(logging.ERROR)

import argostranslate.package
import argostranslate.translate

def main():
    print("Downloading available language packages...")
    argostranslate.package.update_package_index()
    available = argostranslate.package.get_available_packages()

    # Find English -> Hindi package
    en_hi = next(
        (pkg for pkg in available if pkg.from_code == "en" and pkg.to_code == "hi"),
        None,
    )

    if en_hi is None:
        print("ERROR: English->Hindi package not found in Argos repository.")
        return

    print(f"Found: {en_hi}")
    print("Downloading and installing (this may take a few minutes)...")
    argostranslate.package.install_from_path(en_hi.download())
    print("Done! Offline English->Hindi translation is ready.")


if __name__ == "__main__":
    main()
