# Template Arsitektur & Metode Mod Subtitle Indonesia

Dokumen ini merangkum struktur proyek dan metode kerja (*pipeline*) dari proyek **Ghostbusters: The Video Game (2009) Indonesia** agar bisa langsung dipakai ulang sebagai *blueprint* untuk proyek mod subtitle lain (misalnya **BioShock 2 Indonesia** atau game PC lainnya yang ukuran file arsipnya besar, hingga ratusan MB – beberapa GB).

---

## 1. Prinsip Utama Arsitektur

1. **Pisahkan Data Teks dari File Arsip Game (Source-Only Repo):**
   - Yang disimpan di Git **hanya** file teks terjemahan (`subtitles/*.json`), skrip otomasi (`tools/*.py`), dokumentasi, dan installer `.bat`.
   - File asli game (`orig/`) dan hasil kompilasi mod (`build/`) **wajib masuk `.gitignore`** sehingga ukuran repositori tetap ringan (hanya beberapa MB), meskipun ukuran file hasil build mencapai 330 MB hingga 2 GB+.
2. **Single Source of Truth (`subtitles/*.json`):**
   - Semua pengeditan teks hanya dilakukan di file JSON, tidak pernah mengedit file biner atau `.txt` mentah hasil ekstrak secara langsung.
   - Baris yang kolom `"id"`-nya masih kosong (`""`) otomatis dibiarkan menggunakan teks asli (`"en"`), sehingga mod tetap aman diuji pada progres 10%, 50%, maupun 100%.
3. **Byte-Preserving & Streaming Build:**
   - Skrip builder membaca file asli game (atau otomatis membaca `.orig_backup` jika mod sudah terpasang), lalu menyuntikkan hanya teks yang berubah sambil mempertahankan byte asli baris/aset lain agar tidak merusak *encoding*, *line-ending*, atau struktur biner game.
4. **Backup Sekali Seumur Hidup (`.orig_backup`):**
   - Installer membuat cadangan `*.orig_backup` **hanya jika belum ada**, sehingga pemasangan ulang versi mod terbaru tidak akan pernah menimpa file asli game.

---

## 2. Struktur Folder Proyek

```text
Nama-Proyek-Mod-Indonesia/
├── subtitles/                  # [MASUK GIT] Sumber utama terjemahan (JSON ringan)
│   ├── 01_cutscenes/           # Prioritas 1: Subtitle cutscene / FMV / intro-ending
│   ├── 02_story_dialog/        # Prioritas 2: Dialog cerita, radio, audio diary, callouts
│   └── 03_optional_ui_lore/    # Prioritas 3: Lore, panduan/codex, UI opsional
│
├── tools/                      # [MASUK GIT] Toolkit otomasi Python
│   ├── <format>_format.py      # Parser & repacker/patcher format arsip game
│   ├── extract_subtitles.py    # Ekstrak file asli game -> orig/ & subtitles/*.json
│   ├── qa_check.py             # Validator otomatis (tag game, EYD, slang, ASCII, istilah)
│   ├── status.py               # Dashboard progres persentase per kategori & per file
│   └── build_mod.py            # Menyuntikkan subtitles/*.json ke file ori -> build/
│
├── orig/                       # [DI-.gitignore] Salinan mentah hasil ekstrak dari game asli
├── build/                      # [DI-.gitignore] Output file mod siap pasang (bisa 300 MB - 2 GB+)
│
├── GLOSSARY.md                 # Kamus istilah, gaya bahasa (EYD Luwes), aturan UI vs dialog
├── PANDUAN_PROYEK.md           # Penjelasan fungsi tiap file untuk pengguna awam
├── install_mod.bat             # Installer 1-klik (auto-UAC Admin + backup .orig_backup)
├── restore_backup.bat          # 1-klik kembalikan game ke kondisi orisinal
└── .gitignore                  # Abaikan orig/, build/, __pycache__/, *.orig_backup
```

### Format Standar Entri JSON (`subtitles/**/*.json`)

```json
{
  "source_archive": "NAMA_ARSIP_ASLI",
  "internal_path": "path/internal/di/dalam/game",
  "count": 1,
  "entries": [
    {
      "line_no": 42,
      "key": "ID_DIALOG_UNIK",
      "category": "subtitle",
      "en": "Original English line with @@macro@@ or %s",
      "id": "Terjemahan Bahasa Indonesia dengan @@macro@@ atau %s"
    }
  ]
}
```

---

## 3. Metode & Alur Kerja (Pipeline 5 Tahap)

### Tahap 1 — Reverse Engineering & Uji *Round-Trip* (Bit-Exact)
- Analisis struktur file arsip/paket game dan buat `tools/<format>_format.py`.
- Uji bongkar → bungkus ulang tanpa mengubah teks apa pun.
- Pastikan hasil bungkus ulang **100% identik (SHA-256 sama persis)** dengan file asli game (atau terverifikasi jalan mulus di dalam game) sebelum mulai menerjemahkan.

### Tahap 2 — Ekstraksi & Pemisahan Prioritas (`extract_subtitles.py`)
- Ekstrak seluruh teks asli ke `orig/` (sebagai referensi mentah) dan konversi menjadi `subtitles/01_*`, `02_*`, `03_*`.
- Jika migrasi dari proyek lama yang sudah ada terjemahannya, buat skrip migrasi sekali pakai untuk memetakan terjemahan lama ke kolom `"id"` di JSON baru tanpa menghilangkan progres yang sudah ada.

### Tahap 3 — Aturan Bahasa (`GLOSSARY.md`) & Translasi Bertahap
- **Gaya Bahasa:** EYD Luwes (baku namun alami seperti subtitle film/Netflix; hindari bahasa terlalu kaku/literal dan hindari slang tidak baku seperti `nggak`, `udah`, `banget`, `bikin`, `gimana`, `aja`).
- **Istilah Khusus:** Pertahankan istilah ikonik/nama diri/nama alat/nama lokasi dalam Title Case Bahasa Inggris sesuai kesepakatan di `GLOSSARY.md`.
- **UI & Tombol Teknis:** Pisahkan dengan jelas mana yang diterjemahkan (subtitle & deskripsi lore) dan mana yang dibiarkan Bahasa Inggris (tombol menu seperti *Start*, *Options*, *Save/Load*, *Back*, *Exit*).

### Tahap 4 — Automated QA (`qa_check.py`)
Validasi otomatis yang wajib lolos **0 error** sebelum build:
1. **Keutuhan Tag/Macro Game:** Semua placeholder/tag (`@@...@@`, `%s`, `%d`, `<font>`, `[tag]`, `\n`) di `en` harus ada persis di `id`.
2. **Keamanan Font (Pure ASCII):** Blokir/otomatis ubah (`--fix`) tanda baca Unicode yang sering jadi kotak `□` di bitmap font game lawas (`—`, `–`, `…`, `“ ”`, `‘ ’` → `-`, `...`, `"`, `'`).
3. **Anti-Slang & Typo EYD:** Deteksi otomatis slang (`nggak`, `udah`, `walikota`, dll.) dan typo preposisi (`dimana` → `di mana`, `kemana` → `ke mana`, `disini` → `di sini`, `apapun` → `apa pun`, `dari pada` → `daripada`).
4. **Penegakan Title Case & Anti-Jebakan Terjemahan Mesin:** Deteksi konsistensi istilah dari `GLOSSARY.md` serta jebakan terjemahan literal khas mesin.

### Tahap 5 — Build Cepat & Distribusi Ringan
- Jalankan `build_mod.py` → menghasilkan file mod di `build/` langsung dari file ori / `.orig_backup`.
- Untuk proyek berarsip besar seperti **BioShock 2 (~2 GB)**:
  - **Saat pengembangan (GitHub):** Cukup simpan JSON + `tools/` + `.bat` (hanya beberapa MB).
  - **Saat rilis ke publik:** Gunakan `build_mod.py` sebagai *local patcher* (bisa dibungkus jadi `.exe` ringan), **atau** hasilkan file patch delta biner menggunakan **`xdelta3`** (file 2 GB yang hanya berubah teksnya biasanya menyusut menjadi patch 1–5 MB saja).

---

## 4. Prompt Siap Pakai (Copy-Paste untuk Proyek BioShock 2 Indonesia)

Salin dan tempel prompt di bawah ini di chat baru pada workspace proyek **BioShock 2 Indonesia** kamu:

```markdown
Saya ingin merestrukturisasi proyek Mod Subtitle BioShock 2 Indonesia di workspace ini agar mengikuti arsitektur yang bersih, modular, dan ringan di Git (seperti pola source-only repo + local patcher).

### Tujuan Utama
Saat ini ukuran mod saya sekitar ~2 GB karena masih menyimpan/mengolah file paket game berukuran besar secara langsung. Saya ingin mengubah struktur kodenya menjadi pola berikut:

1. **Struktur Folder Target:**
   - `subtitles/` (MASUK GIT) — Semua teks terjemahan disimpan sebagai JSON ringan, dipisah berdasarkan prioritas:
     - `01_cutscenes/` (cutscene/video jika ada)
     - `02_story_dialog/` (dialog cerita, radio, audio diary)
     - `03_optional_ui_lore/` (lore, deskripsi plasmid/gene tonic/senjata, tutorial — tombol menu teknis seperti Start/Options/Save/Load/Exit dibiarkan Bahasa Inggris)
   - `tools/` (MASUK GIT) — Skrip Python modular:
     - `tools/<format>_format.py`: parser & repacker/patcher format file BioShock 2 (wajib verifikasi round-trip bit-exact atau aman tanpa merusak aset/encoding).
     - `tools/extract_subtitles.py`: ekstrak teks dari file game asli ke `orig/` dan `subtitles/*.json`.
     - `tools/qa_check.py`: validator otomatis dengan mode `--fix` (cek keutuhan tag/variabel game, karakter non-ASCII aman font, anti-slang, typo preposisi EYD seperti `dimana`->`di mana`, konsistensi Title Case istilah, dan jebakan terjemahan literal).
     - `tools/status.py`: dashboard progres persentase per folder dan per file.
     - `tools/build_mod.py`: membaca dari file asli game (atau `.orig_backup`), menyuntikkan terjemahan dari `subtitles/*.json` secara byte-preserving/streaming, dan menulis hasil ke `build/`.
   - `orig/` dan `build/` (DI-`.gitignore`) — Tidak boleh masuk Git agar repo tetap ringan (beberapa MB saja).
   - `GLOSSARY.md` — Kamus istilah BioShock 2 (EYD Luwes, istilah ikonik tetap Bahasa Inggris dalam Title Case seperti Rapture, Big Daddy, Little Sister, ADAM, EVE, Plasmid, Gene Tonic, Bathysphere, dll.).
   - `PANDUAN_PROYEK.md` — Panduan singkat fungsi tiap file untuk pemula.
   - `install_mod.bat` & `restore_backup.bat` — Installer 1-klik Windows dengan auto-elevate UAC Admin dan pembuatan `.orig_backup` satu kali (tidak menimpa backup asli saat install ulang).

2. **Aturan Penting:**
   - **Audit dulu workspace ini sebelum mengubah apa pun!** Cek file apa saja yang sudah ada, di mana lokasi folder instalasi game BioShock 2, format file subtitle yang dipakai (mis. `.int`, `.lbf`, `.bsm`, `.upk`), dan progres terjemahan yang sudah saya kerjakan agar **0% progres lama yang hilang** (semua terjemahan lama wajib dimigrasikan otomatis ke `subtitles/*.json`).
   - **Jelaskan strategi ukuran file ~2 GB:** Cek file mana saja yang sebenarnya perlu dipatch dan apakah kita cukup mempatch file teks/paket tertentu saja atau perlu local patcher + opsi rilis delta patch (`xdelta3`).
   - **Hemat kuota/token:** Jangan spawn banyak subagent paralel; kerjakan dengan skrip Python yang ringkas dan efisien.
   - **Sajikan rencana migrasi dulu** sebelum memindahkan/menghapus file lama.
```
