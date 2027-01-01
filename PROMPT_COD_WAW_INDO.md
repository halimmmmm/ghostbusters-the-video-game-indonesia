# Prompt Lengkap: Proyek Mod Subtitle Indonesia — Call of Duty: World at War (PC)

Salin dan tempel seluruh prompt di bawah ini di chat baru pada workspace proyek **CoD: WaW Indonesia** kamu.

---

```markdown
Saya ingin membangun proyek **Mod Subtitle Bahasa Indonesia untuk Call of Duty: World at War (PC / 2008)** dengan arsitektur *source-only repo* yang bersih, modular, ringan di Git, dan aman dari crash (meniru arsitektur proyek Ghostbusters Indonesia).

### 1. Prinsip & Struktur Folder Target
- `subtitles/` **[MASUK GIT]** — Sumber utama terjemahan dalam format JSON terstruktur, dibagi berdasarkan prioritas:
  - `01_cutscenes_intro/` — Subtitle briefing/cutscene video & opening/ending tiap misi (Pacific & Eastern Front).
  - `02_story_dialog/` — Seluruh dialog misi Campaign (Semper Fi, Little Resistance, Hard Landing, Vendetta, Their Land Their Blood, Burn 'em Out, Relentless, Blood and Iron, Ring of Steel, Eviction, Black Cats, Blowtorch & Corkscrew, Breaking Point, Heart of the Reich, Downfall), radio/komando skuad, dan callouts cerita.
  - `03_optional_ui_lore/` — Mode **Nazi Zombies** (*Nacht der Untoten*, *Verrückt*, *Shi No Numa*, *Der Riese*), *Death Cards*, deskripsi misi/intel/loading screen, serta petunjuk gameplay. **Tombol menu utama & tombol teknis** (*Solo*, *Cooperative*, *Multiplayer*, *Options*, *Controls*, *Save & Quit*, *Resume*, *Exit*, *Restart Level*) **dibiarkan Bahasa Inggris** agar navigasi tetap familier.
- `tools/` **[MASUK GIT]** — Skrip otomasi Python modular:
  - `tools/codwaw_format.py` — Parser, extractor, dan repacker/patcher untuk format arsip CoD: WaW (`.ff` FastFile dan/atau `.iwd` ZIP-based archive serta `.str` localized strings).
  - `tools/extract_subtitles.py` — Ekstrak seluruh string asli ke `orig/` dan pecah menjadi `subtitles/*.json` per misi/kategori.
  - `tools/qa_check.py` — Validator otomatis dengan mode `--fix` (lihat aturan QA di bawah).
  - `tools/status.py` — Dashboard progres persentase per kategori & per file.
  - `tools/build_mod.py` — Mengompilasi terjemahan dari `subtitles/*.json` ke `build/` secara aman tanpa mengubah file yang tidak diterjemahkan.
- `orig/` & `build/` **[WAJIB masuk `.gitignore`]** — File mentah hasil ekstrak dan file mod hasil build tidak boleh masuk Git agar ukuran repo tetap hanya beberapa MB.
- `GLOSSARY.md` — Kamus istilah militer Perang Dunia II, pangkat, nama tokoh, senjata ikonik, dan aturan gaya bahasa.
- `PANDUAN_PROYEK.md` — Panduan singkat fungsi tiap file untuk pengguna awam.
- `install_mod.bat` & `restore_backup.bat` — Installer 1-klik Windows (auto-elevate UAC Admin jika game di `Program Files`, membuat `.orig_backup` satu kali saja agar install ulang tidak menimpa file asli, atau instalasi aman ke folder `mods/` jika menggunakan mekanisme mod resmi).

---

### 2. Tahap 1 — Audit & Reverse Engineering (WAJIB SEBELUM TERJEMAH!)
Sebelum menerjemahkan satu baris pun, lakukan investigasi pada folder instalasi game CoD: WaW (tanyakan lokasi folder game jika belum ada di workspace):
1. **Inspeksi Struktur File Game:**
   - Cek isi `zone\english\` (file `.ff` / FastFile per misi seperti `mak.ff`, `pel1.ff`, `sniper.ff`, `ber1.ff`, `ber2.ff`, `ber3.ff`, `nazi_zombie_*.ff`, `common.ff`, `localized_common.ff`, dll.) dan `main\localized_english_iw*.iwd` (arsip `.iwd` berbasis ZIP).
   - Cek apakah teks subtitle & dialog berada di aset `localize` di dalam `.ff` (format header `IWffu100` / `IWff0100`, blok zlib) dan/atau di dalam `.iwd` (`localizedstrings\*.str`), serta cek apakah game sudah memiliki folder `mods\` atau Mod Tools (`raw\english\localizedstrings\`).
2. **Tentukan Metode Modding Terbaik & Teraman:**
   - Bandingkan dua opsi:
     - **Opsi A (Direct `.ff` / `.iwd` Patching + `.orig_backup`):** Langsung menyuntikkan/merepack string ke `zone\english\*.ff` atau `.iwd` tanpa perlu mengaktifkan menu Mods (achievement/save campaign tetap jalan normal seperti game asli).
     - **Opsi B (Folder `mods\CoDWaW_Indo\`):** Menggunakan `mod.ff` / `.iwd` di folder `mods\` (tidak menyentuh file asli, tetapi perlu diperhatikan apakah save campaign utama & achievement terpisah).
   - Jelaskan kelebihan/kekurangan dan pilih yang paling stabil setelah diuji.
3. **Verifikasi Round-Trip:**
   - Pastikan parser di `tools/codwaw_format.py` bisa membongkar dan membungkus ulang file target dengan **ukuran/struktur valid (atau hash bit-exact jika tanpa perubahan)** serta **terbukti tidak crash** saat diuji di game sebelum mulai menerjemahkan massal.

---

### 3. Aturan Bahasa, Terminologi Militer & QA (`GLOSSARY.md` & `qa_check.py`)
1. **Gaya Bahasa — EYD Luwes & Tone Militer PD II:**
   - Gunakan Bahasa Indonesia baku sesuai EYD/KBBI, namun luwes, tegas, dan natural seperti subtitle film perang (mis. *Saving Private Ryan* / *Band of Brothers* / *The Pacific*).
   - **Dilarang keras:** bahasa gaul/singkatan non-baku (`nggak`, `gak`, `udah`, `banget`, `bikin`, `gimana`, `aja`, `kalo`, `kayak`, `tuh`, `nih`), serta hindari terjemahan kaku/literal mesin.
   - **Sapaan & Register Karakter:**
     - **Front Pasifik (Marinir AS — Miller, Roebuck, Polonsky, Sullivan):** Tegas, ringkas, akrab antarsesama prajurit (`aku`/`kamu` atau `kita`, komandan ke bawahan memakai panggilan pangkat/nama, bawahan ke atasan memakai *"Pak"* / *"Sersan"*).
     - **Front Timur (Tentara Merah Soviet — Dimitri Petrenko, Viktor Reznov, Chernov):** Keras, berapi-api, penuh dendam/patriotisme (`Kawan` / `Kamerad` untuk *Comrade* sesuai konteks, *Fasis*/*Nazi*, gaya pidato Reznov harus terasa menggelegar).
2. **Istilah yang Diterjemahkan vs Dipertahankan:**
   - **Pangkat Militer:** Terjemahkan secara akurat ke padanan TNI/militer Indonesia yang baku (`Private` -> **Prajurit**, `Corporal` -> **Kopral**, `Sergeant` -> **Sersan**, `Commissar` -> **Komisar**, `Captain` -> **Kapten**, `General` -> **Jenderal**).
   - **Nama Diri, Unit, & Lokasi Sejarah (Tetap Bahasa Inggris / Nama Resmi):** `USMC`, `Marine Raiders`, `Red Army`, `Wehrmacht`, `Peleliu`, `Okinawa`, `Makin Atoll`, `Stalingrad`, `Seelow Heights`, `Berlin`, `Reichstag`, `Shuri Castle`, `Black Cats` (skuadron PBY Catalina).
   - **Senjata & Istilah Teknis Ikonik (Title Case Bahasa Inggris):** `M1 Garand`, `Thompson`, `MP40`, `PPSh-41`, `Mosin-Nagant`, `Browning`, `Flamethrower` (atau *penyembur api* dalam dialog biasa, konsisten), `Molotov Cocktail`, `Banzai`, `Artillery`, `Panzer`, `Panzerschreck`, `Ray Gun`, `Wunderwaffe DG-2`, `Perk-a-Cola`, `Mystery Box`, `Pack-a-Punch`, `Monkey Bomb`.
3. **Aturan Wajib `tools/qa_check.py` (Harus Lolos 0 Error Sebelum Build):**
   - **Keutuhan Kode Kontrol CoD Engine:** Jangan pernah menghapus, mengubah urutan, atau menerjemahkan:
     - Kode warna CoD: `^0` sampai `^9` (mis. `^1`, `^2`, `^3`, `^7`).
     - Placeholder & bind tombol: `&&1`, `&&2`, `&&3`, `[{+activate}]`, `[{+reload}]`, `[{+frag}]`, `[{+melee}]`, `[{+speed_throw}]`, `\n`.
   - **Keamanan Font (Pure ASCII):** Larang dan konversi otomatis (`--fix`) karakter Unicode yang berisiko menjadi kotak di font game (`—`, `–`, `…`, `“ ”`, `‘ ’` -> `-`, `...`, `"`, `'`).
   - **Anti-Slang & Typo Preposisi EYD:** Deteksi `dimana` -> `di mana`, `kemana` -> `ke mana`, `disini` -> `di sini`, `disana` -> `di sana`, `apapun` -> `apa pun`, `siapapun` -> `siapa pun`, `dari pada` -> `daripada`.
   - **Anti-Jebakan Terjemahan Mesin Militer:** Cek kesalahan klasik seperti `Cover me!` ≠ *"Tutupi aku!"* (harus *"Lindungi aku!"*), `Fire in the hole!` ≠ *"Api di lubang!"* (harus *"Awas granat!"* / *"Granat!"*), `Hold your fire!` ≠ *"Tahan apinya!"* (harus *"Jangan tembak!"*), `Watch your six!` ≠ *"Lihat angka enammu!"* (harus *"Awas belakang!"*), `Friendly fire` ≠ *"Api ramah"* (harus *"Tembakan kawan sendiri"*), `Dog tags` ≠ *"Label anjing"* (harus *"Kalung identitas"*), `Foxhole` ≠ *"Lubang rubah"* (harus *"Parit perlindungan"*).

---

### 4. Format Entri JSON (`subtitles/**/*.json`)
Setiap file JSON harus menyimpan metadata asal dan daftar entri:
```json
{
  "source_archive": "zone/english/ber1.ff",
  "internal_path": "localizedstrings/ber1.str",
  "entries": [
    {
      "index": 0,
      "key": "BER1_REZNOV_001",
      "category": "subtitle",
      "en": "^3Reznov^7: Their land, their blood!",
      "id": ""
    }
  ]
}
```
Baris yang `"id"`-nya kosong (`""`) otomatis tetap memakai teks `"en"` saat di-build.

---

### 5. Batasan Eksekusi (Hemat Token & Terkontrol)
- **Jangan langsung menerjemahkan sebelum Tahap 1 selesai:** Lakukan audit workspace + inspeksi file CoD: WaW terlebih dahulu, lalu presentasikan temuan format file (`.ff` / `.iwd` / `.str`) dan rencana implementasi kepada saya.
- **Hemat kuota/token:** Jangan spawn banyak subagent paralel; kerjakan ekstraksi, QA, dan build dengan skrip Python yang ringkas dan efisien.
- **Setiap milestone:** Selalu jalankan `qa_check.py` (0 error) -> `status.py` -> `build_mod.py` untuk memastikan build mod tetap valid dan siap diuji di dalam game.
```
