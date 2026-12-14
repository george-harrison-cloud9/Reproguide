"""
Modul Materi Pembelajaran ReproGuide
Menyediakan kurikulum mikro 4 pilar per rentang usia untuk 6 kategori dalam Dua Zona:
- Zona Remaja: Remaja Awal (10–14), Remaja Pertengahan (15–17), Remaja Akhir (18–21)
- Zona Dewasa: Dewasa Muda (21–39), Dewasa Madya (40–59), Dewasa Akhir / Lansia (≥60)
"""

from modules.profiles import AGE_RANGE_CONFIG


MATERI_BY_AGE_RANGE = {
    # ==========================================================================
    # ZONA REMAJA 1: REMAJA AWAL (10–14 TAHUN)
    # ==========================================================================
    "Remaja_Awal": {
        "topik_1": {
            "id": "topik_1",
            "nomor": 1,
            "kode": "T1",
            "judul": "Pubertas & Perubahan Tubuh",
            "pengantar": (
                "Pubertas adalah proses tumbuh kembang alami dari masa anak-anak menuju remaja. "
                "Pada usia 10–14 tahun, hormon tubuh mulai aktif memicu perubahan fisik, suara, kulit, "
                "serta emosi yang wajar dialami setiap orang."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Pubertas bukanlah penyakit, melainkan sinyal sehat dari kelenjar hipofisis "
                "di otak melalui hormon testosteron (dominan pada laki-laki) dan estrogen/progesteron (dominan pada perempuan)."
            ),
            "tujuan": [
                "Memahami pubertas sebagai proses biologis normal dan sehat.",
                "Membedakan ciri kelamin primer (mimpi basah/menarche) dan ciri kelamin sekunder.",
                "Mengetahui peran hormon serta memahami perbedaan waktu mulai pubertas tiap individu.",
                "Menerima perubahan tubuh dan emosi tanpa rasa cemas atau malu."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Pengertian Pubertas dan Peran Hormon",
                    "isi": (
                        "Kelenjar hipofisis di otak memberi sinyal awal bagi tubuh untuk memasuki pubertas. "
                        "Pada perempuan umumnya dimulai usia 9–14 tahun, sedangkan pada laki-laki usia 10–15 tahun.\n\n"
                        "- **Hormon Testosteron:** Memicu pematangan testis, suara menjadi lebih berat, dan pertumbuhan otot.\n"
                        "- **Hormon Estrogen & Progesteron:** Memicu perkembangan payudara, pelebaran pinggul, dan siklus menstruasi."
                    ),
                },
                {
                    "subjudul": "2. Perubahan Fisik Primer, Sekunder, dan Emosi",
                    "isi": (
                        "- **Ciri Primer:** Terkait langsung dengan fungsi reproduksi—mimpi basah pada laki-laki "
                        "dan menstruasi pertama (menarche) pada perempuan.\n"
                        "- **Ciri Sekunder:** Perubahan fisik luar seperti tumbuhnya rambut halus di ketiak/kemaluan, "
                        "jakun membesar, jerawat akibat kelenjar minyak aktif, serta perubahan tinggi badan cepat.\n"
                        "- **Perubahan Emosi:** Suasana hati cepat berubah (mood swings) dan kebutuhan akan privasi diri meningkat."
                    ),
                },
            ],
            "poin_penting": [
                "Setiap remaja memiliki jadwal tumbuh kembang yang unik; hindari mengejek perubahan tubuh teman.",
                "Mimpi basah dan menstruasi pertama adalah tanda normal tubuh mulai matang secara biologis.",
                "Bila bingung mengenai perubahan tubuh, bertanyalah kepada orang tua, guru BK, atau petugas Puskesmas."
            ],
            "ringkasan": (
                "Pubertas pada rentang usia 10–14 tahun membawa perubahan fisik primer, sekunder, dan emosi "
                "yang dipicu oleh hormon alami tubuh."
            ),
            "layanan_rujukan": "Layanan PKPR Puskesmas setempat atau konseling Guru BK sekolah.",
            "referensi": [
                "Kementerian Kesehatan RI (2021). Buku Saku Kesehatan Reproduksi Remaja.",
                "Pinandari et al. (2023). Pendidikan Seksualitas Komprehensif Remaja Sangat Muda.",
                "WHO (2020). Adolescent Health and Development Guidelines."
            ],
        },
        "topik_2": {
            "id": "topik_2",
            "nomor": 2,
            "kode": "T2",
            "judul": "Kebersihan Reproduksi & Menstruasi/Mimpi Basah",
            "pengantar": (
                "Memasuki pubertas, kelenjar keringat dan organ reproduksi bekerja lebih aktif. "
                "Kebersihan diri sehari-hari dan pengelolaan menstruasi atau mimpi basah yang higienis "
                "sangat penting untuk mencegah infeksi kulit maupun saluran kemih."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Menstruasi adalah luruhnya dinding rahim alami (bukan darah kotor berbahaya), "
                "dan mimpi basah adalah pengeluaran alami kelebihan cairan sperma saat tidur."
            ),
            "tujuan": [
                "Memahami siklus menstruasi alami dan pengelolaan pembalut yang higienis.",
                "Mempraktikkan cara membersihkan area reproduksi dari depan ke belakang.",
                "Memahami perawatan kebersihan harian bagi remaja laki-laki dan perempuan.",
                "Mematahkan mitos keliru seputar menstruasi dan mimpi basah."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Manajemen Kebersihan Menstruasi",
                    "isi": (
                        "Siklus menstruasi normal berkisar 21–35 hari dengan durasi 3–7 hari.\n\n"
                        "- **Ganti Pembalut Rutin:** Setiap 4–5 jam sekali agar area sensitif tidak lembap.\n"
                        "- **Arah Membasuh Benar:** Bilas dengan air bersih dari **depan ke belakang** agar kuman anus tidak masuk ke saluran kemih.\n"
                        "- **Hindari Sabun Pewangi Keras:** Menjaga pH alami dan bakteri baik pelindung."
                    ),
                },
                {
                    "subjudul": "2. Kebersihan Harian & Setelah Mimpi Basah",
                    "isi": (
                        "- Gunakan celana dalam berbahan katun yang menyerap keringat dan ganti minimal 2 kali sehari.\n"
                        "- Bagi remaja laki-laki, cuci organ kemaluan dengan air bersih setiap mandi dan setelah mimpi basah, "
                        "lalu keringkan dengan handuk bersih sebelum berpakaian."
                    ),
                },
            ],
            "poin_penting": [
                "Mandi dan keramas saat menstruasi justru dianjurkan untuk menjaga kesegaran dan kebersihan tubuh.",
                "Bungkus pembalut bekas sebelum dibuang ke tempat sampah tertutup, jangan ke kloset.",
                "Pakaian dalam berbahan katun membantu mencegah kelembapan berlebih dan pertumbuhan jamur."
            ],
            "ringkasan": (
                "Kebiasaan membersihkan organ reproduksi dengan air bersih, mengganti pakaian dalam katun, dan "
                "mengelola menstruasi atau mimpi basah secara higienis melindungi tubuh dari infeksi."
            ),
            "layanan_rujukan": "UKS sekolah atau Poli Remaja (PKPR) di Puskesmas terdekat.",
            "referensi": [
                "UNICEF Indonesia (2020). Manajemen Kebersihan Menstruasi dan Sanitasi Sekolah.",
                "Kementerian Kesehatan RI (2020). Panduan Praktis Kesehatan Reproduksi Remaja."
            ],
        },
        "topik_3": {
            "id": "topik_3",
            "nomor": 3,
            "kode": "T3",
            "judul": "Batasan Diri & Relasi Sehat Dasar",
            "pengantar": (
                "Pada usia remaja awal, lingkup pergaulan mulai meluas baik di sekolah maupun secara daring. "
                "Mengenali otonomi tubuh, batasan pribadi, dan ciri relasi pertemanan yang sehat menjadi "
                "bekal utama agar kamu selalu merasa aman dan dihargai."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Tubuhmu adalah milikmu sendiri. Area yang tertutup pakaian dalam "
                "(bibir, dada, alat kelamin, dan bokong) adalah area pribadi yang dilindungi."
            ),
            "tujuan": [
                "Mengenali area tubuh pribadi yang tidak boleh disentuh sembarangan.",
                "Membedakan sentuhan aman, sentuhan tidak aman, dan sentuhan membingungkan.",
                "Memahami nilai saling menghormati dalam pertemanan tanpa perundungan (anti-bullying)."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Otonomi Tubuh dan Jenis Sentuhan",
                    "isi": (
                        "- **Sentuhan Aman:** Wajar, terbuka, dan membuat nyaman (misal berjabat tangan atau pelukan keluarga).\n"
                        "- **Sentuhan Tidak Aman / Membingungkan:** Menyentuh area pribadi, membuat risih/takut, atau disertai pesan "
                        "'jangan bilang siapa-siapa'.\n"
                        "- **Pengecualian Medis:** Hanya oleh dokter untuk pemeriksaan kesehatan **dengan pendampingan** orang tua/wali."
                    ),
                },
                {
                    "subjudul": "2. Membangun Relasi Pertemanan yang Sehat",
                    "isi": (
                        "Relasi sehat dibangun di atas rasa hormat, kejujuran, dan tanpa paksaan. "
                        "Hindari mengejek bentuk fisik teman (body shaming) maupun memaksa teman mengikuti hal yang berbahaya."
                    ),
                },
            ],
            "poin_penting": [
                "Kamu selalu berhak mengatakan TIDAK terhadap sentuhan atau permintaan yang membuatmu tidak nyaman.",
                "Jangan pernah menjaga rahasia buruk apabila seseorang melanggar batas pribadimu.",
                "Relasi sehat tidak pernah disertai ancaman, tekanan, atau perendahan harga diri."
            ],
            "ringkasan": (
                "Memahami batas area pribadi dan membedakan sentuhan aman vs tidak aman membangun dasar "
                "relasi pertemanan yang sehat dan bermartabat."
            ),
            "layanan_rujukan": "Orang tua, Guru BK, atau Layanan Sahabat Perempuan dan Anak (SAPA 129).",
            "referensi": [
                "KemenPPPA (2021). Panduan Pencegahan Kekerasan terhadap Anak.",
                "UNICEF Indonesia (2021). Ayo Lindungi Anak: Panduan Bagi Remaja."
            ],
        },
        "topik_4": {
            "id": "topik_4",
            "nomor": 4,
            "kode": "T4",
            "judul": "Pengenalan Awal Pencegahan Risiko & Kekerasan",
            "pengantar": (
                "Setiap remaja perlu mengetahui langkah praktis menghadapi situasi berisiko, baik di lingkungan "
                "sekitar maupun saat menggunakan media sosial dan gim daring, serta memahami bahwa korban "
                "tidak pernah patut disalahkan."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Terapkan langkah tiga langkah perlindungan diri—TOLAK dengan tegas, "
                "LARI ke tempat aman, dan LAPOR kepada orang dewasa tepercaya."
            ),
            "tujuan": [
                "Menerapkan prinsip TOLAK – LARI – LAPOR dalam situasi mengancam.",
                "Mengenali risiko rayuan atau permintaan foto pribadi secara daring (cyber grooming).",
                "Memahami prinsip anti-victim blaming serta dukungan hukum dasar UU TPKS No. 12 Tahun 2022."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Langkah Praktis TOLAK – LARI – LAPOR",
                    "isi": (
                        "1. **TOLAK:** Katakan 'TIDAK!' atau 'Jangan!' dengan suara tegas.\n"
                        "2. **LARI:** Segera menjauh menuju tempat ramai atau dekat orang dewasa yang dikenal.\n"
                        "3. **LAPOR:** Ceritakan kejadian kepada orang tua, guru, atau saluran perlindungan anak resmi."
                    ),
                },
                {
                    "subjudul": "2. Keamanan Digital & Anti-Victim Blaming",
                    "isi": (
                        "Jangan pernah mengirim foto/video pribadi kepada kenalan internet walau diiming-imingi hadiah "
                        "atau diancam. Bila terjadi pelecehan, kesalahan 100% berada pada pelaku—bukan korban."
                    ),
                },
            ],
            "poin_penting": [
                "Segera blokir dan simpan bukti tangkapan layar bila ada akun mencurigakan di media sosial.",
                "UU TPKS No. 12 Tahun 2022 melindungi korban kekerasan seksual fisik maupun berbasis elektronik.",
                "Dengarkan teman yang melapor tanpa menghakimi dan bantu ia melapor ke pihak berwenang."
            ],
            "ringkasan": (
                "Pencegahan risiko dimulai dari kewaspadaan luring maupun daring, keberanian mempraktikkan "
                "TOLAK–LARI–LAPOR, dan saling mendukung tanpa menyalahkan korban."
            ),
            "layanan_rujukan": "SAPA 129 KemenPPPA, Guru BK, atau Unit PPA Kepolisian setempat.",
            "referensi": [
                "Undang-Undang Tindak Pidana Kekerasan Seksual (UU TPKS) No. 12 Tahun 2022.",
                "KemenPPPA (2022). Pedoman Perlindungan Anak di Ranah Daring."
            ],
        },
    },

    # ==========================================================================
    # ZONA REMAJA 2: REMAJA PERTENGAHAN (15–17 TAHUN)
    # ==========================================================================
    "Remaja_Pertengahan": {
        "topik_1": {
            "id": "topik_1",
            "nomor": 1,
            "kode": "T1",
            "judul": "Anatomi & Fungsi Reproduksi Remaja",
            "pengantar": (
                "Pada usia 15–17 tahun, pemahaman ilmiah mengenai anatomi dan cara kerja organ reproduksi "
                "membantu remaja memahami siklus kesuburan, ovulasi, serta tanggung jawab menjaga kesehatan fisik."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Sistem reproduksi perempuan (ovarium, tuba falopi, rahim, vagina) dan laki-laki "
                "(testis, epididimis, vas deferens, kelenjar prostat) bekerja di bawah kendali hormon hipotalamus-hipofisis."
            ),
            "tujuan": [
                "Mengidentifikasi bagian utama organ reproduksi laki-laki dan perempuan beserta fungsinya.",
                "Memahami fase siklus ovarium dan uterus (menstruasi, ovulasi, fase luteal).",
                "Memahami proses spermatogenesis dan peran kesehatan nutrisi terhadap fungsi reproduksi."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Organ & Fungsi Reproduksi Perempuan dan Laki-laki",
                    "isi": (
                        "- **Perempuan:** Ovarium memproduksi sel telur (ovum) dan hormon estrogen/progesteron; "
                        "tuba falopi menjadi saluran pertemuan sel telur; rahim (uterus) melindungi pertumbuhan janin bila terjadi pembuahan.\n"
                        "- **Laki-laki:** Testis memproduksi sperma dan testosteron pada suhu sedikit lebih rendah dari suhu inti tubuh; "
                        "epididimis mematangkan sperma sebelum disalurkan melalui vas deferens."
                    ),
                },
                {
                    "subjudul": "2. Mengenal Ovulasi dan Siklus Hormonal",
                    "isi": (
                        "Sekitar pertengahan siklus menstruasi (umumnya 14 hari sebelum haid berikutnya), ovarium melepaskan sel telur matang (ovulasi). "
                        "Pemahaman siklus ini penting untuk mendeteksi keteraturan kesehatan reproduksi sejak dini."
                    ),
                },
            ],
            "poin_penting": [
                "Pengetahuan anatomi secara ilmiah mencegah ketakutan atau kesalahpahaman akibat mitos.",
                "Keteraturan siklus haid dapat dipengaruhi stres, gizi seimbang, istirahat, dan kesehatan hormonal.",
                "Anemia defisiensi besi sering dialami remaja putri saat haid; perhatikan asupan gizi dan tablet tambah darah sesuai anjuran Kemenkes."
            ],
            "ringkasan": (
                "Memahami anatomi dan fisiologi organ reproduksi membangun kesadaran ilmiah remaja usia 15–17 tahun "
                "dalam merawat kesehatan organ reproduksi."
            ),
            "layanan_rujukan": "Poli PKPR Puskesmas atau konsultasi dokter umum/kandungan.",
            "referensi": [
                "Kementerian Kesehatan RI (2022). Modul Pelatihan PKPR bagi Remaja.",
                "WHO (2021). Adolescent Sexual and Reproductive Health Toolkit."
            ],
        },
        "topik_2": {
            "id": "topik_2",
            "nomor": 2,
            "kode": "T2",
            "judul": "Kebersihan Reproduksi & Manajemen Menstruasi",
            "pengantar": (
                "Aktivitas sekolah, olahraga, dan kegiatan sosial yang padat pada usia 15–17 tahun menuntut "
                "manajemen kebersihan reproduksi yang konsisten serta kemampuan mengenali tanda keluhan kesehatan "
                "yang memerlukan pemeriksaan medis."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Keputihan bening tanpa bau dan tanpa gatal umumnya normal secara fisiologis, "
                "sedangkan cairan berbau menyengat, berwarna kuning/kehijauan, atau gatal menandakan perlunya pemeriksaan dokter."
            ),
            "tujuan": [
                "Membedakan keputihan fisiologis normal dengan keputihan patologis (tanda infeksi).",
                "Menerapkan manajemen kebersihan menstruasi yang aman dan ramah aktivitas harian.",
                "Mengenal tanda gangguan menstruasi (nyeri berat atau siklus terlalu panjang/pendek)."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Membedakan Kondisi Normal vs Tanda Infeksi",
                    "isi": (
                        "- **Normal:** Cairan bening atau putih susu encer menjelang ovulasi/haid, tidak berbau tajam, tidak gatal.\n"
                        "- **Perlu Konsultasi Medis:** Cairan menggumpal/berbuih, berbau amis menyengat, berwarna kuning/hijau, "
                        "disertai gatal atau perih saat berkemih."
                    ),
                },
                {
                    "subjudul": "2. Pola Hidup Bersih pada Aktivitas Padat",
                    "isi": (
                        "- Hindari memakai celana jeans/pakaian olahraga basah keringat terlalu lama setelah berolahraga.\n"
                        "- Catat tanggal haid bulanan di kalender/aplikasi pribadi untuk memantau keteraturan siklus.\n"
                        "- Hindari praktik douching (membilas bagian dalam vagina dengan cairan kimia)."
                    ),
                },
            ],
            "poin_penting": [
                "Nyeri haid ringan wajar dan bisa diredakan dengan kompres hangat serta istirahat cukup.",
                "Jika nyeri haid sangat berat hingga mengganggu aktivitas sekolah atau perdarahan berlebihan, periksakan ke dokter.",
                "Kebersihan tangan sebelum dan sesudah mengganti pembalut mencegah kontaminasi bakteri."
            ],
            "ringkasan": (
                "Manajemen kebersihan reproduksi remaja pertengahan mencakup pemantauan siklus, mengenali keputihan "
                "normal vs tanda infeksi, serta menjaga area intim tetap kering dan bersih."
            ),
            "layanan_rujukan": "Puskesmas PKPR atau klinik kesehatan remaja terdekat.",
            "referensi": [
                "UNICEF (2020). Panduan Manajemen Kebersihan Menstruasi.",
                "Ula & Azza (2026). Literasi Kesehatan Reproduksi Remaja."
            ],
        },
        "topik_3": {
            "id": "topik_3",
            "nomor": 3,
            "kode": "T3",
            "judul": "Pencegahan Perilaku Seksual Berisiko & Kekerasan Seksual",
            "pengantar": (
                "Pada usia 15–17 tahun, tekanan teman sebaya (peer pressure) maupun interaksi romantis mulai "
                "meningkat. Pengambilan keputusan asertif diperlukan untuk mencegah seks pranikah, kehamilan "
                "tidak direncanakan, serta segala bentuk kekerasan seksual maupun kekerasan dalam pacaran."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Hubungan yang sehat selalu menghormati batasan tanpa paksaan emosional, "
                "ancaman penyebaran privasi, ataupun tekanan aktivitas seksual berisiko."
            ),
            "tujuan": [
                "Mengidentifikasi dampak medis dan psikososial perilaku seksual berisiko di usia remaja.",
                "Mengenali bentuk kekerasan dalam pacaran (kontrol berlebihan, manipulasi, pemaksaan).",
                "Melatih komunikasi asertif untuk menolak tekanan teman sebaya atau pasangan."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Risiko Medis & Sosial Seks Pranikah di Usia Remaja",
                    "isi": (
                        "Kehamilan di usia remaja berisiko tinggi menimbulkan komplikasi medis seperti anemia berat, "
                        "preeklampsia, persalinan prematur, hingga terputusnya pendidikan. Menunda hubungan seksual "
                        "(abstinence) merupakan langkah perlindungan paling efektif pada usia remaja."
                    ),
                },
                {
                    "subjudul": "2. Mengenali Red Flag Kekerasan & Pemaksaan",
                    "isi": (
                        "- Pasangan mengancam putus atau menyebarkan foto pribadi jika keinginannya ditolak.\n"
                        "- Membatasi pergaulan dengan keluarga/teman atau melarang privasi.\n"
                        "- Kekerasan seksual berbasis elektronik (KSBE) seperti penyebaran konten intim tanpa izin "
                        "diancam sanksi pidana tegas berdasarkan UU TPKS No. 12 Tahun 2022."
                    ),
                },
            ],
            "poin_penting": [
                "Sayang tidak pernah dibuktikan dengan melanggar batasan tubuh atau melakukan hal berisiko.",
                "Persetujuan (consent) tidak sah apabila disertai tekanan, manipulasi, ancaman, atau di bawah usia dewasa.",
                "Jangan ragu mencari bantuan konselor, keluarga, atau layanan SAPA 129 bila menghadapi ancaman."
            ],
            "ringkasan": (
                "Ketegasan menolak tekanan berisiko, mengenali tanda bahaya kekerasan relasi, dan kesadaran hukum "
                "melindungi masa depan fisik dan mental remaja pertengahan."
            ),
            "layanan_rujukan": "Layanan SAPA 129 KemenPPPA, P2TP2A / UPTD PPA, atau Guru BK.",
            "referensi": [
                "Ngabito et al. (2024). Pencegahan Hubungan Seksual Pranikah & Kekerasan Seksual Remaja.",
                "Undang-Undang TPKS No. 12 Tahun 2022 Republik Indonesia."
            ],
        },
        "topik_4": {
            "id": "topik_4",
            "nomor": 4,
            "kode": "T4",
            "judul": "Pencegahan IMS/HIV & Literasi Informasi Digital",
            "pengantar": (
                "Remaja usia 15–17 tahun sangat aktif mengakses internet dan media sosial, di mana hoaks serta "
                "mitos kesehatan reproduksi sering tersebar. Kemampuan menyaring informasi kesehatan yang valid "
                "berjalan beriringan dengan pencegahan IMS dan HIV."
            ),
            "materi_dasar": (
                "Prasyarat dasar: IMS dan HIV menular melalui kontak seksual tidak aman, jarum suntik tidak steril, "
                "serta transmisi ibu-ke-anak; TIDAK menular lewat interaksi sosial sehari-hari."
            ),
            "tujuan": [
                "Memahami gejala, penyebab, dan pencegahan IMS umum (Gonore, Sifilis, Klamidia, HPV, HIV).",
                "Membedakan informasi medis terpercaya dari mitos atau konten hoaks di media sosial.",
                "Menumbuhkan sikap empati dan anti-stigma terhadap Orang dengan HIV/AIDS (ODHA)."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Fakta IMS, HIV, dan Pencegahan",
                    "isi": (
                        "Banyak kasus IMS seperti Klamidia awalnya tidak menimbulkan gejala nyata, namun bila dibiarkan "
                        "dapat menyebabkan radang panggul dan gangguan kesuburan jangka panjang. HIV menyerang sel kekebalan "
                        "CD4; pengobatan antiretroviral (ARV) secara teratur memungkinkan ODHA tetap hidup produktif."
                    ),
                },
                {
                    "subjudul": "2. Literasi Digital Kesehatan Reproduksi",
                    "isi": (
                        "Saat membaca klaim kesehatan di media sosial:\n"
                        "- **Periksa Sumber:** Utamakan publikasi resmi Kemenkes RI, WHO, IDAI, atau rumah sakit terakreditasi.\n"
                        "- **Waspada Klaim Instan:** Hindari produk obat/herbal tanpa izin BPOM yang menjanjikan 'penyembuhan instan'.\n"
                        "- **Konsultasi Profesional:** Validasi keluhan langsung ke tenaga medis, bukan diagnosis mandiri dari video pendek."
                    ),
                },
            ],
            "poin_penting": [
                "Vaksinasi HPV yang direkomendasikan Kemenkes membantu mencegah infeksi virus penyebab kanker serviks.",
                "HIV tidak menular lewat berjabat tangan, kolam renang, alat makan, atau gigitan nyamuk.",
                "Berpikirlah kritis terhadap konten kesehatan anonim sebelum mempercayai atau menyebarkannya."
            ],
            "ringkasan": (
                "Menggabungkan pencegahan IMS/HIV berbasis fakta medis dengan literasi digital kritis melindungi "
                "remaja dari risiko penyakit maupun misinformasi daring."
            ),
            "layanan_rujukan": "Puskesmas layanan IMS/VCT, Kemenkes RI (Halo Kemenkes 1500-567).",
            "referensi": [
                "Nilasari et al. (2024). Modul Kesehatan Reproduksi Daring tentang IMS untuk Remaja Indonesia.",
                "Guo et al. (2025). Web-Based SRH Education for Adolescents."
            ],
        },
    },

    # ==========================================================================
    # ZONA REMAJA 3 (TRANSISI): REMAJA AKHIR (18–21 TAHUN)
    # ==========================================================================
    "Remaja_Akhir": {
        "topik_1": {
            "id": "topik_1",
            "nomor": 1,
            "kode": "T1",
            "judul": "Hak Kesehatan Seksual & Reproduksi (SRHR)",
            "pengantar": (
                "Usia 18–21 tahun merupakan fase transisi menuju kemandirian dewasa (mahasiswa atau pekerja muda). "
                "Memahami Hak Kesehatan Seksual dan Reproduksi (SRHR) membantu individu mengambil keputusan sadar, "
                "mengakses informasi akurat, serta bebas dari paksaan maupun diskriminasi."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Setiap individu berhak atas informasi kesehatan reproduksi yang sahih, "
                "kebebasan dari kekerasan/paksaan, kerahasiaan medis, serta akses layanan kesehatan yang aman."
            ),
            "tujuan": [
                "Memahami ruang lingkup Hak Kesehatan Seksual dan Reproduksi (SRHR) sesuai kerangka WHO & Kemenkes.",
                "Mengetahui hak atas privasi, kerahasiaan pasien, dan layanan kesehatan tanpa stigma.",
                "Mengaitkan tanggung jawab pribadi dengan pengambilan keputusan reproduksi jangka panjang."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Pilar Hak Kesehatan Reproduksi",
                    "isi": (
                        "- **Hak Informasi:** Memperoleh edukasi kesehatan reproduksi berbasis bukti ilmiah.\n"
                        "- **Hak Otonomi & Keamanan:** Bebas dari kekerasan seksual, perkawinan paksa, atau perundungan.\n"
                        "- **Hak Layanan:** Mengakses pemeriksaan kesehatan di Puskesmas atau klinik dengan jaminan kerahasiaan medis."
                    ),
                },
                {
                    "subjudul": "2. Transisi Menuju Kemandirian Kesehatan",
                    "isi": (
                        "Sebagai dewasa muda yang baru beranjak dari masa sekolah, menjaga catatan riwayat kesehatan pribadi, "
                        "memiliki kepesertaan JKN/BPJS yang aktif, serta mengenali fasilitas faskes tingkat pertama sangat penting."
                    ),
                },
            ],
            "poin_penting": [
                "Kewajiban etis menyertai setiap hak: menghormati otonomi dan kesehatan diri maupun orang lain.",
                "Pasien usia dewasa awal berhak meminta penjelasan medis yang jelas dan menjaga privasi rekam medis.",
                "Pengetahuan SRHR yang matang menjadi fondasi perencanaan keluarga sehat di masa depan."
            ],
            "ringkasan": (
                "Pemahaman SRHR pada remaja akhir menekankan kemandirian informasi, hak keamanan tubuh, "
                "dan kesiapan memanfaatkan layanan kesehatan resmi."
            ),
            "layanan_rujukan": "Faskes Tingkat Pertama (Puskesmas/Klinik), PKBI, atau Konseling BKKBN.",
            "referensi": [
                "Montero-Pons et al. (2022). Young Adults Web Information & SRHR.",
                "WHO (2022). Sexual and Reproductive Health and Rights Framework."
            ],
        },
        "topik_2": {
            "id": "topik_2",
            "nomor": 2,
            "kode": "T2",
            "judul": "Fertilitas Dasar & Kesehatan Reproduksi Mandiri",
            "pengantar": (
                "Menjelang fase dewasa muda, memahami dasar-dasar kesuburan (fertilitas), pengaruh gaya hidup, "
                "serta cara menjaga kesehatan reproduksi mandiri sangat berharga bagi perempuan maupun laki-laki."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Fertilitas dipengaruhi kesehatan hormonal, berat badan seimbang, kualitas tidur, "
                "bebas rokok/alkohol, serta pencegahan infeksi organ reproduksi yang tidak terobati."
            ),
            "tujuan": [
                "Memahami konsep masa subur secara ilmiah dan faktor biologis fertilitas pria maupun wanita.",
                "Mengidentifikasi dampak gaya hidup (rokok, begadang, stres kronis, obesitas/kurus ekstrem) terhadap kesuburan.",
                "Mengetahui teknik deteksi dini mandiri seperti SADARI (Periksa Payudara Sendiri)."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Faktor Gaya Hidup & Kesehatan Kesuburan",
                    "isi": (
                        "- **Nutrisi & Berat Badan:** Gizi seimbang (zat besi, asam folat, zink) menjaga kestabilan hormon reproduksi.\n"
                        "- **Bahaya Rokok & Vape:** Nikotin dan racun oksidatif menurunkan kualitas sperma dan mengganggu cadangan folikel ovarium.\n"
                        "- **Kesehatan Menstruasi:** Ketidakteraturan siklus kronis (misalnya indikasi PCOS) sebaiknya dikonsultasikan dini."
                    ),
                },
                {
                    "subjudul": "2. Deteksi Dini Mandiri",
                    "isi": (
                        "Kemenkes RI menganjurkan pemeriksaan **SADARI** (Periksa Payudara Sendiri) secara rutin 7–10 hari "
                        "setelah hari pertama haid untuk mengenali kondisi normal payudara dan mendeteksi benjolan abnormal sejak dini."
                    ),
                },
            ],
            "poin_penting": [
                "Menjaga kesehatan reproduksi jauh sebelum menikah berdampak positif pada kesuburan jangka panjang.",
                "Infeksi saluran reproduksi atau IMS yang dibiarkan tanpa pengobatan berisiko memicu sumbatan saluran dan infertilitas.",
                "Kelola stres akademik maupun pekerjaan dengan olahraga teratur dan tidur cukup."
            ],
            "ringkasan": (
                "Kesehatan reproduksi mandiri mencakup gaya hidup bebas rokok, gizi seimbang, pemantauan siklus, "
                "dan deteksi dini mandiri seperti SADARI."
            ),
            "layanan_rujukan": "Puskesmas (Poli KIA/Umum) atau fasilitas kesehatan kampus/kerja.",
            "referensi": [
                "Kementerian Kesehatan RI (2022). Panduan Deteksi Dini Kanker Payudara (SADARI) & Kesehatan Reproduksi.",
                "WHO (2021). Infertility & Reproductive Health Fact Sheet."
            ],
        },
        "topik_3": {
            "id": "topik_3",
            "nomor": 3,
            "kode": "T3",
            "judul": "Hubungan Sehat, Persetujuan & Pengambilan Keputusan",
            "pengantar": (
                "Di usia 18–21 tahun, individu mulai membangun relasi jangka panjang maupun persiapan menuju pernikahan. "
                "Kemampuan berkomunikasi secara setara, memahami persetujuan (consent), dan mengambil keputusan "
                "bertanggung jawab melindungi kesejahteraan emosional dan fisik."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Persetujuan sejati bersifat sadar, sukarela, dapat dicabut kapan saja, spesifik, "
                "dan bebas dari manipulasi, tekanan finansial, maupun pengaruh alkohol/zat adiktif."
            ),
            "tujuan": [
                "Memahami prinsip persetujuan (consent) yang sadar dan sukarela dalam relasi dewasa awal.",
                "Mengidentifikasi pola relasi manipulatif, koersif, dan kekerasan berbasis gender/elektronik.",
                "Melatih komunikasi asertif mengenai batasan pribadi, nilai hidup, dan kesiapan masa depan."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Prinsip Relasi Setara & Consent",
                    "isi": (
                        "Relasi sehat ditandai saling menghargai batas pribadi, komunikasi terbuka saat berbeda pendapat, "
                        "serta tidak adanya ancaman. Diam, ketakutan, atau ketidakmampuan menolak akibat zat tertentu "
                        "bukan merupakan bentuk persetujuan."
                    ),
                },
                {
                    "subjudul": "2. Perlindungan Hukum & Dukungan Korban",
                    "isi": (
                        "UU TPKS No. 12 Tahun 2022 melindungi warga negara termasuk dari pemaksaan seksual, eksploitasi, "
                        "maupun penyebaran konten intim non-konsensual (non-consensual intimate image sharing)."
                    ),
                },
            ],
            "poin_penting": [
                "Komunikasi sehat membahas batasan dengan jelas sebelum konflik atau tekanan muncul.",
                "Persiapan pernikahan yang matang membutuhkan kesiapan mental, kesehatan reproduksi, dan ekonomi.",
                "Dukung penyintas kekerasan seksual dengan mendengarkan empatik dan menghubungkan ke layanan pendampingan."
            ],
            "ringkasan": (
                "Hubungan sehat di fase remaja akhir bertumpu pada komunikasi setara, persetujuan sukarela, dan "
                "pengambilan keputusan yang melindungi masa depan."
            ),
            "layanan_rujukan": "UPTD PPA daerah, Komnas Perempuan, atau Layanan Konseling Psikologi Puskesmas.",
            "referensi": [
                "Undang-Undang TPKS No. 12 Tahun 2022 Republik Indonesia.",
                "Sewak et al. (2023). Digital Sexual Health Interventions for Young Adults."
            ],
        },
        "topik_4": {
            "id": "topik_4",
            "nomor": 4,
            "kode": "T4",
            "judul": "Pencegahan, Deteksi Dini & Skrining IMS/HIV",
            "pengantar": (
                "Pada usia 18–21 tahun, pengetahuan tentang skrining kesehatan, layanan tes sukarela (VCT), "
                "serta pencegahan IMS/HIV sangat penting agar setiap orang mampu menjaga diri dan melindungi pasangan."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Banyak IMS bersifat asimtomatik (tanpa gejala awal). Skrining medis di fasilitas "
                "kesehatan resmi adalah satu-satunya cara pasti untuk mendeteksi status infeksi."
            ),
            "tujuan": [
                "Mengetahui jenis skrining IMS/HIV yang tersedia secara rahasia dan resmi di Indonesia.",
                "Memahami pencegahan komprehensif termasuk vaksinasi (HPV, Hepatitis B) dan perilaku aman.",
                "Mengetahui kapan harus segera melakukan pemeriksaan ke dokter."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Mengapa Deteksi Dini & VCT Itu Penting?",
                    "isi": (
                        "**VCT (Voluntary Counseling and Testing)** adalah layanan konseling dan tes HIV sukarela yang "
                        "tersedia di Puskesmas dan RSUD secara rahasia. Deteksi dini membuat penanganan medis segera "
                        "dimulai sehingga mencegah komplikasi berat dan memutus rantai penularan."
                    ),
                },
                {
                    "subjudul": "2. Langkah Pencegahan Berbasis Bukti",
                    "isi": (
                        "- Tidak berganti-ganti pasangan seksual dan menghindari perilaku seksual berisiko.\n"
                        "- Hindari penggunaan jarum suntik tidak steril dalam bentuk apa pun.\n"
                        "- Lengkapi vaksinasi pencegahan seperti Hepatitis B dan HPV sesuai anjuran medis."
                    ),
                },
            ],
            "poin_penting": [
                "Jangan menunda pemeriksaan bila muncul luka, benjolan, cairan abnormal, atau nyeri berkemih.",
                "Pemeriksaan kesehatan pranikah membantu pasangan merencanakan keluarga bebas risiko penyakit menular.",
                "Tes laboratorium di Puskesmas bersifat konfidensial (dijaga kerahasiaannya)."
            ],
            "ringkasan": (
                "Pencegahan dan skrining dini IMS/HIV di fasilitas kesehatan resmi menjaga kesehatan jangka panjang "
                "dan kesiapan memasuki fase dewasa muda."
            ),
            "layanan_rujukan": "Poli VCT/IMS Puskesmas, RSUD, atau Halo Kemenkes 1500-567.",
            "referensi": [
                "Kementerian Kesehatan RI (2021). Pedoman Nasional Penanganan IMS & HIV.",
                "Yuliani et al. (2026). Digital Reproductive Health Education Literacy."
            ],
        },
    },

    # ==========================================================================
    # ZONA DEWASA 1: DEWASA MUDA (21–39 TAHUN)
    # ==========================================================================
    "Dewasa_Muda": {
        "topik_1": {
            "id": "topik_1",
            "nomor": 1,
            "kode": "D1",
            "judul": "Persiapan Prakonsepsi & Gaya Hidup Sehat",
            "pengantar": (
                "Bagi kelompok usia reproduktif aktif (21–39 tahun), kualitas kesehatan sebelum terjadinya kehamilan "
                "(prakonsepsi) sangat menentukan kesehatan ibu, ayah, serta tumbuh kembang janin dan bayi."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Persiapan prakonsepsi idealnya dilakukan minimal 3 bulan sebelum merencanakan kehamilan, "
                "mencakup kecukupan asam folat, skrining anemia, imunisasi TT, dan gaya hidup bebas asap rokok."
            ),
            "tujuan": [
                "Memahami komponen pemeriksaan kesehatan prakonsepsi bagi calon ibu dan calon ayah.",
                "Mengetahui peran suplementasi asam folat, zat besi, dan status gizi prakonsepsi.",
                "Mengidentifikasi faktor risiko lingkungan serta gaya hidup yang memengaruhi kesuburan."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Nutrisi & Skrining Prakonsepsi",
                    "isi": (
                        "- **Asam Folat (400 mcg/hari):** Membantu mencegah cacat tabung saraf janin sejak awal kehamilan.\n"
                        "- **Skrining Hemoglobin & Penyakit Penyerta:** Mendeteksi anemia, hipertensi, diabetes, atau talasemia sebelum hamil.\n"
                        "- **Peran Pasangan Pria:** Kualitas sperma sangat dipengaruhi pola makan bergizi, berat badan ideal, serta bebas rokok dan alkohol."
                    ),
                },
                {
                    "subjudul": "2. Imunisasi & Pemeriksaan Pranikah / Prakonsepsi",
                    "isi": (
                        "Kemenkes dan BKKBN menyediakan skrining pranikah (Elsimil / layanan Puskesmas) termasuk pemeriksaan "
                        "imunisasi Tetanus Toxoid (TT), golongan darah, Hepatitis B, serta konseling genetik bila diperlukan."
                    ),
                },
            ],
            "poin_penting": [
                "Kesehatan prakonsepsi merupakan tanggung jawab bersama calon ayah dan calon ibu.",
                "Hentikan paparan asap rokok dan konsumsi obat tanpa resep dokter saat merencanakan kehamilan.",
                "Manfaatkan konsultasi prakonsepsi gratis atau terjangkau di Puskesmas sebelum memulai kehamilan."
            ],
            "ringkasan": (
                "Persiapan prakonsepsi minimal 3 bulan sebelum kehamilan melalui nutrisi, skrining medis, dan gaya "
                "hidup sehat mendukung kehamilan aman dan generasi sehat."
            ),
            "layanan_rujukan": "Poli KIA Puskesmas, Dokter Spesialis Obstetri & Ginekologi (Sp.OG), atau BKKBN.",
            "referensi": [
                "Craig et al. (2025). Preconception Health Knowledge, Attitudes, and Intentions.",
                "Suzuki et al. (2025). Web-Based Preconception Interventions.",
                "Kementerian Kesehatan RI (2022). Buku KIA & Layanan Kesehatan Prakonsepsi."
            ],
        },
        "topik_2": {
            "id": "topik_2",
            "nomor": 2,
            "kode": "D2",
            "judul": "Perencanaan Kehamilan & Kesehatan Reproduksi Usia Produktif",
            "pengantar": (
                "Usia reproduktif ideal (21–35 tahun) serta jarak antar-kehamilan yang terencana membantu menekan risiko "
                "komplikasi kehamilan dan persalinan. Pemahaman antenatal care (ANC) dan tanda bahaya kehamilan sangat krusial."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Pemeriksaan kehamilan teratur (ANC minimal 6 kali sesuai standar Kemenkes), menjaga "
                "jarak kehamilan ideal 2–5 tahun, serta mengenali '4 Terlalu' yang berisiko."
            ),
            "tujuan": [
                "Memahami prinsip perencanaan usia dan jarak kehamilan sehat (menghindari '4 Terlalu').",
                "Mengetahui standar pemeriksaan kehamilan (ANC) dan peran Buku KIA.",
                "Mengenali tanda bahaya kehamilan yang memerlukan penanganan medis segera."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Prinsip '4 Terlalu' & Jarak Kelahiran Ideal",
                    "isi": (
                        "BKKBN menekankan pencegahan risiko **4 Terlalu**: terlalu muda (<20 tahun), terlalu tua (>35 tahun), "
                        "terlalu dekat jarak kelahiran (<2 tahun), dan terlalu banyak jumlah anak. Jarak kelahiran minimal 2–3 tahun "
                        "memberi waktu tubuh ibu pulih sempurna sekaligus mengoptimalkan pengasuhan anak."
                    ),
                },
                {
                    "subjudul": "2. Antenatal Care (ANC) & Tanda Bahaya Kehamilan",
                    "isi": (
                        "Ibu hamil dianjurkan memeriksakan kehamilan minimal **6 kali** (termasuk 2 kali oleh dokter/USG). "
                        "Segera ke fasilitas kesehatan bila muncul tanda bahaya seperti perdarahan jalan lahir, sakit kepala hebat "
                        "dengan penglihatan kabur, bengkak mendadak pada wajah/tangan, demam tinggi, atau gerak janin berkurang."
                    ),
                },
            ],
            "poin_penting": [
                "Dukungan aktif pasangan dalam mendampingi pemeriksaan ANC meningkatkan kesiapan persalinan.",
                "Gunakan Buku Kesehatan Ibu dan Anak (KIA) untuk memantau status gizi dan jadwal kontrol.",
                "Jangan menunda pemeriksaan bila merasakan tanda bahaya selama kehamilan atau masa nifas."
            ],
            "ringkasan": (
                "Perencanaan usia serta jarak kehamilan, pemantauan ANC rutin, dan kewaspadaan terhadap tanda bahaya "
                "merupakan kunci keselamatan ibu dan bayi di usia produktif."
            ),
            "layanan_rujukan": "Poli KIA Puskesmas, Bidan Praktik Mandiri, atau Rumah Sakit Ibu & Anak.",
            "referensi": [
                "Kementerian Kesehatan RI (2023). Pedoman Pelayanan Antenatal Terpadu (ANC 6 Kali).",
                "BKKBN (2022). Panduan Perencanaan Kehamilan Sehat dan Pencegahan Stunting."
            ],
        },
        "topik_3": {
            "id": "topik_3",
            "nomor": 3,
            "kode": "D3",
            "judul": "Literasi Kontrasepsi & Pengambilan Keputusan Pasangan",
            "pengantar": (
                "Pemilihan kontrasepsi bukan semata urusan satu pihak, melainkan keputusan bersama pasangan yang "
                "disesuaikan dengan tujuan reproduksi (menunda, menjarangkan, atau mengakhiri kehamilan) dan kondisi medis."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Metode kontrasepsi terbagi menjadi Metode Kontrasepsi Jangka Panjang (MKJP: IUD, Implan, "
                "MOW/MOP) dan non-MKJP (Pil, Suntik, Kondom), dengan efektivitas serta indikasi medis masing-masing."
            ),
            "tujuan": [
                "Mengenal perbedaan metode kontrasepsi jangka panjang (MKJP) dan non-MKJP.",
                "Memahami cara memilih kontrasepsi berdasarkan tujuan reproduksi dan kondisi kesehatan.",
                "Mendorong komunikasi setara pasangan dalam ber-KB termasuk peran kontrasepsi pria."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Klasifikasi Metode Kontrasepsi Modern",
                    "isi": (
                        "- **Non-Hormonal Jangka Panjang:** AKDR/IUD (efektivitas >99%, tidak mengganggu ASI maupun hormon).\n"
                        "- **Hormonal:** Implan (3 tahun), Suntik KB (1/3 bulan), Pil KB (harus diminum teratur setiap hari).\n"
                        "- **Metode Barier & Pria:** Kondom (memberi perlindungan ganda terhadap kehamilan dan IMS) serta Vasektomi (MOP) bagi pasangan yang mantap tidak menambah anak."
                    ),
                },
                {
                    "subjudul": "2. Konseling Sebelum Memilih KB",
                    "isi": (
                        "Setiap calon akseptor perlu berkonsultasi dengan bidan atau dokter mengenai riwayat tekanan darah, "
                        "migrain, rencana menyusui, serta efek samping wajar agar keputusan bebas dari mitos."
                    ),
                },
            ],
            "poin_penting": [
                "Efektivitas kontrasepsi sangat bergantung pada ketepatan pemakaian dan kesesuaian kondisi medis.",
                "Hanya metode barier (kondom) yang sekaligus membantu melindungi dari penularan IMS.",
                "Keputusan KB terbaik lahir dari diskusi terbuka antara suami dan istri bersama tenaga kesehatan."
            ],
            "ringkasan": (
                "Literasi kontrasepsi memberdayakan pasangan usia muda untuk memilih metode KB yang aman, efektif, "
                "dan selaras dengan rencana keluarga serta kesehatan medis."
            ),
            "layanan_rujukan": "Layanan KB Puskesmas, Klinik BKKBN, atau Dokter/Bidan setempat.",
            "referensi": [
                "Saragih & Damayanti (2025). Efektivitas Intervensi Literasi Kesehatan pada Penggunaan Kontrasepsi.",
                "Vakili et al. (2025). Social Determinants & Sexual Health Literacy.",
                "WHO (2022). Family Planning: A Global Handbook for Providers."
            ],
        },
        "topik_4": {
            "id": "topik_4",
            "nomor": 4,
            "kode": "D4",
            "judul": "Pencegahan IMS & Kapan Mengakses Layanan Kesehatan",
            "pengantar": (
                "Menjaga kesehatan reproduksi di usia dewasa muda juga berarti mengenali gejala infeksi saluran "
                "reproduksi, melakukan skrining serviks atau IMS bila diindikasikan, serta mengetahui kapan harus ke dokter."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Penanganan dini infeksi saluran reproduksi mencegah radang panggul, nyeri kronis, "
                "maupun penularan antar-pasangan (partner treatment)."
            ),
            "tujuan": [
                "Mengenal tanda gejala IMS dan infeksi saluran reproduksi yang perlu segera diperiksakan.",
                "Memahami pentingnya deteksi dini kanker leher rahim (IVA Test / Pap Smear) bagi wanita usia produktif.",
                "Mengetahui alur layanan pemeriksaan resmi tanpa menunda dengan pengobatan sendiri."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Skrining Rutin dan Penanganan Bersama Pasangan",
                    "isi": (
                        "Bila salah satu pasangan terdiagnosis IMS, pengobatan **harus dilakukan pada kedua pasangan** "
                        "agar tidak terjadi infeksi berulang (*ping-pong phenomenon*). Wanita yang sudah aktif secara seksual "
                        "atau menikah juga dianjurkan melakukan **Tes IVA atau Pap Smear** berkala sesuai jadwal Puskesmas."
                    ),
                },
                {
                    "subjudul": "2. Tanda Kapan Harus Segera ke Fasilitas Kesehatan",
                    "isi": (
                        "- Nyeri panggul atau perut bawah yang menetap.\n"
                        "- Perdarahan di luar siklus haid atau setelah berhubungan.\n"
                        "- Luka, benjolan, gatal hebat, atau cairan berbau tidak normal pada area genital."
                    ),
                },
            ],
            "poin_penting": [
                "Jangan membeli antibiotik tanpa resep dokter karena berisiko menyebabkan resistansi kuman.",
                "Tes IVA tersedia terjangkau/gratis melalui BPJS Kesehatan di Puskesmas.",
                "Keterbukaan dengan tenaga medis membantu diagnosis akurat dan cepat pulih."
            ],
            "ringkasan": (
                "Pencegahan IMS, pengobatan bersama pasangan, serta skrining IVA/Pap Smear rutin menjaga kualitas "
                "kesehatan reproduksi pasangan dewasa muda."
            ),
            "layanan_rujukan": "Puskesmas (Poli KIA / IMS / IVA), BPJS Faskes 1, atau Dokter Spesialis.",
            "referensi": [
                "Kementerian Kesehatan RI (2022). Panduan Deteksi Dini Kanker Leher Rahim (IVA) dan IMS.",
                "WHO (2022). Sexually Transmitted Infections Clinical Guidelines."
            ],
        },
    },

    # ==========================================================================
    # ZONA DEWASA 2: DEWASA MADYA / PARUH BAYA (40–59 TAHUN)
    # ==========================================================================
    "Dewasa_Madya": {
        "topik_1": {
            "id": "topik_1",
            "nomor": 1,
            "kode": "D1",
            "judul": "Pemahaman Fisiologis Perimenopause & Menopause",
            "pengantar": (
                "Memasuki rentang usia 40–59 tahun, perempuan mengalami masa transisi alami menuju berakhirnya "
                "siklus menstruasi (perimenopause dan menopause), sementara pria juga mengalami perubahan bertahap "
                "kadar testosteron seiring bertambahnya usia."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Menopause didefinisikan secara klinis setelah seorang perempuan tidak mengalami "
                "menstruasi selama 12 bulan berturut-turut tanpa penyebab medis lain (rata-rata usia 45–55 tahun)."
            ),
            "tujuan": [
                "Membedakan fase perimenopause, menopause, dan pascamenopause secara ilmiah.",
                "Memahami perubahan kadar hormon estrogen dan progesteron pada usia paruh baya.",
                "Menghapus kecemasan dan miskonsepsi bahwa menopause adalah tanda penyakit."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Tahapan Transisi Menopause",
                    "isi": (
                        "- **Perimenopause:** Masa transisi beberapa tahun sebelum menopause ketika fungsi ovarium mulai melambat, "
                        "kadar estrogen berfluktuasi, dan siklus haid menjadi tidak teratur (lebih jarang atau berubah durasi).\n"
                        "- **Menopause:** Tercapai setelah 12 bulan penuh tanpa menstruasi.\n"
                        "- **Pascamenopause:** Fase setelah menopause di mana fokus kesehatan bergeser pada pemeliharaan tulang dan jantung."
                    ),
                },
                {
                    "subjudul": "2. Perubahan Fisiologis pada Pria Usia Paruh Baya",
                    "isi": (
                        "Pada pria usia 40–59 tahun, kadar hormon testosteron dapat menurun perlahan sekitar 1% per tahun "
                        "(*late-onset hypogonadism*). Menjaga kebugaran fisik, kualitas tidur, dan pengelolaan stres membantu "
                        "menjaga vitalitas serta kesehatan metabolik."
                    ),
                },
            ],
            "poin_penting": [
                "Selama masih berada di fase perimenopause (belum genap 12 bulan bebas haid), kehamilan masih mungkin terjadi.",
                "Edukasi terstruktur terbukti meningkatkan kesiapan psikologis menghadapi transisi menopause.",
                "Setiap perempuan mengalami intensitas gejala transisi yang berbeda."
            ],
            "ringkasan": (
                "Perimenopause dan menopause merupakan fase biologis alami usia 40–59 tahun akibat penurunan bertahap "
                "hormon reproduksi, bukan gangguan atau penyakit."
            ),
            "layanan_rujukan": "Puskesmas Poli Umum/Lansia Pra-Usila atau Dokter Spesialis Obstetri & Ginekologi.",
            "referensi": [
                "Gebretatyos et al. (2020). Health Education on Menopause Knowledge and Attitude.",
                "Lee & Kim (2024). Core Content for Menopause Health Literacy (e-Delphi Study)."
            ],
        },
        "topik_2": {
            "id": "topik_2",
            "nomor": 2,
            "kode": "D2",
            "judul": "Pengenalan Gejala Fisik, Psikologis & Tanda Bahaya",
            "pengantar": (
                "Fluktuasi hormon pada masa perimenopause memunculkan beragam gejala fisik maupun emosional. "
                "Mengenali gejala wajar serta membedakannya dari tanda bahaya abnormal (red flags) sangat penting "
                "untuk keselamatan kesehatan di usia paruh baya."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Gejala umum meliputi hot flashes (rasa panas mendadak), keringat malam, gangguan tidur, "
                "perubahan suasana hati, serta kekeringan jaringan intim. Perdarahan setelah menopause adalah TANDA BAHAYA."
            ),
            "tujuan": [
                "Mengidentifikasi gejala vasomotor, urogenital, dan psikologis yang wajar pada transisi menopause.",
                "Mengenali tanda bahaya abnormal seperti perdarahan pascamenopause yang wajib diperiksa dokter.",
                "Memahami hubungan penurunan estrogen dengan risiko osteoporosis dan kesehatan kardiovaskular."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Gejala Umum Transisi Menopause",
                    "isi": (
                        "- **Vasomotor:** *Hot flashes* (sensasi hangat di wajah/leher/dada) dan keringat malam.\n"
                        "- **Urogenital:** Penipisan jaringan mukosa serta berkurangnya pelumasan alami atau sering berkemih.\n"
                        "- **Psikologis & Kognitif:** Mudah lelah, sulit tidur, kecemasan ringan, atau sensitif emosional."
                    ),
                },
                {
                    "subjudul": "2. Tanda Bahaya (Red Flags) yang Harus Diperiksa Medis",
                    "isi": (
                        "Segera konsultasikan ke dokter apabila mengalami:\n"
                        "- **Perdarahan vagina setelah menopause** (setelah 12 bulan lebih tidak haid).\n"
                        "- Perdarahan haid sangat deras/berkepanjangan pada masa perimenopause.\n"
                        "- Nyeri panggul menetap atau keluar cairan berbau tidak wajar."
                    ),
                },
            ],
            "poin_penting": [
                "Perdarahan pascamenopause tidak boleh dianggap normal dan harus dievaluasi dokter untuk menyingkirkan kelainan rahim.",
                "Penurunan estrogen jangka panjang mempercepat pengeroposan tulang (osteoporosis).",
                "Mencatat frekuensi gejala harian membantu dokter memberikan saran penanganan yang tepat."
            ],
            "ringkasan": (
                "Memahami gejala khas perimenopause sekaligus mewaspadai tanda bahaya seperti perdarahan pascamenopause "
                "memastikan intervensi medis dilakukan tepat waktu."
            ),
            "layanan_rujukan": "Faskes Tingkat Pertama / Puskesmas atau Dokter Spesialis Kandungan (Sp.OG).",
            "referensi": [
                "Khandehroo et al. (2024/2025). Menopause Education, Self-Efficacy & Symptom Adaptation RCT.",
                "WHO (2022). Menopause Fact Sheet."
            ],
        },
        "topik_3": {
            "id": "topik_3",
            "nomor": 3,
            "kode": "D3",
            "judul": "Perawatan Diri (Self-Management), Nutrisi & Self-Efficacy",
            "pengantar": (
                "Kepercayaan diri dalam mengelola perubahan tubuh (*self-efficacy*) dan perawatan diri sehari-hari "
                "terbukti secara ilmiah membantu meningkatkan kualitas hidup perempuan maupun pria di usia 40–59 tahun."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Manajemen non-farmakologis mencakup aktivitas fisik beban-tulang (jalan cepat/senam), "
                "asupan kalsium dan vitamin D, latihan otot dasar panggul (Kegel), serta teknik relaksasi tidur."
            ),
            "tujuan": [
                "Menerapkan strategi self-management non-farmakologis untuk meredakan gejala menopause.",
                "Menyusun pola nutrisi ramah tulang dan jantung (kalsium, vitamin D, protein, serat).",
                "Membangun keyakinan diri (self-efficacy) dalam menjaga kebugaran dan keseimbangan emosi."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Langkah Praktis Perawatan Diri Harian",
                    "isi": (
                        "- **Mengatasi Hot Flashes:** Kenakan pakaian berlapis berbahan katun sejuk, hindari pemicu seperti kafein berlebih, makanan terlalu pedas, dan ruangan pengap.\n"
                        "- **Latihan Fisik & Senam Kegel:** Olahraga rutin 150 menit/minggu memperkuat massa tulang dan mencegah inkontinensia urin melalui senam Kegel.\n"
                        "- **Kenyamanan Intim:** Pelembap/pelumas berbahan dasar air yang aman membantu mengurangi rasa kering atau tidak nyaman."
                    ),
                },
                {
                    "subjudul": "2. Nutrisi & Kesehatan Tulang",
                    "isi": (
                        "Cukupi kebutuhan kalsium (susu rendah lemak, ikan teri, tahu/tempe, sayuran hijau) serta vitamin D "
                        "melalui paparan sinar matahari pagi untuk menjaga kepadatan tulang."
                    ),
                },
            ],
            "poin_penting": [
                "Jangan sembarangan mengonsumsi suplemen hormon tanpa konsultasi dokter.",
                "Kualitas tidur yang baik membantu menstabilkan suasana hati dan mengurangi kelelahan siang hari.",
                "Aktivitas sosial dan dukungan komunitas sebaya memperkuat kesejahteraan psikologis paruh baya."
            ],
            "ringkasan": (
                "Perawatan diri aktif melalui nutrisi tulang, olahraga teratur, manajemen hot flashes, dan latihan Kegel "
                "meningkatkan kualitas hidup secara nyata pada fase dewasa madya."
            ),
            "layanan_rujukan": "Posbindu PTM / Puskesmas, Ahli Gizi, atau Klinik Menopause RS.",
            "referensi": [
                "Ardayani & Ahmed (2026). Digital Health Education Interventions for Women Across Menopause Transition.",
                "Khandehroo et al. (2025). Self-Efficacy Intervention in Menopausal Women."
            ],
        },
        "topik_4": {
            "id": "topik_4",
            "nomor": 4,
            "kode": "D4",
            "judul": "Pemeriksaan Kesehatan Berkala & Komunikasi Pasangan",
            "pengantar": (
                "Usia 40–59 tahun merupakan periode kunci untuk pemeriksaan kesehatan preventif berkala sekaligus "
                "menjaga komunikasi pasangan yang penuh pengertian di tengah perubahan fisik dan peran keluarga."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Skrining berkala meliputi pemeriksaan serviks (IVA/Pap Smear), deteksi payudara "
                "(SADANIS/Mamografi sesuai indikasi), tekanan darah, gula darah, kolesterol, dan kepadatan tulang."
            ),
            "tujuan": [
                "Mengetahui daftar skrining kesehatan reproduksi dan metabolik berkala untuk usia 40–59 tahun.",
                "Melatih komunikasi pasangan yang empatik terkait perubahan fisik dan kenyamanan relasi.",
                "Mengetahui peran konsultasi dokter dalam mempertimbangkan terapi medis bila gejala berat."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Jadwal Pemeriksaan Kesehatan Preventif",
                    "isi": (
                        "- **Kesehatan Payudara & Serviks:** Lanjutkan pemeriksaan SADARI bulanan, SADANIS, dan skrining leher rahim sesuai anjuran dokter.\n"
                        "- **Skrining Pria Usia 45–50+:** Diskusikan skrining kesehatan prostat dengan dokter bila ada keluhan berkemih.\n"
                        "- **Kesehatan Metabolik:** Kontrol rutin tekanan darah, profil lipid, dan gula darah di Posbindu/Puskesmas."
                    ),
                },
                {
                    "subjudul": "2. Komunikasi Pasangan yang Saling Mendukung",
                    "isi": (
                        "Perubahan fisik seperti kelelahan, sensitivitas emosi, atau berkurangnya kenyamanan dapat dibicarakan "
                        "secara jujur dan hangat bersama pasangan agar terhindar dari kesalahpahaman dan tetap menjaga keintiman emosional."
                    ),
                },
            ],
            "poin_penting": [
                "Deteksi dini penyakit degeneratif maupun kanker reproduksi meningkatkan peluang pemulihan jauh lebih baik.",
                "Keterlibatan pasangan memahami proses menopause mengurangi tekanan emosional di rumah tangga.",
                "Konsultasikan keluhan gejala berat kepada dokter sebelum memilih terapi apa pun."
            ],
            "ringkasan": (
                "Kombinasi pemeriksaan kesehatan berkala dan komunikasi pasangan yang empatik menjaga kesehatan fisik "
                "serta keharmonisan fase dewasa madya."
            ),
            "layanan_rujukan": "Posbindu PTM / Puskesmas atau Dokter Penyakit Dalam / Kandungan.",
            "referensi": [
                "Kementerian Kesehatan RI (2023). Pedoman Skrining PTM dan Kesehatan Reproduksi Usia Dewasa.",
                "Ardayani & Ahmed (2026). COM-B Model in Digital Menopause Support."
            ],
        },
    },

    # ==========================================================================
    # ZONA DEWASA 3: DEWASA AKHIR / LANJUT USIA (≥60 TAHUN)
    # ==========================================================================
    "Dewasa_Akhir": {
        "topik_1": {
            "id": "topik_1",
            "nomor": 1,
            "kode": "D1",
            "judul": "Perubahan Kesehatan Seksual & Reproduksi Akibat Penuaan",
            "pengantar": (
                "Kesehatan seksual dan reproduksi tetap menjadi bagian penting dari kualitas hidup pada usia "
                "60 tahun ke atas. Memahami perubahan tubuh alami akibat penuaan membantu lansia merasa tenang, "
                "berdaya, dan terhindar dari rasa canggung."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Penuaan membawa perubahan alami seperti penurunan kelenturan jaringan, "
                "perlambatan respons fisik, serta kondisi prostat/urogenital—yang tetap dapat dikelola secara sehat."
            ),
            "tujuan": [
                "Memahami perubahan fisiologis organ reproduksi dan urogenital pada usia lanjut secara santun.",
                "Membedakan perubahan penuaan normal dari keluhan medis seperti pembesaran prostat atau prolaps.",
                "Mengenal cara menjaga kenyamanan fisik secara aman sesuai kondisi kesehatan lansia."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Perubahan Alami Tubuh di Usia ≥60 Tahun",
                    "isi": (
                        "- **Pada Perempuan Lansia:** Kadar estrogen rendah membuat jaringan mukosa menjadi lebih tipis dan kering; "
                        "otot dasar panggul dapat melemah sehingga memengaruhi kontrol buang air kecil.\n"
                        "- **Pada Laki-laki Lansia:** Respons fisik berlangsung lebih perlahan dan kelenjar prostat cenderung membesar seiring usia."
                    ),
                },
                {
                    "subjudul": "2. Kapan Keluhan Usia Lanjut Perlu Diperiksa Dokter?",
                    "isi": (
                        "Konsultasikan ke dokter apabila muncul keluhan sulit buang air kecil atau aliran terputus-putus, "
                        "sering terbangun malam untuk berkemih, nyeri panggul, keluar darah, atau rasa tertekan di area bawah."
                    ),
                },
            ],
            "poin_penting": [
                "Perubahan kecepatan respons tubuh pada usia lanjut adalah hal alami, bukan berarti kesehatan berakhir.",
                "Penyakit kronis seperti diabetes, hipertensi, dan obat-obatan tertentu dapat memengaruhi fungsi vaskular dan energi.",
                "Latihan Kegel dan jalan santai tetap bermanfaat menjaga kekuatan otot panggul pada lansia."
            ],
            "ringkasan": (
                "Memahami perubahan fisiologis akibat penuaan serta mengenali keluhan urogenital menjaga kenyamanan "
                "dan kemandirian kesehatan di usia ≥60 tahun."
            ),
            "layanan_rujukan": "Poli Lansia (Santun Lansia) di Puskesmas atau Posyandu Lansia.",
            "referensi": [
                "Stowell et al. (2023). Promoting Sexual Health in Older Adults (Rapid Reviews).",
                "Kementerian Kesehatan RI (2022). Pedoman Pelayanan Kesehatan Santun Lansia di Puskesmas."
            ],
        },
        "topik_2": {
            "id": "topik_2",
            "nomor": 2,
            "kode": "D2",
            "judul": "Pencegahan IMS Non-Farmakologis & Persepsi Risiko Usia Lanjut",
            "pengantar": (
                "Miskonsepsi bahwa kelompok usia lanjut tidak lagi berisiko terkena Infeksi Menular Seksual (IMS) "
                "sering membuat pencegahan dan skrining terabaikan. Literasi risiko yang tepat melindungi kesehatan lansia."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Kelompok usia ≥50–60 tahun tetap dapat berisiko tertular IMS maupun infeksi saluran "
                "kemih/reproduksi jika terpapar faktor risiko—pencegahan dan edukasi tetap relevan di semua usia."
            ),
            "tujuan": [
                "Meluruskan miskonsepsi mengenai risiko IMS pada populasi usia lanjut.",
                "Memahami langkah pencegahan non-farmakologis (edukasi, penggunaan pelindung bila diperlukan, kebersihan).",
                "Mengetahui pentingnya keterbukaan saat pemeriksaan medis untuk deteksi tepat."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Mengapa Persepsi Risiko pada Lansia Sering Rendah?",
                    "isi": (
                        "Tinjauan sistematis menunjukkan banyak lansia menganggap pencegahan IMS hanya untuk usia muda, "
                        "dan jaringan mukosa yang lebih tipis pada usia lanjut sebenarnya lebih rentan mengalami iritasi atau luka kecil. "
                        "Karena itu edukasi preventif yang bebas rasa malu tetap sangat bermanfaat."
                    ),
                },
                {
                    "subjudul": "2. Pencegahan Praktis & Non-Farmakologis",
                    "isi": (
                        "- Menjaga kesetiaan dengan satu pasangan yang sehat atau menggunakan pengaman (kondom + pelumas berbahan air) bila diperlukan.\n"
                        "- Menjaga kebersihan area urogenital secara lembut tanpa sabun keras.\n"
                        "- Tidak ragu meminta tes skrining sederhana saat memeriksakan keluhan ke dokter."
                    ),
                },
            ],
            "poin_penting": [
                "Edukasi pencegahan IMS tetap relevan bagi usia lanjut tanpa mengenal batas usia.",
                "Gejala infeksi pada lansia terkadang mirip infeksi saluran kemih biasa sehingga perlu pemeriksaan dokter.",
                "Menghindari stigma membuat lansia lebih nyaman menjaga kesehatan dirinya."
            ],
            "ringkasan": (
                "Kesadaran risiko yang realistis dan langkah pencegahan sederhana membantu menjaga kesehatan reproduksi "
                "serta mencegah keterlambatan diagnosis pada usia lanjut."
            ),
            "layanan_rujukan": "Poli Lansia / Poli Umum Puskesmas terdekat.",
            "referensi": [
                "Co et al. (2023). Non-Pharmacological STI Prevention in Older Adults: A Systematic Review.",
                "Stowell et al. (2023). Sexual Health Support for Adults Aged 50+."
            ],
        },
        "topik_3": {
            "id": "topik_3",
            "nomor": 3,
            "kode": "D3",
            "judul": "Kesejahteraan Psikososial & Sexual Self-Efficacy",
            "pengantar": (
                "Uji klinis terbaru membuktikan bahwa edukasi kesehatan yang ramah usia lanjut meningkatkan kesehatan "
                "psikologis, keharmonisan sosial, dan kepercayaan diri (*sexual self-efficacy*) pada kelompok lansia."
            ),
            "materi_dasar": (
                "Prasyarat dasar: Keintiman emosional, rasa aman, kasih sayang, dan penerimaan diri merupakan kebutuhan "
                "psikososial manusia sepanjang hayat—termasuk pada usia ≥60 tahun."
            ),
            "tujuan": [
                "Memahami hubungan antara kesehatan psikologis, dukungan sosial, dan kesejahteraan usia lanjut.",
                "Mengenal konsep *sexual self-efficacy* sebagai rasa percaya diri merawat kesehatan dan keintiman sehat.",
                "Menghargai ragam ekspresi kasih sayang dan kedekatan emosional pasangan di usia senja."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Kebutuhan Kasih Sayang & Kesehatan Mental Lansia",
                    "isi": (
                        "Rasa memiliki, komunikasi hangat, sentuhan penuh kasih (berpegangan tangan, pelukan hangat), "
                        "serta saling menghargai menjaga kesehatan jiwa lansia dan mengurangi rasa kesepian."
                    ),
                },
                {
                    "subjudul": "2. Membangun Kepercayaan Diri (Self-Efficacy)",
                    "isi": (
                        "Memiliki informasi yang benar tentang kondisi tubuh sendiri membantu lansia mengambil keputusan "
                        "perawatan diri secara mandiri, berdiskusi dengan pasangan secara tenang, dan aktif menjaga kebugaran."
                    ),
                },
            ],
            "poin_penting": [
                "Keintiman sehat pada usia lanjut mencakup kedekatan emosional, empati, dan saling merawat.",
                "Tetap aktif bersosialisasi di komunitas atau Posyandu Lansia mendukung kesejahteraan mental.",
                "Penerimaan terhadap perubahan tubuh di usia senja menumbuhkan ketenangan batin."
            ],
            "ringkasan": (
                "Edukasi yang suportif memperkuat kesejahteraan psikososial, rasa percaya diri, dan kualitas "
                "hubungan yang bermakna pada masa dewasa akhir."
            ),
            "layanan_rujukan": "Posyandu Lansia, Poli Lansia Puskesmas, atau Konseling Keluarga.",
            "referensi": [
                "Shojaee, Taheri, & Aazami (2026). Sexual Health Education Improves Psychological Health & Sexual Self-Efficacy in Older Women (RCT).",
                "WHO (2022). Healthy Ageing & Well-being Guidelines."
            ],
        },
        "topik_4": {
            "id": "topik_4",
            "nomor": 4,
            "kode": "D4",
            "judul": "Komunikasi Sehat Tanpa Stigma (Ageism) & Rujukan Tenaga Medis",
            "pengantar": (
                "Hambatan terbesar pada usia lanjut sering kali bukan kurangnya kepedulian, melainkan rasa malu atau "
                "prasangka sosial (*ageism*) bahwa topik kesehatan seksual dan reproduksi tidak pantas ditanyakan di usia tua."
            ),
            "materi_dasar": (
                "Prasyarat dasar: *Ageism* adalah stereotip atau diskriminasi berbasis usia. Lansia memiliki hak yang sama "
                "untuk berkonsultasi secara terbuka, santun, dan aman dengan dokter atau tenaga kesehatan."
            ),
            "tujuan": [
                "Mengenali dan mengatasi hambatan *ageism* saat mencari informasi kesehatan di usia lanjut.",
                "Mempraktikkan langkah mempersiapkan pertanyaan saat berkonsultasi ke dokter atau Puskesmas.",
                "Mengetahui saluran layanan kesehatan ramah lansia (Santun Lansia) yang resmi dan tepercaya."
            ],
            "penjelasan": [
                {
                    "subjudul": "1. Melawan Stigma Ageism dengan Komunikasi Terbuka",
                    "isi": (
                        "Tenaga medis profesional siap mendengar keluhan apa pun tanpa memandang usia. "
                        "Anda tidak perlu merasa sungkan menanyakan keluhan kekeringan, nyeri, inkontinensia, maupun "
                        "efek samping obat rutin terhadap kesehatan reproduksi Anda."
                    ),
                },
                {
                    "subjudul": "2. Tips Praktis Berkonsultasi dengan Tenaga Medis",
                    "isi": (
                        "1. **Catat Sebelum Berangkat:** Tulis 2–3 pertanyaan utama atau daftar obat yang sedang dikonsumsi.\n"
                        "2. **Jelaskan dengan Jelas:** Sebutkan sejak kapan gejala dirasakan dan apakah mengganggu aktivitas.\n"
                        "3. **Gunakan Layanan Resmi:** Manfaatkan Poli Santun Lansia di Puskesmas yang ramah dan terjangkau."
                    ),
                },
            ],
            "poin_penting": [
                "Tidak ada kata terlalu tua untuk bertanya tentang kesehatan diri kepada tenaga medis profesional.",
                "Membawa catatan obat rutin (hipertensi, diabetes, jantung) membantu dokter memberi solusi yang aman.",
                "Libatkan keluarga atau pendamping terpercaya apabila membutuhkan bantuan akses ke fasilitas kesehatan."
            ],
            "ringkasan": (
                "Komunikasi yang santun dan bebas stigma ageism memastikan kelompok dewasa akhir memperoleh hak "
                "edukasi dan pelayanan kesehatan reproduksi yang bermartabat."
            ),
            "layanan_rujukan": "Poli Santun Lansia Puskesmas, Rumah Sakit rujukan BPJS, atau Halo Kemenkes 1500-567.",
            "referensi": [
                "Ebor & Sutton (2025). Improving Sexual Health Communication with Older Adults.",
                "Kementerian Kesehatan RI (2022). Pedoman Pelayanan Kesehatan Lanjut Usia."
            ],
        },
    },
}


def get_topics_for_age_range(age_range_key="Remaja_Awal"):
    """Mengembalikan daftar 4 modul pilar topik untuk rentang usia terpilih."""
    if age_range_key not in MATERI_BY_AGE_RANGE:
        age_range_key = "Remaja_Awal"
    return list(MATERI_BY_AGE_RANGE[age_range_key].values())


def get_all_topics(age_range_key="Remaja_Awal"):
    """Alias untuk mengambil daftar modul topik sesuai rentang usia."""
    return get_topics_for_age_range(age_range_key)


def get_topic_by_id(topic_id, age_range_key="Remaja_Awal"):
    """Mengembalikan materi topik tertentu berdasarkan ID pilar dan rentang usia."""
    if age_range_key not in MATERI_BY_AGE_RANGE:
        age_range_key = "Remaja_Awal"
    return MATERI_BY_AGE_RANGE[age_range_key].get(topic_id)
