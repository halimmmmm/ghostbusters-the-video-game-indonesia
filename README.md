# Mod Subtitle Bahasa Indonesia — Ghostbusters: The Video Game (2009)

Workspace resmi pembuatan mod subtitle Bahasa Indonesia (sesuai EYD yang luwes & natural ala subtitle film resmi) untuk **Ghostbusters: The Video Game (Original 2009 PC)**.

---

## Struktur Folder

* `subtitles/01_fmv_cutscenes/` — **38 file JSON** (448 baris) untuk subtitle video cutscene pre-render (`.subb` di dalam `COMMON.POD`).
* `subtitles/02_story_dialog/` — **79 file JSON** (~11.480 baris dialog cerita) dari `world\en\*.txt` di dalam `LANGUAGE.POD`.
* `subtitles/03_optional_ui_lore/` — Menu UI, *Tobin's Spirit Guide* (`global.json`), & buku peralatan (`handbook.json`) jika nanti ingin ikut diterjemahkan.
* `orig/` — Salinan mentah file original bahasa Inggris (jangan diubah; dipakai sebagai referensi otomatis saat *build*).
* `build/` — Hasil *compile* file `LANGUAGE.POD` dan `COMMON.POD` yang siap dipasang ke folder game.
* `tools/` — Script Python untuk ekstrak, cek progres, dan *repack* arsip `POD5`/`.subb`.

---

## Cara Pakai Cepat

### 1. Cek Progres Terjemahan
```powershell
py tools\status.py
```

### 2. Build File Mod (`LANGUAGE.POD` & `COMMON.POD`)
Setiap selesai mengedit kolom `"id"` di file JSON dalam folder `subtitles/`, jalankan:
```powershell
py tools\build_mod.py
```
*(Otomatis mengecek variabel tombol `@@...@@` dan menghitung ulang checksum CRC-32/MPEG-2).*

### 3. Pasang ke Game / Kembalikan ke Original
* Klik 2x **`install_mod.bat`** — otomatis meminta izin Administrator, mem-*backup* file asli game ke `.orig_backup` (hanya sekali supaya 100% aman), lalu menyalin mod ke folder game.
* Klik 2x **`restore_backup.bat`** — mengembalikan game ke Bahasa Inggris asli kapan saja.
* **Penting di dalam game:** Buka menu **Options -> Gameplay -> Subtitles: ON**.

---

## Aturan Terjemahan & Glosarium Konsisten

1. **Jangan ubah kode macro `@@...@@`** (contoh: `@@ItemMode1ButtonName@@`) karena akan diganti otomatis oleh game menjadi ikon tombol keyboard/mouse/controller.
2. **Pertahankan istilah ikonik Ghostbusters** agar tetap keren dan tidak kaku:
   * *Proton Pack*, *Proton Stream*, *Capture Stream*, *Slam*, *Slam Meter*
   * *Ghost Trap*, *P.K.E. Meter*, *Containment Unit* / *Containment Grid*
   * *Ecto-1*, *Ecto-8*, *Stay Puft*, *Slimer*, *Gozer*
3. **Gaya Bahasa:** Sesuai EYD (ejaan baku seperti *tidak*, *sudah*, *sangat*, tanpa singkatan slang), namun tetap mengalir luwes dan tidak kaku seperti subtitle film resmi. Lihat daftar lengkap istilah asli yang dipertahankan di `GLOSSARY.md`.
