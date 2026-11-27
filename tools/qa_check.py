"""
Quality Assurance (QA) Validator & Punctuation Normalizer for Ghostbusters (2009) Indonesian Mod.
Checks:
1. Button macro parity (`@@...@@`)
2. Banned non-EYD slang words (`nggak`, `udah`, `banget`, `walikota`, etc.)
3. Title Case enforcement on preserved English glossary terms
4. Bitmap-font unsafe Unicode punctuation (`—`, `–`, `…`, curly quotes) with optional `--fix`
"""

from __future__ import annotations
import glob
import json
import os
import re
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SLANG_PATTERN = re.compile(
    r"\b(nggak|gak|enggak|udah|banget|bikin|gimana|aja|aje|walikota|kalo|kayak|gitu|gini|dapet|nangkep|ngelihat|nyampe|woi|yoi)\b",
    re.IGNORECASE,
)

TITLE_CASE_TERMS = [
    "Proton Pack",
    "Neutrona Wand",
    "Proton Stream",
    "Blast Stream",
    "Boson Dart",
    "Capture Stream",
    "Wrangler",
    "Shock Blast",
    "Dark Matter Generator",
    "Stasis Stream",
    "Slime Blower",
    "Slime Tether",
    "Meson Collider",
    "Overload Pulse",
    "Ghost Trap",
    "Super Slammer",
    "Trap Cone",
    "PKE Meter",
    "ParaGoggles",
    "Slam Meter",
    "Containment Unit",
    "Containment Grid",
    "Overheat",
    "Franchise",
    "Ectoplasm",
    "Black Slime",
    "Poltergeist",
    "Apparition",
    "Phantasm",
    "Banshee",
    "Specter",
    "Wraith",
    "Mandala",
    "Codex",
    "Destructor Form",
]

PUNCT_MAP = str.maketrans(
    {
        "\u2014": " - ",  # em-dash
        "\u2013": "-",    # en-dash
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2026": "...",
        "\u00a0": " ",
    }
)


def normalize_punct(text: str) -> str:
    res = text.translate(PUNCT_MAP)
    res = re.sub(r"  +", " ", res).strip()
    return res


def main() -> None:
    fix_mode = "--fix" in sys.argv
    sub_root = os.path.join(PROJECT_ROOT, "subtitles")

    macro_issues = []
    slang_issues = []
    case_issues = []
    non_ascii_issues = []
    fixed_files = 0

    for jpath in sorted(glob.glob(os.path.join(sub_root, "**", "*.json"), recursive=True)):
        rel = os.path.relpath(jpath, sub_root)
        with open(jpath, "r", encoding="utf-8") as f:
            doc = json.load(f)

        changed = False
        for item in doc.get("entries", []):
            id_val = (item.get("id") or "").strip()
            if not id_val:
                continue

            if fix_mode:
                norm = normalize_punct(id_val)
                if norm != id_val:
                    item["id"] = norm
                    id_val = norm
                    changed = True

            loc = f"{rel}:{item.get('key', item.get('index'))}"
            en_val = item.get("en", "")

            # 1. Macros
            for m in re.findall(r"@@[^@]+@@", en_val):
                if m not in id_val:
                    macro_issues.append(f"{loc} missing macro {m}")

            # 2. Slang
            sm = SLANG_PATTERN.findall(id_val)
            if sm:
                slang_issues.append(f"{loc} slang {sm}: {id_val}")

            # 3. Title Case glossary terms
            for term in TITLE_CASE_TERMS:
                for m in re.finditer(r"\b" + re.escape(term) + r"\b", id_val, re.IGNORECASE):
                    actual = m.group(0)
                    if actual != term and actual != term.upper():
                        if fix_mode:
                            id_val = id_val[: m.start()] + term + id_val[m.end() :]
                            item["id"] = id_val
                            changed = True
                        else:
                            case_issues.append(f"{loc} expected '{term}', got '{actual}'")

            # 4. Non-ASCII characters check
            bad_chars = [ch for ch in id_val if ord(ch) > 127]
            if bad_chars:
                non_ascii_issues.append(f"{loc} non-ASCII {set(bad_chars)}: {id_val}")

        if changed and fix_mode:
            with open(jpath, "w", encoding="utf-8") as f:
                json.dump(doc, f, ensure_ascii=False, indent=2)
            fixed_files += 1

    print(f"QA Summary (fix_mode={fix_mode}, fixed_files={fixed_files}):")
    print(f"  Macro issues    : {len(macro_issues)}")
    print(f"  Slang issues    : {len(slang_issues)}")
    print(f"  Case issues     : {len(case_issues)}")
    print(f"  Non-ASCII issues: {len(non_ascii_issues)}")
    for lst in (macro_issues, slang_issues, case_issues, non_ascii_issues):
        for msg in lst[:25]:
            print("   !", msg)


if __name__ == "__main__":
    main()
