# Panduan Proyek Mod Subtitle Indonesia — Ghostbusters (2009)

Dokumen ini adalah **buku pegangan khusus pemula** supaya kamu paham cara kerja proyek ini dari nol, fungsi setiap folder & file, sampai langkah harian untuk mengedit, mengetes, dan menyimpan progres ke GitHub.

---

## 1. Gambaran Besar: Bagaimana Cara Kerja Mod Ini?

Bayangkan game **Ghostbusters (2009)** menyimpan seluruh teks dan subtitle di dalam dua **"kardus tersegel"**:
1. **`LANGUAGE.POD`** (ukuran ~9 MB) → berisi semua teks dialog *in-game*, menu, objektif, dan tutorial.
2. **`COMMON.POD`** (ukuran ~322 MB) → berisi seluruh aset game, termasuk 38 file subtitle video cutscene (`.subb`).

Karena file `.POD` tidak bisa dibuka langsung pakai Notepad, proyek ini membuat alur kerja otomatis seperti ini:

```text
[Folder Game Asli]
   (LANGUAGE.POD & COMMON.POD)
              │
              ▼  1. Dibongkar sekali di awal pakai: py tools\extract_subtitles.py
[Folder subtitles/]   ◄── TEMPAT UTAMA KITA KERJA (file .json yang mudah dibaca & diedit)
              │
              ▼  2. Dicek typo & EYD pakai: py tools\qa_check.py --fix
              │
              ▼  3. Dikemas & disegel ulang pakai: py tools\build_mod.py
[Folder build/]       ◄── Hasil akhir mod (LANGUAGE.POD & COMMON.POD versi Indonesia)
              │
              ▼  4. Dipasang ke game pakai klik 2x: install_mod.bat
[Game Siap Dimainkan dengan Subtitle Bahasa Indonesia!]
```

---

## 2. Fungsi Setiap File & Folder di Proyek Ini

### A. File Utama di Folder Depan
| Nama File | Fungsi (Bahasa Sederhana) | Perlu Diedit Manual? |
| :--- | :--- | :--- |
| **`PANDUAN_PROYEK.md`** | Buku panduan lengkap untuk pemula (file yang sedang kamu baca ini). | Tidak perlu |
| **`README.md`** | Ringkasan singkat & rapi tentang proyek ini (halaman depan yang tampil di GitHub). | Opsional |
| **`GLOSSARY.md`** | **Aturan gaya bahasa & kamus istilah resmi** kita (EYD luwes, Huruf Awal Kapital untuk istilah Inggris seperti `Proton Pack`, `Overheat`, `Franchise`, aturan `Mayor` → `Wali Kota`, `Vent`, dll.). | Ya, jika ada aturan/istilah baru |
| **`install_mod.bat`** | **Tombol Pasang Mod.** Klik 2x untuk menyalin hasil mod dari folder `build/` ke folder game. Otomatis meminta izin Administrator dan otomatis menyimpan *backup* file asli game (`.orig_backup`) agar 100% aman. | Tidak perlu |
| **`restore_backup.bat`** | **Tombol Kembalikan ke Original.** Klik 2x kapan saja jika ingin mencopot mod dan mengembalikan game ke Bahasa Inggris asli. | Tidak perlu |
| **`.gitignore`** | Daftar "file yang tidak boleh ikut di-upload ke GitHub" (seperti folder `build/` sebesar 316 MB, folder `orig/`, dan file sementara Python) agar repo GitHub tetap ringan dan rapi. | Tidak perlu |

---

### B. Folder `subtitles/` — Tempat Utama Terjemahan
Semua teks game yang sudah dibongkar disimpan rapi di sini dalam format **`.json`** dan dibagi menjadi 3 kelompok:

1. **`subtitles/01_fmv_cutscenes/` (38 file JSON — Sudah 100% selesai!)**
   * Berisi subtitle untuk **semua video cutscene (`.ogv`)** dari awal hingga tamat game.
   * Contoh: `gb01.json` (iklan TV pembuka & museum), `cs_fh1_01a.json` (cutscene awal di markas), `cs_cem_06.json` (cutscene pemakaman).
   * Di dalam file ini ada waktu muncul (`start_sec` & `end_sec`) dan 13 bahasa bawaan (`_orig_langs`) yang **tidak boleh diubah** — kita cukup isi kolom `"id"`.

2. **`subtitles/02_story_dialog/` (79 file JSON — Fokus utama kita!)**
   * Berisi seluruh percakapan saat bermain (*in-game*) yang dibagi per level/bab.
   * Biar tidak bingung membaca nama filenya, ini polanya:
     * **`*_diag.json`** (contoh: `firehouse_diag.json`, `hotel1a_diag.json`, `timessquare1_diag.json`) → Dialog cerita utama pada level tersebut.
     * **Nama level biasa** (contoh: `firehouse.json`, `hotel1a.json`, `timessquare1.json`) → Berisi campuran dialog tambahan, objektif misi (`objective`), dan tutorial (`tutorial`). Karena kita fokus ke subtitle dulu, yang diterjemahkan cukup entri dengan **`"category": "subtitle"`**.
     * **`fmv.json`** & **`cinemat.json`** → Teks dialog cutscene FMV dan cutscene *real-time* di dalam mesin game.
     * **`callouts.json`** & **`callouts_peter.json`** → Teriakan atau celotehan pendek saat bertarung (misalnya *"Awas!"*, *"Tembakan bagus!"*).
     * **`pickups.json`** → Rekaman dialog susulan/tambahan (*voice-over pickups*) para pengisi suara, **bukan** daftar item.
     * **`cs_*.json`** → Beberapa file cerminan cutscene spesifik level (misalnya `cs_hotel_elevators.json` yang berbagi dialog dengan `hotel1a.json`).

3. **`subtitles/03_optional_ui_lore/` (9 file JSON — Opsional untuk nanti)**
   * Berisi teks non-dialog kalau suatu saat ingin diterjemahkan juga:
     * `ui.json`, `ui_3w.json`, `ui_spark.json` → Teks tombol dan menu utama game.
     * `global.json` → Nama *checkpoint* & isi buku hantu **Tobin's Spirit Guide** (deskripsi hantu & barang terkutuk hasil *scan* PKE Meter).
     * `handbook.json` → Buku panduan senjata dan *upgrade Proton Pack*.
     * `achievements.json`, `stats.json`, `credits.json`, `legal.json` → Daftar piala/pencapaian, statistik, kredit pembuat game, dan teks hak cipta.

---

### C. Folder `tools/` — Mesin Otomatis (Script Python)
Kamu tidak perlu paham kode pemrogramannya; cukup tahu kegunaan masing-masing alat ini:

| Nama Script | Julukan Sederhana | Cara Pakai & Kegunaan |
| :--- | :--- | :--- |
| **`pod5_format.py`** | *Otak Format File* | Pustaka teknis untuk membaca & menulis file `.POD` dan `.subb` serta menghitung segel *checksum* CRC-32/MPEG-2 agar game tidak *crash*. **Tidak dijalankan langsung** (otomatis dipakai oleh script lain). |
| **`extract_subtitles.py`** | *Pembongkar Kardus* | Mengambil file asli dari folder game ke `orig/` dan membuat daftar `.json` di `subtitles/`. Cukup dijalankan **sekali di awal** (atau saat pindah PC baru). Aman dijalankan ulang karena tidak akan menghapus terjemahan `"id"` yang sudah ada. |
| **`qa_check.py`** | *Polisi Kualitas* | Mengecek seluruh hasil terjemahan secara otomatis: mendeteksi kata slang non-EYD (`nggak`, `udah`, `walikota`), istilah Inggris yang lupa huruf awal kapital, kode tombol `@@...@@` yang terhapus, serta tanda baca non-ASCII yang berisiko jadi kotak-kotak di *font* game. Jalankan: `py tools\qa_check.py --fix` |
| **`build_mod.py`** | *Tukang Kemas Mod* | Menggabungkan seluruh kolom `"id"` yang sudah diisi di `subtitles/` menjadi file `build/LANGUAGE.POD` dan `build/COMMON.POD` baru (cuma butuh ~1 detik!). Baris yang `"id"`-nya masih kosong otomatis tetap tampil Bahasa Inggris sehingga game **tidak pernah kosong/error**. Jalankan: `py tools\build_mod.py` |
| **`status.py`** | *Papan Skor Progres* | Menampilkan persentase progres terjemahan per folder dan per file. Jalankan: `py tools\status.py` |
| **`apply_poc_intro.py`** | *Arsip Sampel Awal* | Script lama yang dipakai waktu kita pertama kali membuat tes pembuka (Prolog + Misi 1) dan menyetel gaya bahasa. Hasilnya sudah masuk permanen ke file JSON. **Jangan dijalankan lagi** kalau kamu sudah mengedit manual `gb01.json` atau `firehouse_diag.json`, supaya editan manualmu tidak tertimpa balik. |
| **`__pycache__/`** | *Cache Python* | Folder sementara yang otomatis dibuat Python agar script berjalan lebih cepat. Abaikan saja (aman dihapus kapan pun). |

---

### D. Folder Otomatis Lainnya (Jangan Diedit Manual)
* **`orig/`** (`orig/world_en/` dan `orig/subb/`) → Salinan mentah file bahasa Inggris asli dari game. Dipakai oleh `build_mod.py` sebagai cetakan dasar. Jangan diubah-ubah.
* **`build/`** (`LANGUAGE.POD` & `COMMON.POD`) → File mod jadi hasil `build_mod.py` yang siap disalin ke folder game oleh `install_mod.bat`.

---

## 3. Cara Membaca & Mengedit File `.json` (Untuk Pemula)

Kalau kamu membuka salah satu file di folder `subtitles/`, isinya akan terlihat seperti ini:

```json
    {
      "line_no": 38,
      "key": "Diag_Ray_FH1_F_036",
      "category": "subtitle",
      "en": "The Sedgewick Hotel. It's the first place that little spud will go.",
      "id": "Sedgewick Hotel. Itu tempat pertama yang akan dituju si kentang kecil rakus itu."
    }
```

**4 Aturan Emas Biar File Tidak Error Saat Diedit:**
1. **Hanya edit teks di dalam `"id": "..."`** — jangan ubah `"key"`, `"line_no"`, `"index"`, `"en"`, `"start_hex"`, atau `"_orig_langs"`.
2. **Jangan hapus tanda koma `,` atau tanda kutip `"` di ujung baris.**
3. **Jika ingin menulis tanda petik dua di dalam kalimat terjemahan**, tambahkan garis miring terbalik `\"` (contoh: `"Dia adalah \"Teknisi\" baru kita."`) atau cukup pakai tanda petik tunggal `'...'`.
4. **Jangan ubah kode `@@...@@`** (contoh: `@@ItemMode1ButtonName@@`) karena game otomatis menggantinya dengan ikon tombol keyboard/stik saat dimainkan.

---

## 4. Alur Kerja Harian (Cukup 4 Langkah!)

Setiap kali ada tambahan atau perbaikan terjemahan, cukup lakukan urutan ini:

1. **Edit terjemahan** di file JSON dalam folder `subtitles/` (bisa manual atau minta bantuan AI di chat).
2. **Jalankan pemeriksa kualitas & kemas mod** lewat Terminal/PowerShell di folder proyek:
   ```powershell
   py tools\qa_check.py --fix
   py tools\build_mod.py
   py tools\status.py
   ```
3. **Pasang ke game:** Klik 2x **`install_mod.bat`** (klik **Yes** saat muncul jendela Administrator), lalu mainkan gamenya!
4. **Simpan progres ke GitHub** (opsional setiap selesai 1 bab/sesi):
   ```powershell
   git add -A
   git commit -m "feat: terjemahkan misi Times Square"
   git push
   ```

---

## 5. FAQ / Solusi Cepat Jika Ada Kendala

* **Tanya: Kok subtitle-nya tidak muncul pas main game?**
  * **Jawab:** Buka menu di dalam game **Options → Gameplay → Subtitles**, pastikan posisinya **ON**.
* **Tanya: Kalau nanti saya pindah PC / download ulang repo ini dari GitHub, kok folder `orig/` dan `build/` tidak ada?**
  * **Jawab:** Memang sengaja tidak di-upload ke GitHub karena ukurannya 316 MB. Cukup jalankan `py tools\extract_subtitles.py` (1 detik, otomatis membuat ulang `orig/` tanpa menghapus terjemahanmu), lalu jalankan `py tools\build_mod.py` dan `install_mod.bat`.
* **Tanya: Gimana kalau setelah edit manual, `build_mod.py` error atau game bermasalah?**
  * **Jawab:** Klik 2x **`restore_backup.bat`** agar game langsung kembali normal 100% ke Bahasa Inggris asli. Lalu jalankan `py tools\qa_check.py` untuk melihat baris JSON mana yang kurang tanda kutip/koma.
* **Tanya: Apakah file asli game saya aman?**
  * **Jawab:** 100% aman! Saat pertama kali kamu menjalankan `install_mod.bat`, file original sudah disalin menjadi `LANGUAGE.POD.orig_backup` dan `COMMON.POD.orig_backup` di folder instalasi game, dan tidak akan pernah ditimpa.
