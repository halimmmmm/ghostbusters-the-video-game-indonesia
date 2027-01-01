---
description: Aturan spesifik proyek Mod Subtitle Indonesia untuk Ghostbusters: The Video Game (2009 PC).
---

# Aturan Proyek — Ghostbusters: The Video Game (2009) Indonesia

Proyek ini mengikuti pedoman umum di `../AGENTS.md`. Sebelum mengubah terjemahan atau skrip, baca juga `GLOSSARY.md` dan `PANDUAN_PROYEK.md` di folder ini.

## 1. Arsitektur & Batasan Engine (`POD5` & `.subb` v3)
- Arsip target: `LANGUAGE.POD` (`world\en\*.txt`) dan `COMMON.POD` (`data\subtitle\*.subb`) berformat **POD5** (uncompressed, 32-byte aligned, CRC-32/MPEG-2).
- Builder (`tools/build_mod.py`) bersifat *byte-preserving* (`split_lines_preserve()`) dan otomatis membaca `.orig_backup` dari folder instalasi game.
- Semua perubahan `.POD` & `.subb` v3 harus tetap menjaga integritas *round-trip*.

## 2. Batas Cakupan & Aturan Bahasa
- **Sengaja tetap Bahasa Inggris:** semua nama hantu/entitas, nama artefak terkutuk, judul bab/checkpoint, nama & kategori upgrade, tombol menu/sistem (*Start*, *Options*, *Save/Load*, *Back*, *Exit*, *Squad UI*), serta `ui_3w.json` (multiplayer PC).
- **Wajib Pure ASCII** (tanpa `—`, `–`, `…`, kutip lengkung) dan jaga 100% seluruh macro `@@...@@` (`@@newline@@`, `@@ItemMode1ButtonName@@`, dll.).
- Patuhi daftar istilah Title Case Inggris & pengecualian khusus di `GLOSSARY.md` (mis. `Mayor` → `Wali Kota`, `Cross the streams` → `menyilangkan aliran proton`, `Sap 'em, Cap 'em, and Trap 'em` → `Kuras, Jerat, dan Jebak`).

## 3. Alur Perintah Standar
```powershell
py tools\status.py
py tools\qa_check.py
py tools\build_mod.py
```
Pastikan `qa_check.py` menghasilkan **0 error** sebelum build dan instalasi lewat `install_mod.bat`.
