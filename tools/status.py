"""
Displays translation progress per folder and file for the Ghostbusters (2009) Indonesian Subtitle Mod.
"""

from __future__ import annotations
import glob
import json
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def scan_folder(rel_dir: str, only_subtitle_cat: bool = False) -> tuple[int, int, int, list[tuple[str, int, int]]]:
    folder = os.path.join(PROJECT_ROOT, rel_dir)
    if not os.path.exists(folder):
        return 0, 0, 0, []

    total_files = 0
    done_lines = 0
    total_lines = 0
    details = []

    for jpath in sorted(glob.glob(os.path.join(folder, "*.json"))):
        doc = json.load(open(jpath, encoding="utf-8"))
        entries = doc.get("entries", [])
        if only_subtitle_cat and entries and "category" in entries[0]:
            entries = [e for e in entries if e.get("category") == "subtitle"]
        if not entries:
            continue
        total_files += 1
        f_total = len(entries)
        f_done = sum(
            1
            for e in entries
            if not (e.get("en") or "").strip() or (e.get("id") or "").strip()
        )
        total_lines += f_total
        done_lines += f_done
        if f_done > 0:
            details.append((os.path.basename(jpath), f_done, f_total))

    return total_files, done_lines, total_lines, details


def main() -> None:
    print("=================================================================")
    print("   STATUS PROGRES MOD SUBTITLE INDONESIA - GHOSTBUSTERS (2009)")
    print("=================================================================")

    sections = [
        ("1. Video Cutscene FMV (.subb)", "subtitles/01_fmv_cutscenes", False),
        ("2. Subtitle Dialog Cerita (.txt)", "subtitles/02_story_dialog", True),
        ("3. Opsional UI & Buku Hantu", "subtitles/03_optional_ui_lore", False),
    ]

    grand_done = 0
    grand_total = 0
    for label, rel, sub_only in sections:
        fcnt, done, tot, det = scan_folder(rel, sub_only)
        pct = (done / tot * 100.0) if tot else 0.0
        if "Opsional" not in label:
            grand_done += done
            grand_total += tot
        print(f"\n{label} ({fcnt} file):")
        print(f"  Progres: {done:,} / {tot:,} baris ({pct:.1f}%)")
        for fname, fd, ft in det:
            print(f"    - {fname:<28}: {fd:>4} / {ft:<4} ({fd/ft*100:.0f}%)")

    gpct = (grand_done / grand_total * 100.0) if grand_total else 0.0
    print("\n-----------------------------------------------------------------")
    print(f"TOTAL SUBTITLE UTAMA (FMV + Dialog): {grand_done:,} / {grand_total:,} baris ({gpct:.1f}%)")
    print("=================================================================")


if __name__ == "__main__":
    main()
