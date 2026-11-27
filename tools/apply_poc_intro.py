"""
Applies the Indonesian Proof-of-Concept (PoC) translation using:
- Standard EYD spelling with natural, fluent cinema-subtitle phrasing (not stiff, no slang contractions)
- Original English Ghostbusters/technical terms preserved (Franchise, Proton Pack, Capture Stream, Cadet, etc.)
"""

from __future__ import annotations
import json
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


GB01_ID = {
    0: "Apakah Anda terganggu oleh suara-suara aneh di malam hari?",
    1: "Apakah Anda merasakan hawa mencekam di ruang bawah tanah atau loteng?",
    2: "Pernahkah Anda atau keluarga Anda melihat Spook, Specter, atau hantu secara langsung?",
    3: "Jika jawabannya ya, jangan tunggu satu menit pun lagi.",
    4: "Segera angkat telepon dan hubungi para profesional!",
    5: "Hubungi...",
    6: "Ghostbusters! Kami siap mempercayai Anda!",
    7: "Franchise segera tersedia! Hubungi kami untuk info selengkapnya.",
    8: "Oh! Russell! Hei, Kawan. Kamu sedang di dekat East Wing?",
    9: "Ya.",
    10: "D-d-di dekat pameran Gozer yang baru itu?",
    11: "Iya. Memangnya kenapa?",
    12: "Ada sesuatu yang sedang mengarah ke tempatmu!",
    13: "Tunggu. Aku mendengar sesuatu. Aku akan memeriksanya.",
    14: "Mau dengar sesuatu yang benar-benar menyeramkan? Aku baru saja membaca tentang Shandor, orang yang menyumbangkan sebagian besar koleksi Gozer itu. Dia mendalami okultisme. Tahu kan, hal-hal supranatural. Orang yang aneh!",
    15: "Ahhh!",
    16: "Emmm, bagaimana kalau kita bicarakan itu lain waktu saja? Kapan pun selain sekarang.",
    17: "Ahhh!",
    18: "Hei, Anda tidak boleh berada di sini! Berhenti!",
    19: "Ahhhhhhh!",
    20: "Ghostbusters di sini. Apakah gangguan Anda berupa Apparition, Poltergeist, Phantasm, Wraith, Banshee, Demon, Specter, arwah penasaran, atau...",
    21: "Apa? Tidak, kami tidak memanggil arwah anggota keluarga yang sudah meninggal lalu menangkapnya hanya agar Anda bisa menanyakan kombinasi brankas...",
    22: "Ya, terserah Anda sajalah, Bung.",
}

GB02_ID = {
    0: "Kali ini bukan ulahku, aku berani sumpah.",
}

CS_FH1_01A_ID = {
    0: "Hei! Ini dia Cadet baru kita. Selamat bergabung!",
    1: "Ini mungkin akan sedikit berbahaya.",
    2: "Bagus. Bahaya adalah hidup kita.",
    3: "Kita mulai dari kapasitas lima puluh persen. Itu seharusnya bisa menekan risiko luka bakar atau kerusakan jaringan seminimal mungkin.",
    4: "Hei. Kalau kamu mau membakar jaringan tubuh seseorang, lakukan saja pada anak baru ini. Jangan gunakan Ray. Hipotek gedung kita atas nama dia.",
    5: "Kurasa dia benar. Ngomong-ngomong, siapa namamu tadi, Nak?",
    6: "Jangan pakai nama, Ray. Aku tidak ingin terlalu terikat dengan anak ini. Sekadar berjaga-jaga. Kamu masih ingat apa yang terjadi pada orang terakhir?",
    7: "Setelannya sudah pas dan siap beraksi.",
    8: "Kamu mungkin akan merasakan sedikit sengatan kecil.",
    9: "Bagus. Kami telah menyempurnakan program pelatihan yang lengkap dan ketat untuk mengajarkan semua fungsi dasar peralatanmu.",
    10: "Memang butuh waktu untuk menguasai keahlian melempar tingkat master, tapi hasilnya jelas sepadan dengan usahanya.",
    11: "Apakah itu ulah kita?",
    12: "Kurasa bukan.",
    13: "Ray?",
    14: "Pasti semacam gelombang energi Psi. Sangat besar!",
    15: "Guncangan nekromantik terpusat berskala besar, setidaknya Class tujuh atau lebih.",
    16: "Setuju. Kita perlu memeriksa pengukuran EMF sekarang juga.",
    17: "Aku sudah tahu jawabannya, tapi tetap ingin bertanya... apakah level tujuh, eh, apa pun itu tadi... buruk? Atau sangat buruk?",
    18: "Dalam skala satu sampai sepuluh, menurutku...",
    19: "Biar kutebak. Pasti tujuh.",
    20: "Anggap saja kita akan sangat sibuk sebentar lagi.",
}

CS_FH1_02_ID = {
    0: "Ke mana tujuan kita, Ray?",
    1: "Sedgewick Hotel. Itu tempat pertama yang akan dituju si kentang kecil rakus itu.",
    2: "Benar. Kembali ke titik manifestasi awalnya.",
    3: "Hidangan prasmanan di sana memang luar biasa enak.",
    4: "Memang luar biasa. Saat Winston pulang dari opera nanti, sampaikan undangan untuk bergabung di meja kita di Sedgewick.",
    5: "Hei, kamu! Giliranmu beraksi, Kawan! Pelatihan malam ini langsung terjun di lapangan. Usahakan jangan menghancurkan terlalu banyak ikon kota Manhattan...",
    6: "...karena itu tugas kami.",
}

FMV_INTRO_ID = {
    "Diag_Ray_INT_F_001_FMV": "apakah Anda terganggu oleh suara-suara aneh di malam hari?",
    "Diag_Egon_INT_F_002_FMV": "apakah Anda merasakan hawa mencekam di ruang bawah tanah atau loteng?",
    "Diag_Ray_INT_F_004_FMV": "jika jawabannya ya, jangan tunggu satu menit pun lagi!",
    "Diag_Egon_INT_F_006_FMV": "hubungi...",
    "Diag_Egon_INT_F_008": "Ghostbusters!",
    "Diag_Ray_INT_F_011_FMV": "Ghostbusters! Kami siap mempercayai Anda!",
    "Diag_Egon_INT_F_010_FMV": "melayani segala kebutuhan pembasmian supranatural Anda 24 jam sehari.",
    "Diag_Egon_INT_F_012_FMV": "Ghostbusters! Kami siap mempercayai Anda!",
    "Diag_Danny_INT_F_015_FMV": "Astaga! Russell! Hei, Kawan... kamu sedang di dekat East Wing?",
    "Diag_Harold_INT_F_018_FMV": "Iya. Memangnya kenapa?",
    "Diag_Danny_INT_F_017_FMV": "D-d-di dekat pameran Gozer yang baru itu?",
    "Diag_Danny_INT_F_019_FMV": "ada sesuatu yang sedang mengarah ke tempatmu!",
    "Diag_Harold_INT_F_020_FMV": "Kalau kamu menyamar jadi Attila the Hun lagi, akan kupukul kamu.",
    "Diag_Harold_INT_F_021_FMV": "Tunggu. Aku mendengar sesuatu. Aku akan memeriksanya.",
    "Diag_Danny_INT_F_022_FMV": "Mau dengar sesuatu yang benar-benar menyeramkan? Aku baru saja membaca tentang Shandor, orang yang menyumbangkan sebagian besar koleksi Gozer itu? Dia mendalami okultisme... tahu kan, hal-hal supranatural. Orang yang aneh.",
    "Diag_Harold_INT_F_023_FMV": "Ah!",
    "Diag_Harold_INT_F_024_FMV": "Ehhh... bagaimana kalau kita bicarakan itu lain waktu saja? Kapan pun selain sekarang.",
    "Diag_Harold_INT_F_027_FMV_a": "Aaaghhh!",
    "Diag_Harold_INT_F_026_FMV": "Hei! Anda tidak boleh berada di sini! Berhenti!",
    "Diag_Harold_INT_F_027_FMV_b": "Aaaarragghhh!",
    "Diag_Ray_TSQ_F_001_FMV": "kali ini bukan ulahku, aku berani sumpah.",
    "Diag_Peter_INT_F_003": "Pernahkah Anda atau keluarga Anda melihat Spook, Specter, atau hantu secara langsung?",
    "Diag_Peter_INT_F_005": "Segera angkat telepon dan hubungi para profesional!",
    "Diag_Peter_INT_F_009": "Ghostbusters!",
    "Diag_Peter_INT_F_013": "Ghostbusters! Kami siap mempercayai Anda!",
    "Diag_Peter_INT_F_014": "Franchise segera tersedia! Hubungi kami untuk info selengkapnya.",
}

FIREHOUSE_DIAG_FH1_ID = {
    "Diag_Janine_FH1_F_001": "Ghostbusters di sini. Apakah gangguan Anda berupa Apparition, Poltergeist, Phantasm, Wraith, Banshee, Demon, Specter, arwah penasaran, atau...",
    "Diag_Janine_FH1_F_002": "Apa? Tidak, kami tidak memanggil arwah anggota keluarga yang sudah meninggal lalu menangkapnya hanya agar Anda bisa menanyakan kombinasi brankas...",
    "Diag_Janine_FH1_F_003": "Ya, terserah Anda sajalah, Bung.",
    "Diag_Janine_FH1_F_004": "Malam yang seru lagi, ya?",
    "Diag_Janine_FH1_F_005": "Oh, kamu juga bebas memakai kulkas kantor, tapi dengar: kalau bukan kamu yang menaruhnya di sana, sebaiknya jangan dimakan. Terutama kalau bentuknya mirip keju cottage. Menjijikkan.",
    "Diag_Egon_FH1_F_006": "Ini mungkin akan sedikit berbahaya.",
    "Diag_Ray_FH1_F_007": "Bagus. Bahaya adalah hidup kita.",
    "Diag_Egon_FH1_F_008": "Kita mulai dari kapasitas lima puluh persen. Itu seharusnya bisa menekan risiko luka bakar atau kerusakan jaringan seminimal mungkin.",
    "Diag_Ray_FH1_F_010": "Kurasa dia benar. Ngomong-ngomong, siapa namamu tadi, Nak?",
    "Diag_Egon_FH1_F_012": "Kamu mungkin akan merasakan sedikit sengatan kecil.",
    "Diag_Egon_FH1_S_014": "Dia adalah \"Teknisi Peralatan Eksperimental\" baru kita.",
    "Diag_Ray_FH1_S_016": "Artinya dia bertugas membawa berbagai perangkat keras berbahaya yang belum teruji, yang bila tidak ditangani dengan benar bisa menerbangkannya sampai ke New Jersey.",
    "Diag_Ray_FH1_F_018": "Setelannya sudah pas dan siap beraksi.",
    "Diag_Egon_FH1_F_019": "Bagus. Kami telah menyempurnakan program pelatihan yang lengkap dan ketat untuk mengajarkan semua fungsi dasar peralatanmu.",
    "Diag_Ray_FH1_F_020": "Memang butuh waktu untuk menguasai keahlian melempar tingkat master, tapi hasilnya jelas sepadan dengan usahanya.",
    "Diag_Egon_FH1_F_021": "Apakah itu ulah kita?",
    "Diag_Ray_FH1_F_022": "Kurasa bukan.",
    "Diag_Ray_FH1_F_024": "Pasti semacam gelombang energi Psi. Sangat besar!",
    "Diag_Ray_FH1_F_025": "Guncangan nekromantik terpusat berskala besar, setidaknya level tujuh atau lebih.",
    "Diag_Egon_FH1_F_026": "Setuju. Kita perlu memeriksa pengukuran EMF sekarang juga.",
    "Diag_Janine_FH1_F_027": "Aku sudah tahu jawabannya, tapi tetap ingin bertanya... apakah level tujuh, eh, apa pun itu tadi... buruk? Atau sangat buruk?",
    "Diag_Egon_FH1_F_028": "Dalam skala satu sampai sepuluh, menurutku...",
    "Diag_Ray_FH1_F_030": "Anggap saja kita akan sangat sibuk sebentar lagi.",
    "Diag_Ray_FH1_F_032": "Awas. Slimer kabur lagi!",
    "Diag_Ray_FH1_F_034": "Semuanya bersiap. Slimer ECG.",
    "Diag_Egon_FH1_F_035": "Ke mana tujuan kita, Ray?",
    "Diag_Ray_FH1_F_034_b": "SATU CLASS FIVE FRV LEPAS DARI CONTAINMENT GRID. SATU CLASS FIVE FRV LEPAS DARI CONTAINMENT GRID. CLASS FIVE ECG. CLASS FIVE ECG.",
    "Diag_Ray_FH1_F_036": "Sedgewick Hotel. Itu tempat pertama yang akan dituju si kentang kecil rakus itu.",
    "Diag_Egon_FH1_F_037": "Benar. Kembali ke titik manifestasi awalnya.",
    "Diag_Ray_FH1_F_038": "Hidangan prasmanan di sana memang luar biasa enak.",
    "Diag_Peter_FH1_F_009": "Hei. Kalau kamu mau membakar jaringan tubuh seseorang, lakukan saja pada anak baru ini. Jangan gunakan Ray. Hipotek gedung kita atas nama dia.",
    "Diag_Peter_FH1_F_011": "Jangan pakai nama, Ray. Aku tidak ingin terlalu terikat dengan anak ini. Sekadar berjaga-jaga. Kamu masih ingat apa yang terjadi pada orang terakhir?",
    "Diag_Peter_FH1_S_013": "Hei, kenapa anak kemarin sore ini yang mendapat semua peralatan barunya?",
    "Diag_Peter_FH1_S_015": "Dia dapat jabatan keren juga?",
    "Diag_Peter_FH1_S_017": "Oh, jadi anak polos ini yang menggendong perangkat prototipe berbahaya kita yang berpotensi meledakkan kita sampai ke New Jersey? Terima kasih! Simpan saja jabatannya, Nak. Pasti berguna untukmu.",
    "Diag_Peter_FH1_F_023": "Ray?",
    "Diag_Peter_FH1_F_029": "Biar kutebak. Pasti tujuh.",
    "Diag_Peter_FH1_F_031": "Dan itu jelas bukan jenis kesibukan yang menyenangkan—bukan begitu, Ray?",
    "Diag_Peter_FH1_F_033": "Jangan pergi, tunggu. Kembalilah.",
    "Diag_Peter_FH1_F_039": "Memang luar biasa. Saat Winston pulang dari opera nanti, sampaikan undangan untuk bergabung di meja kita di Sedgewick.",
    "Diag_Peter_FH1_F_040": "Hei, kamu! Giliranmu beraksi, Kawan! Pelatihan malam ini langsung terjun di lapangan. Usahakan jangan menghancurkan terlalu banyak ikon kota Manhattan...",
    "Diag_Peter_FH1_F_041": "...karena itu tugas kami.",
    # Basement Tutorial (FH1_PU)
    "Diag_Ray_FH1_PU_001": "Hei, apakah anggota barunya sudah datang!? Bagus! Suruh dia naik ke sini!",
    "Diag_Ray_FH1_PU_002": "Pasang konektornya! Lakukan sekarang!",
    "Diag_Ray_FH1_PU_003": "Hei! Ini dia Cadet baru kita. Selamat bergabung!",
    "Diag_Ray_FH1_PU_004": "Proton Pack milikmu dilengkapi lampu sorot otomatis yang digerakkan oleh sel fotovoltaik dan otak AI sederhana. Bekerja dengan baik. Setidaknya hampir setiap saat. Egon masih menyempurnakan bagian otaknya.",
    "Diag_Ray_FH1_PU_005": "Hei, ini kebetulan yang bagus! Karena kamu sudah mengenakan Proton Pack, ini kesempatan sempurna untuk sedikit latihan!",
    "Diag_Ray_FH1_PU_006": "Hei! Tunggu!",
    "Diag_Egon_FH1_PU_001": "Itu dia. Anehnya dia tampak tertarik ke arah Containment Grid.",
    "Diag_Ray_FH1_PU_007": "Dia memang terus terpikat sejak kamu menambahkan kaca pengintai pada unit itu.",
    "Diag_Ray_FH1_PU_008": "Oke. Tenang saja, Cadet. Aku akan memandumu. Gunakan Proton Stream untuk menarik perhatiannya.",
    "Diag_Ray_FH1_PU_009": "Jangan! Jangan tembak Containment Unit-nya! Itu peralatan sangat sensitif yang sedang kamu hancurkan, Nak!",
    "Diag_Ray_FH1_PU_010": "Ups! Kamu membuat satu hantu lagi terlepas!",
    "Diag_Egon_FH1_PU_002": "Itu kesalahanku. Tadi siang aku sedang menyetel segel interspasialnya. Biar aku perbaiki. Kalian berdua tangkap kembali hantu-hantu itu.",
    "Diag_Ray_FH1_PU_011": "Slimer! Kemarilah, Manis! Aku punya potongan lemak lezat spesial untukmu di sini!",
    "Diag_Egon_FH1_PU_003": "Jaga jarak emosional secara ilmiah, Ray. Ingat?",
    "Diag_Ray_FH1_PU_012": "Ah, kali ini dia tidak mempan dibujuk. Aku bisa mendengarnya di dalam sana. Ayo!",
    "Diag_Ray_FH1_PU_013": "Slimer pergi ke arah sana! Ikuti dia!",
    "Diag_Ray_FH1_PU_014": "Dia turun ke ruang bawah tanah terdalam! Dan temannya yang ikut kabur itu bersamanya! Hmm. Ayo, Nak, ada tugas untukmu.",
    "Diag_Ray_FH1_PU_015": "Cadet, giliranmu! Sebelah sini!",
    "Diag_Ray_FH1_PU_016": "Dengan penanganan yang tepat, Slimer sebenarnya tidak berbahaya. Yah, kurang lebih begitu. Tapi aku kurang yakin soal temannya yang satu lagi...",
    "Diag_Ray_FH1_PU_017": "Oh, dan jangan khawatirkan soal Containment Unit tadi. Wajar bila terlalu bersemangat saat pertama kali mencoba Proton Stream. Egon akan segera memperbaikinya.",
    "Diag_Ray_FH1_PU_018": "Pertama-tama, sebelum situasinya makin tak terkendali, kamu perlu mengenali Proton Pack milikmu. Alat ini bisa menjadi sahabat terbaikmu di lapangan.",
    "Diag_Ray_FH1_PU_019": "Semua informasi yang perlu kamu ketahui ditampilkan langsung pada Proton Pack itu sendiri!",
    "Diag_Ray_FH1_PU_020": "Di sinilah kamu memantau kondisi fisikmu saat ini. Semakin penuh indikator hijaunya, semakin banyak serangan yang bisa kamu tahan tanpa tumbang.",
    "Diag_Ray_FH1_PU_021": "Saat indikatornya menurun dan pandanganmu mulai kabur, mundurlah sejenak untuk mengambil napas. Kondisimu akan pulih kembali dalam waktu singkat.",
    "Diag_Ray_FH1_PU_022": "Proton Pack menghasilkan energi yang melimpah, jadi kamu tidak pernah membutuhkan amunisi. Namun alat ini bisa mengalami Overheat dan menimbulkan masalah. Saat mencapai suhu kritis, unit akan mati sementara secara otomatis demi mencegah ledakan.",
    "Diag_Ray_FH1_PU_023": "Indikator ini menunjukkan tingkat panas Proton Pack milikmu. Saat mencapai puncak, buang uap panasnya agar tidak korslet dan melakukan Reset.",
    "Diag_Ray_FH1_PU_024": "Proton Pack ini juga memungkinkan pemasangan peralatan prototipe baru seiring pengembangannya. Peralatan yang sedang aktif ditampilkan di sini lewat warna indikator siklotroniknya.",
    "Diag_Ray_FH1_PU_026": "Sudah paham semuanya, atau perlu kita ulangi sekali lagi?",
    "Diag_Ray_FH1_PU_027": "Baiklah, mari kita tangkap mereka.",
    "Diag_Ray_FH1_PU_028": "Itu dia! Benar-benar menjijikkan dan sama sekali tidak tahu malu.",
    "Diag_Ray_FH1_PU_029": "Pada dasarnya, menangkap hantu itu cukup sederhana. Kita membaginya menjadi tiga langkah dasar: Kuras, Jerat, dan Jebak.",
    "Diag_Ray_FH1_PU_030": "Langkah pertama adalah menembak hantu untuk menguras energinya.",
    "Diag_Ray_FH1_PU_031": "Entitas spektral memperoleh seluruh kekuatannya dari akumulasi PK Energy. Menembak mereka dengan Proton Stream atau peralatan serang lainnya akan membuyarkan energi tersebut.",
    "Diag_Ray_FH1_PU_032": "Membuyarkan PK Energy mereka juga membuatnya jauh lebih mudah ditangkap.",
    "Diag_Ray_FH1_PU_033": "Itu dia! Serang dia!",
    "Diag_Ray_FH1_PU_034": "Tunggu apa lagi, Cadet! Tembak dia!",
    "Diag_Ray_FH1_PU_035": "Kita tidak bisa lanjut ke tahap berikutnya sampai kamu menguasai langkah ini!",
    "Diag_Ray_FH1_PU_036": "Ya! Begitu caranya!",
    "Diag_Ray_FH1_PU_037": "Tembakan yang hebat, Noobie!",
    "Diag_Ray_FH1_PU_038": "Lakukan lagi!",
    "Diag_Ray_FH1_PU_039": "Lihat lapisan cahaya pada hantu itu? Itu menandakan akumulasi PKE miliknya saat ini. Semakin banyak yang kamu buyarkan, semakin lemah dia.",
    "Diag_Ray_FH1_PU_040": "Baiklah, kamu sudah membuatnya kewalahan. Tahap berikutnya: Jerat dia!",
    "Diag_Ray_FH1_PU_041": "Tembakkan Capture Stream ke arahnya!",
    "Diag_Ray_FH1_PU_042": "Kamu bisa menembakkan Capture Stream, atau Wrangler, secara manual menggunakan kendali ini.",
    "Diag_Ray_FH1_PU_043": "Namun kalau kamu mengikat hantu yang energinya masih penuh, bersiaplah menghadapi perlawanan sengit!",
    "Diag_Ray_FH1_PU_044": "Sebaliknya, Proton Pack akan mendeteksi saat hantu sudah cukup melemah dan memilih mode Capture Stream secara otomatis.",
    "Diag_Ray_FH1_PU_045": "Majulah dan tembakkan Capture Stream ke gumpalan lendir itu!",
    "Diag_Ray_FH1_PU_046": "Sepertinya si paus pembunuh itu mulai lapar lagi. Sebaiknya segera tangkap dia.",
    "Diag_Ray_FH1_PU_047": "Dia masih terlalu kuat! Kamu harus menguras energinya lebih banyak lagi terlebih dahulu!",
    "Diag_Ray_FH1_PU_048": "Kita berpacu dengan waktu di sini! Hantu dapat memulihkan PK Energy miliknya jika kamu memberinya cukup waktu!",
    "Diag_Ray_FH1_PU_049": "Cepat! Sebelum dia mengumpulkan kembali seluruh kekuatannya!",
    "Diag_Ray_FH1_PU_050": "Oh! Hampir saja! Coba sekali lagi!",
    "Diag_Ray_FH1_PU_051": "Luar biasa! Kamu berhasil mengikatnya!",
    "Diag_Ray_FH1_PU_052": "Jeratan yang bagus, Koboi!",
    "Diag_Ray_FH1_PU_053": "Sekarang tahan pijakanmu dan pegang erat-erat!",
    "Diag_Ray_FH1_PU_054": "Mereka paling benci saat dijerat dengan Capture Stream!",
    "Diag_Ray_FH1_PU_055": "Sepertinya dia masih punya sisa tenaga untuk melawan!",
    "Diag_Ray_FH1_PU_056": "Bagaimana rasanya itu, dasar gumpalan lemak?!",
    "Diag_Ray_FH1_PU_057": "Sekarang kita masuk ke tahap ketiga: Jebak dia! Kamu butuh wadah untuk mengurungnya!",
    "Diag_Ray_FH1_PU_058": "Lemparkan Ghost Trap milikmu!",
    "Diag_Ray_FH1_PU_059": "Ayo, Cadet! Kamu harus melemparkan Ghost Trap milikmu!",
    "Diag_Ray_FH1_PU_060": "Cukup ayunkan dan lepaskan!",
    "Diag_Ray_FH1_PU_061": "Tepat sasaran!",
    "Diag_Ray_FH1_PU_062": "Nah, begitu! Sempurna!",
    "Diag_Ray_FH1_PU_063": "Lihat sinyal suar dari Ghost Trap yang tertutup itu? Itu membantumu menemukannya saat situasi sedang kacau.",
    "Diag_Ray_FH1_PU_064": "Sekarang seret hantunya ke atas Ghost Trap!",
    "Diag_Ray_FH1_PU_065": "Ayo! Arahkan gumpalan Ectoplasm besar itu tepat ke atas Ghost Trap!",
    "Diag_Ray_FH1_PU_066": "Kerja bagus!",
    "Diag_Ray_FH1_PU_067": "Oh ho! Yang satu ini masih mempermainkanmu!",
    "Diag_Ray_FH1_PU_068": "Percayalah: tidak ada hantu yang mau masuk ke Ghost Trap dengan sukarela!",
    "Diag_Ray_FH1_PU_069": "Jika hantu masih melawan dengan sengit, hampir mustahil menyeretnya masuk ke Ghost Trap! Kamu harus melemahkannya dulu!",
    "Diag_Ray_FH1_PU_070": "Pastikan Slam Meter pada Proton Pack sudah terisi, lalu banting dia!",
    "Diag_Ray_FH1_PU_071": "Kamu bisa mengetahui apakah meternya sudah terisi atau kosong lewat lampu indikator di Proton Pack ini!",
    "Diag_Ray_FH1_PU_072": "Aktifkan Slam Meter dan pilih arahnya. Kamu bisa membanting hantu yang terikat ke permukaan apa pun dengan keras!",
    "Diag_Ray_FH1_PU_073": "Beberapa kali Slam yang telak akan mematahkan perlawanan hampir semua entitas.",
    "Diag_Ray_FH1_PU_075": "Lakukan Slam!",
    "Diag_Ray_FH1_PU_076": "Teruskan! Hanya butuh sedikit konsentrasi!",
    "Diag_Ray_FH1_PU_077": "Kamu pasti bisa!",
    "Diag_Ray_FH1_PU_078": "Slam Meter masih kosong!",
    "Diag_Ray_FH1_PU_079": "Ka-pow! Tepat sekali!",
    "Diag_Ray_FH1_PU_080": "Blammo! Permainanmu keras juga, Nak! Aku suka gayamu!",
    "Diag_Ray_FH1_PU_081": "Aduh! Itu brutal sekali! Kita sudah memeriksa latar belakangmu sebelumnya, kan?",
    "Diag_Ray_FH1_PU_082": "Begitu hantu terikat pada Capture Stream, Slam Meter akan mulai terisi secara perlahan.",
    "Diag_Ray_FH1_PU_083": "Jika ingin mempercepat pengisian Slam Meter, lakukan Wrangle atau Counter-Wrangle terhadap hantu di ujung aliran.",
    "Diag_Ray_FH1_PU_084": "Begini caranya: perhatikan gerak hantunya. Saat dia melesat ke satu arah, sentak alirannya dengan cepat ke arah berlawanan.",
    "Diag_Ray_FH1_PU_085": "Cobalah!",
    "Diag_Ray_FH1_PU_086": "Tunggu dia bergerak... sekarang! Tarik ke arah berlawanan!",
    "Diag_Ray_FH1_PU_087": "Saat dia menyentak ke kiri, tarik ke kanan! Mengerti?!",
    "Diag_Ray_FH1_PU_088": "Sentak ke kiri!",
    "Diag_Ray_FH1_PU_089": "Tarik kuat ke kanan!",
    "Diag_Ray_FH1_PU_090": "Ke atas!",
    "Diag_Ray_FH1_PU_091": "Tarik ke bawah!",
    "Diag_Ray_FH1_PU_092": "Hampir berhasil. Kamu harus mengantisipasi arah gerak hantunya dan melawan tarikannya!",
    "Diag_Ray_FH1_PU_093": "Sedikit latihan lagi pasti berhasil!",
    "Diag_Ray_FH1_PU_094": "Itu dia! Sempurna!",
    "Diag_Ray_FH1_PU_095": "Slam Meter akan memberi tanda seperti itu, dan sekarang kamu bisa membanting penguin berminyak itu ke mana saja sesukamu!",
    "Diag_Ray_FH1_PU_096": "Cepat! Dia sedang pusing. Langsung seret dia ke atas Ghost Trap!",
    "Diag_Ray_FH1_PU_097": "Ayo! Sebelum dia siuman dan kembali mengamuk!",
    "Diag_Ray_FH1_PU_098": "Tunggu apa lagi, Kawan? Kita membuang-buang waktu di sini.",
    "Diag_Ray_FH1_PU_099": "Bagus! Hebat! Tahan tepat di... situ!",
    "Diag_Ray_FH1_PU_100": "Saat hantu yang siap ditangkap mendekat, Ghost Trap akan terbuka otomatis dan memancarkan Trap Cone.",
    "Diag_Ray_FH1_PU_101": "Cukup arahkan targetmu ke dalam Trap Cone dan biarkan perangkap itu menyelesaikan sisanya.",
    "Diag_Ray_FH1_PU_102": "Coba sekarang.",
    "Diag_Ray_FH1_PU_103": "Ups! Dia tidak menyukainya! Kamu harus menahan perlawanannya agar tetap berada di dalam Trap Cone!",
    "Diag_Ray_FH1_PU_104": "Saat dia bergerak ke kiri, balas ke kanan, Nak! Kiri dan kanan!",
    "Diag_Ray_FH1_PU_105": "Persis seperti mengisi Slam Meter tadi, tapi lebih cepat!",
    "Diag_Ray_FH1_PU_106": "Saat dia ke kiri, tarik ke kanan!",
    "Diag_Ray_FH1_PU_107": "Tahan tetap di tengah Trap Cone dan biarkan perangkapnya bekerja!",
    "Diag_Ray_FH1_PU_108": "Apa pun yang terjadi, tahan dia tetap di dalam Trap Cone itu!",
    "Diag_Ray_FH1_PU_109": "Lawan terus, Cadet! Trap Cone sedang menariknya masuk!",
    "Diag_Ray_FH1_PU_110": "Ghost Trap menarik tiap jenis hantu dengan kecepatan berbeda. Tapi pada akhirnya semuanya akan tersedot masuk!",
    "Diag_Ray_FH1_PU_111": "Dan... masuk! Oh, ya! Satu buronan berhasil diamankan.",
    "Diag_Ray_FH1_PU_112": "Sangat bagus, Cadet. Kamu benar-benar punya bakat!",
    "Diag_Ray_FH1_PU_113": "Oh, dan selalu ingat untuk mengambil kembali Ghost Trap milikmu!",
    "Diag_Ray_FH1_PU_114": "Yah, sayang sekali. Tidak apa-apa, mari kita mulai lagi.",
    "Diag_Ray_FH1_PU_115": "Ya, mereka memang akan kabur kalau dibiarkan lengah.",
    "Diag_Ray_FH1_PU_116": "Kamu pasti segera terbiasa. Hanya butuh sedikit latihan.",
    "Diag_Ray_FH1_PU_117": "Tidak buruk! Teruskan!",
    "Diag_Ray_FH1_PU_118": "Tenang sedikit, Rook! Alat itu tidak bisa menembak tanpa henti selamanya!",
    "Diag_Ray_FH1_PU_119": "Proton Pack milikmu memasuki batas merah, Cadet! Vent sekarang!",
    "Diag_Ray_FH1_PU_120": "Beban berlebih pada Proton Pack akan menyebabkannya Overheat. Kamu harus membuang uap panasnya untuk mendinginkannya, atau sistemnya akan mati sementara hingga aktif kembali.",
    "Diag_Ray_FH1_PU_121": "Kamu terlihat sedikit goyah, Nak!",
    "Diag_Ray_FH1_PU_122": "Hei, mundur dan ambil napas dulu!",
    "Diag_Ray_FH1_PU_123": "Tidak buruk sama sekali, Kawan. Sekarang tinggal kita kembalikan hantu ini ke tempat asalnya.",
    "Diag_Ray_FH1_PU_124": "Bagaimana, sudah paham semuanya? Atau mau kulepaskan lagi yang satu ini supaya kita bisa berlatih ulang?",
    "Diag_Ray_FH1_PU_125": "Kita tangkap Slimer nanti! Sekarang kita amankan dulu hantu yang satu ini!",
    "Diag_Ray_FH1_PU_126": "Waduh! Kita kehilangan Slimer!",
    "Diag_Egon_FH1_PU_004": "Apakah kalian berhasil menangkap keduanya?",
    "Diag_Ray_FH1_PU_127": "Yah, berhasil setengahnya. Slimer lolos keluar. Tapi Cadet kita berhasil menangkap hantu pertamanya! Lawan yang cukup ganas pula.",
    "Diag_Ray_FH1_PU_128": "Oh, dan kamu harus sangat berhati-hati agar tidak menyilangkan aliran proton. Singkatnya: jangan lakukan itu.",
    "Diag_Egon_FH1_PU_005": "Serius.",
    "Diag_Egon_FH1_PU_006": "Akibatnya sangat fatal.",
    "Diag_Ray_FH1_PU_129": "Dan rasanya juga luar biasa perih.",
}


def update_subb_json(rel_path: str, mapping: dict[int, str]) -> int:
    p = os.path.join(PROJECT_ROOT, "subtitles", "01_fmv_cutscenes", rel_path)
    doc = json.load(open(p, encoding="utf-8"))
    cnt = 0
    for item in doc["entries"]:
        idx = int(item["index"])
        if idx in mapping:
            item["id"] = mapping[idx]
            cnt += 1
    with open(p, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
    return cnt


def update_txt_json(rel_path: str, mapping: dict[str, str]) -> int:
    p = os.path.join(PROJECT_ROOT, "subtitles", "02_story_dialog", rel_path)
    doc = json.load(open(p, encoding="utf-8"))
    cnt = 0
    for item in doc["entries"]:
        k = item["key"]
        if k in mapping:
            item["id"] = mapping[k]
            cnt += 1
    with open(p, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
    return cnt


def main() -> None:
    c1 = update_subb_json("gb01.json", GB01_ID)
    c2 = update_subb_json("gb02.json", GB02_ID)
    c3 = update_subb_json("cs_fh1_01a.json", CS_FH1_01A_ID)
    c4 = update_subb_json("cs_fh1_02.json", CS_FH1_02_ID)
    c5 = update_txt_json("fmv.json", FMV_INTRO_ID)
    c6 = update_txt_json("firehouse_diag.json", FIREHOUSE_DIAG_FH1_ID)
    print(f"PoC EYD berhasil diterapkan: gb01={c1}, gb02={c2}, cs_fh1_01a={c3}, cs_fh1_02={c4}, fmv={c5}, firehouse_diag={c6}")


if __name__ == "__main__":
    main()
