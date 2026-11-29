"""
Builds the Indonesian Subtitle Mod for Ghostbusters: The Video Game (2009).

Reads translated JSON files from `subtitles/`, validates button macros (`@@...@@`),
reconstructs modified `.txt` and `.subb` files, and generates patched `LANGUAGE.POD`
and `COMMON.POD` inside `build/` with valid POD5 CRC-32/MPEG-2 checksums.
"""

from __future__ import annotations
import glob
import json
import os
import re
import sys
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from pod5_format import Pod5Archive, build_subb  # noqa: E402

DEFAULT_GAME_DIR = r"C:\Program Files (x86)\R.G. Mechanics\Ghostbusters - The Video Game"


def validate_macros(en_text: str, id_text: str, context: str) -> list[str]:
    warnings = []
    en_macros = re.findall(r"@@[^@]+@@", en_text)
    for m in en_macros:
        if m not in id_text:
            warnings.append(f"[PERINGATAN MACRO] {context}: macro tombol {m} hilang di terjemahan!")
    return warnings


def split_lines_preserve(raw: bytes) -> list[bytes]:
    """Split raw bytes into lines while preserving CRLF/LF/CR endings exactly."""
    lines: list[bytes] = []
    start = 0
    i = 0
    n = len(raw)
    while i < n:
        if raw[i] == 13:  # CR
            if i + 1 < n and raw[i + 1] == 10:  # CRLF
                lines.append(raw[start:i + 2])
                i += 2
                start = i
            else:  # lone CR
                lines.append(raw[start:i + 1])
                i += 1
                start = i
        elif raw[i] == 10:  # LF
            lines.append(raw[start:i + 1])
            i += 1
            start = i
        else:
            i += 1
    if start < n:
        lines.append(raw[start:n])
    return lines


def collect_txt_replacements(orig_en_dir: str, json_dirs: list[str]) -> tuple[dict[str, bytes], int, list[str]]:
    replacements: dict[str, bytes] = {}
    translated_lines = 0
    warnings: list[str] = []

    for jdir in json_dirs:
        if not os.path.exists(jdir):
            continue
        for jpath in sorted(glob.glob(os.path.join(jdir, "*.json"))):
            with open(jpath, "r", encoding="utf-8") as jf:
                doc = json.load(jf)

            internal_path = doc["internal_path"]
            base = os.path.basename(internal_path)
            orig_txt_path = os.path.join(orig_en_dir, base)
            if not os.path.exists(orig_txt_path):
                continue

            # Map line_no -> translated id string
            trans_by_lineno: dict[int, tuple[str, str, str]] = {}
            for item in doc.get("entries", []):
                id_val = (item.get("id") or "").strip()
                if id_val:
                    lno = int(item["line_no"])
                    trans_by_lineno[lno] = (item["key"], item["en"], id_val)

            if not trans_by_lineno:
                continue

            raw_bytes = open(orig_txt_path, "rb").read()
            # Preserve original bytes for untouched lines; only re-emit translated ids as UTF-8.
            lines = split_lines_preserve(raw_bytes)

            modified_this_file = False
            for idx, line in enumerate(lines):
                lno = idx + 1
                if lno not in trans_by_lineno:
                    continue
                expected_key, en_val, id_val = trans_by_lineno[lno]
                warnings.extend(validate_macros(en_val, id_val, f"{base}:{lno} ({expected_key})"))

                # Preserve original newline ending (\r\n, \n, or \r) and spacing after first comma.
                if line.endswith(b"\r\n"):
                    ending = b"\r\n"
                elif line.endswith(b"\n"):
                    ending = b"\n"
                elif line.endswith(b"\r"):
                    ending = b"\r"
                else:
                    ending = b""
                body = line[: len(line) - len(ending)] if ending else line
                comma_idx = body.find(b",")
                if comma_idx < 0:
                    continue
                prefix_key = body[:comma_idx]
                orig_rest = body[comma_idx + 1:]
                leading_ws_match = re.match(rb"^(\s*)", orig_rest)
                leading_ws = leading_ws_match.group(1) if leading_ws_match else b" "
                lines[idx] = prefix_key + b"," + leading_ws + id_val.encode("utf-8") + ending
                translated_lines += 1
                modified_this_file = True

            if modified_this_file:
                replacements[internal_path] = b"".join(lines)

    return replacements, translated_lines, warnings


def collect_subb_replacements(fmv_dir: str) -> tuple[dict[str, bytes], int]:
    replacements: dict[str, bytes] = {}
    translated_lines = 0
    if not os.path.exists(fmv_dir):
        return replacements, 0

    for jpath in sorted(glob.glob(os.path.join(fmv_dir, "*.json"))):
        with open(jpath, "r", encoding="utf-8") as jf:
            doc = json.load(jf)

        file_trans = sum(1 for item in doc.get("entries", []) if (item.get("id") or "").strip())
        if file_trans > 0:
            internal_path = doc["internal_path"]
            replacements[internal_path] = build_subb(doc)
            translated_lines += file_trans

    return replacements, translated_lines


def get_source_pod_path(game_dir: str, pod_name: str) -> str:
    """Always read from `.orig_backup` if mod is already installed in game_dir!"""
    backup_path = os.path.join(game_dir, f"{pod_name}.orig_backup")
    if os.path.exists(backup_path):
        return backup_path
    return os.path.join(game_dir, pod_name)


def main() -> None:
    t0 = time.perf_counter()
    game_dir = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_GAME_DIR
    orig_en_dir = os.path.join(PROJECT_ROOT, "orig", "world_en")
    fmv_dir = os.path.join(PROJECT_ROOT, "subtitles", "01_fmv_cutscenes")
    dialog_dir = os.path.join(PROJECT_ROOT, "subtitles", "02_story_dialog")
    ui_dir = os.path.join(PROJECT_ROOT, "subtitles", "03_optional_ui_lore")
    build_dir = os.path.join(PROJECT_ROOT, "build")
    os.makedirs(build_dir, exist_ok=True)

    txt_reps, txt_lines, warnings = collect_txt_replacements(orig_en_dir, [dialog_dir, ui_dir])
    subb_reps, subb_lines = collect_subb_replacements(fmv_dir)

    for w in warnings:
        print(w)

    print(f"Total terjemahan aktif:")
    print(f"  - Teks In-Game / Dialog (.txt): {txt_lines} baris di {len(txt_reps)} file")
    print(f"  - Video Cutscene FMV (.subb)  : {subb_lines} baris di {len(subb_reps)} file")

    # Build LANGUAGE.POD
    src_lang = get_source_pod_path(game_dir, "LANGUAGE.POD")
    out_lang = os.path.join(build_dir, "LANGUAGE.POD")
    print(f"\nMembuat {out_lang} (sumber: {os.path.basename(src_lang)})...")
    lang_pod = Pod5Archive(src_lang)
    n_lang = lang_pod.rebuild_patched(out_lang, txt_reps)
    print(f"  -> Selesai! ({n_lang} file diperbarui, ukuran {os.path.getsize(out_lang):,} bytes)")

    # Build COMMON.POD (only if at least 1 .subb has translations, or --force-common)
    if subb_reps or "--all" in sys.argv:
        src_common = get_source_pod_path(game_dir, "COMMON.POD")
        out_common = os.path.join(build_dir, "COMMON.POD")
        print(f"\nMembuat {out_common} (sumber: {os.path.basename(src_common)})...")
        common_pod = Pod5Archive(src_common)
        n_com = common_pod.rebuild_patched(out_common, subb_reps)
        print(f"  -> Selesai! ({n_com} file .subb diperbarui, ukuran {os.path.getsize(out_common):,} bytes)")

    dt = time.perf_counter() - t0
    print(f"\nBuild mod berhasil dalam {dt:.2f} detik! Jalankan 'install_mod.bat' untuk memasang ke game.")


if __name__ == "__main__":
    main()
