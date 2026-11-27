"""
Extracts all English subtitles & localization strings from Ghostbusters: The Video Game (2009)
into clean, structured JSON files for Indonesian translation.

 Safe re-run behavior:
- Existing Indonesian translations (`"id"`) are NEVER overwritten if you re-run this script!
"""

from __future__ import annotations
import json
import os
import re
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from pod5_format import Pod5Archive, parse_subb  # noqa: E402

DEFAULT_GAME_DIR = r"C:\Program Files (x86)\R.G. Mechanics\Ghostbusters - The Video Game"

# Unused dev/prototype/console-only files in LANGUAGE.POD that are never shown on PC campaign
DEV_OR_CONSOLE_PATTERNS = (
    r"^0.*",
    r".*test\.txt$",
    r".*_demo\.txt$",
    r"^demo_.*",
    r".*_360\.txt$",
    r".*_ps3\.txt$",
    r".*_xlast\.txt$",
    r"^whitebox_.*",
    r"^scripting_lesson_.*",
    r"^healthmeterdemo\.txt$",
    r"^pc_installer\.txt$",
    r"^physics\.txt$",
)

UI_OR_LORE_FILES = {
    "ui.txt",
    "ui_3w.txt",
    "ui_spark.txt",
    "global.txt",
    "handbook.txt",
    "achievements.txt",
    "credits.txt",
    "legal.txt",
    "stats.txt",
}


def classify_line(filename: str, key: str) -> str:
    kl = key.lower()
    fl = filename.lower()
    if (
        kl.startswith("diag_")
        or kl.startswith("peck_")
        or "_diag" in fl
        or fl in ("fmv.txt", "cinemat.txt", "callouts.txt", "callouts_peter.txt", "pickups.txt", "npc_interactions.txt", "splits.txt", "redfly_vo.txt")
    ):
        return "subtitle"
    if kl.startswith("obj"):
        return "objective"
    if "tutorial" in kl:
        return "tutorial"
    if kl.startswith("pke_"):
        return "pke_scan"
    return "ui_or_other"


def is_dev_or_console_file(basename: str) -> bool:
    bl = basename.lower()
    return any(re.match(pat, bl) for pat in DEV_OR_CONSOLE_PATTERNS)


def load_existing_translations(json_path: str, key_field: str) -> dict:
    if not os.path.exists(json_path):
        return {}
    try:
        with open(json_path, "r", encoding="utf-8") as f:
            doc = json.load(f)
        return {
            str(item[key_field]): item.get("id", "")
            for item in doc.get("entries", [])
            if item.get("id", "").strip()
        }
    except Exception:
        return {}


def main() -> None:
    game_dir = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_GAME_DIR
    lang_pod_path = os.path.join(game_dir, "LANGUAGE.POD")
    common_pod_path = os.path.join(game_dir, "COMMON.POD")

    if not os.path.exists(lang_pod_path) or not os.path.exists(common_pod_path):
        raise FileNotFoundError(f"Could not find LANGUAGE.POD or COMMON.POD in {game_dir}")

    orig_en_dir = os.path.join(PROJECT_ROOT, "orig", "world_en")
    orig_subb_dir = os.path.join(PROJECT_ROOT, "orig", "subb")
    fmv_out_dir = os.path.join(PROJECT_ROOT, "subtitles", "01_fmv_cutscenes")
    dialog_out_dir = os.path.join(PROJECT_ROOT, "subtitles", "02_story_dialog")
    ui_out_dir = os.path.join(PROJECT_ROOT, "subtitles", "03_optional_ui_lore")

    for d in (orig_en_dir, orig_subb_dir, fmv_out_dir, dialog_out_dir, ui_out_dir):
        os.makedirs(d, exist_ok=True)

    # 1. Extract 38 FMV cutscene .subb files from COMMON.POD
    print("Membaca COMMON.POD untuk mengekstrak 38 file subtitle video (.subb)...")
    common_pod = Pod5Archive(common_pod_path)
    subb_entries = [e for e in common_pod.entries if e.name.lower().endswith(".subb")]
    total_subb_lines = 0
    for entry in sorted(subb_entries, key=lambda x: x.name.lower()):
        raw = common_pod.read_entry(entry)
        base = os.path.splitext(os.path.basename(entry.name))[0]
        with open(os.path.join(orig_subb_dir, f"{base}.subb"), "wb") as bf:
            bf.write(raw)

        parsed = parse_subb(raw)
        parsed["source_pod"] = "COMMON.POD"
        parsed["internal_path"] = entry.name

        out_json = os.path.join(fmv_out_dir, f"{base}.json")
        existing = load_existing_translations(out_json, "index")
        for item in parsed["entries"]:
            idx_str = str(item["index"])
            if idx_str in existing:
                item["id"] = existing[idx_str]

        with open(out_json, "w", encoding="utf-8") as jf:
            json.dump(parsed, jf, ensure_ascii=False, indent=2)
        total_subb_lines += len(parsed["entries"])

    print(f"  -> Berhasil ekstrak {len(subb_entries)} file FMV cutscene ({total_subb_lines} baris dialog).")

    # 2. Extract world\en\*.txt files from LANGUAGE.POD
    print("Membaca LANGUAGE.POD untuk mengekstrak file teks bahasa Inggris (world\\en\\*.txt)...")
    lang_pod = Pod5Archive(lang_pod_path)
    en_entries = [e for e in lang_pod.entries if e.name.lower().startswith("world\\en\\")]

    story_file_count = 0
    story_subtitle_lines = 0
    story_other_lines = 0
    ui_file_count = 0
    skipped_dev_count = 0

    for entry in sorted(en_entries, key=lambda x: x.name.lower()):
        raw = lang_pod.read_entry(entry)
        base = os.path.basename(entry.name)
        stem = os.path.splitext(base)[0]

        # Save untouched raw file for lossless line-by-line reconstruction
        with open(os.path.join(orig_en_dir, base), "wb") as tf:
            tf.write(raw)

        if is_dev_or_console_file(base):
            skipped_dev_count += 1
            continue

        text = raw.decode("utf-8", errors="replace")
        target_dir = ui_out_dir if base.lower() in UI_OR_LORE_FILES else dialog_out_dir
        out_json = os.path.join(target_dir, f"{stem}.json")
        existing = load_existing_translations(out_json, "line_no")

        items = []
        includes = []
        for line_no, raw_line in enumerate(text.splitlines(), start=1):
            stripped = raw_line.strip()
            if not stripped or stripped.startswith("//"):
                continue
            if stripped.startswith("#include"):
                includes.append(stripped)
                continue
            if "," not in raw_line:
                continue

            key, val = raw_line.split(",", 1)
            key_clean = key.strip()
            # Keep leading space info implicitly when rebuilding; strip outer whitespace for clean editing
            en_val = val.strip()
            cat = classify_line(base, key_clean)
            macros = re.findall(r"@@[^@]+@@", en_val)

            item = {
                "line_no": line_no,
                "key": key_clean,
                "category": cat,
                "en": en_val,
                "id": existing.get(str(line_no), ""),
            }
            if macros:
                item["macros"] = macros
            items.append(item)

            if target_dir == dialog_out_dir:
                if cat == "subtitle":
                    story_subtitle_lines += 1
                else:
                    story_other_lines += 1

        if not items:
            # e.g. wrapper files that only have #include "firehouse.txt"
            continue

        doc = {
            "source_pod": "LANGUAGE.POD",
            "internal_path": entry.name,
            "includes": includes,
            "count": len(items),
            "entries": items,
        }
        with open(out_json, "w", encoding="utf-8") as jf:
            json.dump(doc, jf, ensure_ascii=False, indent=2)

        if target_dir == dialog_out_dir:
            story_file_count += 1
        else:
            ui_file_count += 1

    print(f"  -> Story/Dialog: {story_file_count} file JSON ({story_subtitle_lines} baris subtitle + {story_other_lines} baris objektif/tutorial).")
    print(f"  -> Opsional UI/Lore: {ui_file_count} file JSON.")
    print(f"  -> Diabaikan (file test developer / konsol Xbox/PS3): {skipped_dev_count} file.")
    print("Selesai! Semua teks siap diterjemahkan di folder 'subtitles/'.")


if __name__ == "__main__":
    main()
