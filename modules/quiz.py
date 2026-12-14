"""
Modul Kuis Diagnostik ReproGuide
Menyediakan bank soal 4 pilar x 5 soal = 20 soal per rentang usia (total 120 soal)
untuk 6 kategori rentang usia pada Zona Remaja dan Zona Dewasa.
"""


def _q(qid, pertanyaan, pilihan, jawaban_benar, penjelasan):
    return {
        "id": qid,
        "pertanyaan": pertanyaan,
        "pilihan": pilihan,
        "jawaban_benar": jawaban_benar,
        "penjelasan": penjelasan,
    }


BANK_SOAL_BY_AGE_RANGE = {
    # ==========================================================================
    # 1. REMAJA AWAL (10–14 TAHUN)
    # ==========================================================================
    "Remaja_Awal": {
        "topik_1": [
            _q(1, "Apa pengertian yang paling tepat mengenai masa pubertas?", [
                "A. Tahap transisi alami dari anak-anak menuju kedewasaan dan kematangan reproduksi",
                "B. Penyakit musiman yang dialami anak usia belasan tahun",
                "C. Proses berhentinya pertumbuhan fisik manusia",
                "D. Masa di mana seseorang tidak perlu bimbingan orang tua"
            ], 0, "Pubertas adalah tahap perkembangan alami ketika organ reproduksi mulai matang."),
            _q(2, "Hormon utama yang memicu perubahan fisik pada remaja laki-laki saat pubertas adalah...", [
                "A. Insulin", "B. Testosteron", "C. Melatonin", "D. Tiroksin"
            ], 1, "Testosteron diproduksi testis dan memicu perubahan suara, otot, serta rambut halus."),
            _q(3, "Hormon utama yang memicu perkembangan payudara dan siklus menstruasi pada remaja perempuan adalah...", [
                "A. Estrogen dan Progesteron", "B. Adrenalin", "C. Glukagon", "D. Kortisol"
            ], 0, "Estrogen dan progesteron berperan mengatur perkembangan fisik dan siklus haid perempuan."),
            _q(4, "Manakah yang termasuk ciri kelamin primer pada remaja?", [
                "A. Suara menjadi berat", "B. Tumbuh jerawat",
                "C. Mimpi basah pada laki-laki dan menarche pada perempuan", "D. Bahu melebar"
            ], 2, "Ciri kelamin primer berkaitan langsung dengan pematangan organ reproduksi."),
            _q(5, "Jika bingung menghadapi perubahan tubuh saat pubertas, kepada siapa sebaiknya kamu bertanya?", [
                "A. Akun anonim di media sosial", "B. Orang tua, guru BK, atau petugas Puskesmas",
                "C. Orang asing yang baru dikenal", "D. Menyimpannya sendiri hingga cemas"
            ], 1, "Orang tua, guru BK, dan tenaga kesehatan adalah sumber informasi yang aman dan tepercaya."),
        ],
        "topik_2": [
            _q(1, "Secara biologis, apa penyebab keluarnya darah menstruasi?", [
                "A. Luka infeksi di rahim", "B. Luruhnya dinding rahim karena sel telur tidak dibuahi",
                "C. Racun sisa makanan", "D. Alergi makanan pedas"
            ], 1, "Jika sel telur tidak dibuahi, dinding rahim meluruh secara alami sebagai darah haid."),
            _q(2, "Berapa jam sekali pembalut sebaiknya diganti saat menstruasi?", [
                "A. Setiap 4 hingga 5 jam sekali", "B. Cukup 1 kali sehari",
                "C. Setiap 24 jam sekali", "D. Hanya jika sudah meluap"
            ], 0, "Mengganti pembalut setiap 4–5 jam mencegah kelembapan berlebih dan perkembangbiakan kuman."),
            _q(3, "Bagaimana arah membilas area kewanitaan yang benar?", [
                "A. Dari belakang ke depan", "B. Dari depan ke belakang menuju anus",
                "C. Bolak-balik secara acak", "D. Tidak perlu dibilas air"
            ], 1, "Membilas dari depan ke belakang mencegah kuman dari anus masuk ke saluran kemih/vagina."),
            _q(4, "Bahan pakaian dalam yang paling dianjurkan untuk kesehatan organ reproduksi adalah...", [
                "A. Plastik kedap udara", "B. Katun yang menyerap keringat",
                "C. Nilon tebal", "D. Wol panas"
            ], 1, "Bahan katun menyerap keringat dengan baik sehingga menjaga area pribadi tetap kering."),
            _q(5, "Apakah mimpi basah pada remaja laki-laki merupakan tanda penyakit?", [
                "A. Ya, tanda infeksi", "B. Tidak, itu proses biologis alami pengeluaran cairan sperma saat tidur",
                "C. Ya, karena kurang tidur", "D. Ya, harus minum antibiotik"
            ], 1, "Mimpi basah adalah peristiwa biologis normal dan sehat pada remaja laki-laki."),
        ],
        "topik_3": [
            _q(1, "Bagian tubuh mana yang tergolong area pribadi dan tidak boleh disentuh sembarangan?", [
                "A. Rambut dan telapak tangan", "B. Bibir, dada, area kemaluan, dan bokong",
                "C. Siku dan lutut", "D. Tumit kaki"
            ], 1, "Area yang tertutup pakaian dalam/renang adalah area pribadi yang wajib dilindungi."),
            _q(2, "Manakah contoh dari 'sentuhan aman'?", [
                "A. Sentuhan pada area pribadi di tempat sepi", "B. Jabat tangan ramah atau tepukan penyemangat di pundak di depan kelas",
                "C. Sentuhan yang disertai ancaman", "D. Memaksa memegang area pribadi orang lain"
            ], 1, "Sentuhan aman bersifat wajar, terbuka, dan membuat nyaman."),
            _q(3, "Apa ciri dari 'sentuhan membingungkan atau mencurigakan'?", [
                "A. Membuat risih, takut, atau disertai pesan agar merahasiakannya",
                "B. Pemeriksaan dokter didampingi orang tua", "C. Pelukan hangat ibu", "D. Salam hormat di hari raya"
            ], 0, "Rasa tidak nyaman dan permintaan merahasiakan sentuhan adalah tanda bahaya."),
            _q(4, "Kapan seseorang diperbolehkan memeriksa area pribadi tubuhmu?", [
                "A. Siapa saja asal meminta izin", "B. Dokter resmi untuk pemeriksaan medis dengan pendampingan orang tua/wali",
                "C. Teman sebaya di ruang kosong", "D. Orang asing yang memberi hadiah"
            ], 1, "Pemeriksaan medis area pribadi wajib didampingi orang tua atau wali sah."),
            _q(5, "Sikap yang tepat dalam membangun relasi pertemanan yang sehat adalah...", [
                "A. Mengejek fisik teman", "B. Saling menghormati batasan dan tidak melakukan perundungan",
                "C. Memaksa teman menuruti kemauan kita", "D. Menyebarkan rahasia teman"
            ], 1, "Relasi sehat dibangun di atas rasa hormat, kejujuran, dan tanpa paksaan."),
        ],
        "topik_4": [
            _q(1, "Apa tiga langkah perlindungan diri saat menghadapi ancaman kekerasan seksual?", [
                "A. Diam, menangis, dan sembunyi", "B. TOLAK (katakan tidak), LARI (ke tempat aman), dan LAPOR",
                "C. Mengunggah ke media sosial tanpa melapor", "D. Meminta uang damai"
            ], 1, "Langkah TOLAK–LARI–LAPOR membantu melindungi diri dan segera mendapat pertolongan."),
            _q(2, "Jika ada kenalan di internet meminta foto bagian tubuh pribadimu dengan iming-iming hadiah, sikap yang benar adalah...", [
                "A. Mengirimkannya karena tergiur hadiah", "B. Menolak tegas, memblokir akun, dan melapor ke orang tua/guru",
                "C. Mengirimkan foto teman lain", "D. Melanjutkan percakapan rahasia"
            ], 1, "Itu modus cyber grooming; segera tolak, blokir, dan laporkan."),
            _q(3, "Apa yang dimaksud dengan 'victim blaming'?", [
                "A. Menghukum pelaku kejahatan", "B. Sikap keliru menyalahkan korban atas terjadinya kekerasan seksual",
                "C. Memberi bantuan medis kepada korban", "D. Mencari saksi mata"
            ], 1, "Korban tidak pernah bersalah; pelaku sepenuhnya bertanggung jawab atas kejahatannya."),
            _q(4, "Undang-Undang di Indonesia yang melindungi masyarakat dari tindak pidana kekerasan seksual adalah...", [
                "A. UU TPKS No. 12 Tahun 2022", "B. UU Lalu Lintas",
                "C. UU Kepabeanan", "D. UU Hak Paten"
            ], 0, "UU TPKS No. 12 Tahun 2022 memberikan perlindungan menyeluruh bagi korban kekerasan seksual."),
            _q(5, "Jika teman bercerita pernah mengalami perlakuan tidak sopan, sikap empati yang tepat adalah...", [
                "A. Menyebarkannya menjadi gosip", "B. Mendengarkan tanpa menghakimi dan mendampingi melapor ke orang dewasa tepercaya",
                "C. Menertawakannya", "D. Menyuruhnya diam selamanya"
            ], 1, "Dukungan empatik dan pendampingan melapor membantu korban memperoleh perlindungan."),
        ],
    },

    # ==========================================================================
    # 2. REMAJA PERTENGAHAN (15–17 TAHUN)
    # ==========================================================================
    "Remaja_Pertengahan": {
        "topik_1": [
            _q(1, "Organ reproduksi perempuan yang berfungsi menghasilkan sel telur (ovum) adalah...", [
                "A. Uretra", "B. Ovarium", "C. Rahim", "D. Tuba falopi"
            ], 1, "Ovarium memproduksi sel telur serta hormon estrogen dan progesteron."),
            _q(2, "Organ reproduksi laki-laki yang berfungsi memproduksi sperma dan testosteron adalah...", [
                "A. Testis", "B. Ginjal", "C. Kantung kemih", "D. Hati"
            ], 0, "Testis di dalam skrotum memproduksi sel sperma dan hormon testosteron."),
            _q(3, "Proses pelepasan sel telur matang dari ovarium disebut...", [
                "A. Menstruasi", "B. Ovulasi", "C. Implantasi", "D. Fertilisasi"
            ], 1, "Ovulasi terjadi ketika sel telur matang dilepaskan oleh ovarium."),
            _q(4, "Apa fungsi utama rahim (uterus) dalam sistem reproduksi perempuan?", [
                "A. Menyaring urine", "B. Tempat berkembangnya janin bila terjadi pembuahan",
                "C. Menghasilkan sel darah merah", "D. Mengatur suhu tubuh"
            ], 1, "Rahim melindungi dan memberi nutrisi bagi perkembangan janin."),
            _q(5, "Mengapa remaja putri perlu memperhatikan asupan zat besi saat menstruasi?", [
                "A. Untuk mencegah anemia defisiensi besi", "B. Agar rambut cepat panjang",
                "C. Agar tidak mengantuk di malam hari", "D. Untuk mengganti hormon"
            ], 0, "Kehilangan darah saat haid meningkatkan kebutuhan zat besi untuk mencegah anemia."),
        ],
        "topik_2": [
            _q(1, "Keputihan yang tergolong normal (fisiologis) memiliki ciri...", [
                "A. Berbau amis menyengat dan gatal", "B. Bening atau putih susu encer, tidak berbau tajam, dan tidak gatal",
                "C. Berwarna hijau berbuih", "D. Disertai nyeri berkemih"
            ], 1, "Keputihan fisiologis tidak berbau menyengat dan tidak menimbulkan gatal/nyeri."),
            _q(2, "Mengapa praktik douching (membilas bagian dalam vagina dengan cairan kimia) tidak dianjurkan?", [
                "A. Terlalu mahal", "B. Merusak keseimbangan pH dan membunuh bakteri baik pelindung",
                "C. Membuat kulit kering", "D. Mengubah warna pakaian"
            ], 1, "Douching mengganggu flora normal vagina sehingga justru memicu infeksi."),
            _q(3, "Berapa rentang panjang siklus menstruasi yang umumnya dianggap normal?", [
                "A. 5–10 hari", "B. 21–35 hari", "C. 60–90 hari", "D. 100–120 hari"
            ], 1, "Siklus menstruasi normal umumnya berkisar antara 21 hingga 35 hari."),
            _q(4, "Setelah berolahraga dan berkeringat banyak, kebiasaan yang tepat untuk kesehatan reproduksi adalah...", [
                "A. Memakai celana olahraga lembap seharian", "B. Segera mengganti pakaian dalam yang kering berbahan katun",
                "C. Tidak perlu mandi", "D. Memakai celana ketat sintetis"
            ], 1, "Kelembapan berkepanjangan memicu pertumbuhan jamur kulit."),
            _q(5, "Kapan nyeri haid perlu dikonsultasikan ke dokter?", [
                "A. Jika terasa sangat berat hingga melumpuhkan aktivitas atau disertai perdarahan berlebihan",
                "B. Jika terasa pegal ringan sehari", "C. Tidak perlu diperiksa selamanya", "D. Hanya jika terjadi di hari libur"
            ], 0, "Nyeri berat atau perdarahan berlebihan dapat menjadi tanda kondisi medis yang perlu evaluasi."),
        ],
        "topik_3": [
            _q(1, "Bagi remaja usia 15–17 tahun, langkah paling aman mencegah kehamilan dini dan IMS adalah...", [
                "A. Menunda hubungan seksual (abstinence) dan fokus pada pengembangan diri",
                "B. Mengonsumsi antibiotik rutin", "C. Mengikuti tekanan teman sebaya", "D. Menghindari olahraga"
            ], 0, "Abstinensia merupakan pencegahan paling efektif pada usia remaja."),
            _q(2, "Manakah contoh perilaku kekerasan atau kontrol tidak sehat dalam pacaran?", [
                "A. Menghormati privasi pasangan", "B. Mengancam menyebarkan foto pribadi bila permintaan ditolak",
                "C. Mendukung prestasi belajar", "D. Berkomunikasi dengan sopan"
            ], 1, "Ancaman penyebaran konten pribadi merupakan bentuk kekerasan dan pemaksaan."),
            _q(3, "Apakah persetujuan (consent) dianggap sah jika diberikan karena takut atau di bawah ancaman?", [
                "A. Sah", "B. Tidak sah, karena persetujuan harus sukarela tanpa paksaan",
                "C. Sah jika lewat pesan teks", "D. Tergantung situasi"
            ], 1, "Persetujuan hanya sah apabila diberikan secara sadar dan bebas dari tekanan."),
            _q(4, "Kekerasan seksual berbasis elektronik (KSBE) seperti menyebarkan foto intim tanpa izin diatur hukum dalam...", [
                "A. UU TPKS No. 12 Tahun 2022", "B. UU Perdagangan",
                "C. UU Lalu Lintas", "D. Peraturan sekolah saja"
            ], 0, "UU TPKS menindak tegas kekerasan seksual fisik maupun berbasis elektronik."),
            _q(5, "Salah satu risiko medis kehamilan pada usia remaja adalah...", [
                "A. Daya tahan tubuh meningkat drastis", "B. Risiko anemia berat, preeklampsia, dan persalinan prematur",
                "C. Tidak ada risiko medis sama sekali", "D. Tinggi badan bertambah cepat"
            ], 1, "Organ reproduksi remaja belum siap optimal sehingga berisiko komplikasi kehamilan."),
        ],
        "topik_4": [
            _q(1, "Mengapa infeksi seperti Klamidia sering tidak disadari pada tahap awal?", [
                "A. Karena sering kali tidak menimbulkan gejala nyata (asimtomatik)", "B. Karena hanya menyerang anak kecil",
                "C. Karena sembuh sendiri dalam 1 jam", "D. Karena bukan penyakit menular"
            ], 0, "Banyak IMS bersifat tanpa gejala awal namun dapat memicu radang panggul bila tidak diobati."),
            _q(2, "Vaksinasi yang direkomendasikan Kemenkes untuk mencegah infeksi virus penyebab kanker serviks adalah...", [
                "A. Vaksin HPV", "B. Vaksin BCG", "C. Vaksin Polio", "D. Vaksin Campak"
            ], 0, "Vaksin HPV efektif mencegah infeksi Human Papillomavirus penyebab kanker leher rahim."),
            _q(3, "Jalur penularan HIV yang NYATA adalah melalui...", [
                "A. Bersalaman dan berpelukan", "B. Kontak seksual tidak aman dan jarum suntik tidak steril",
                "C. Gigitan nyamuk", "D. Kolam renang umum"
            ], 1, "HIV menular melalui cairan tubuh tertentu (darah, cairan seksual, ASI), bukan kontak sosial."),
            _q(4, "Saat membaca informasi kesehatan reproduksi di media sosial, langkah literasi digital yang tepat adalah...", [
                "A. Langsung mempercayai video viral tanpa sumber", "B. Memeriksa rujukan resmi (Kemenkes/WHO/dokter) dan mewaspadai klaim instan",
                "C. Membeli obat tanpa izin BPOM", "D. Menyebarkan ke grup teman sebelum cek fakta"
            ], 1, "Verifikasi ke sumber medis terpercaya melindungi remaja dari hoaks kesehatan."),
            _q(5, "Sikap yang benar terhadap Orang dengan HIV/AIDS (ODHA) adalah...", [
                "A. Mengucilkan dari pergaulan", "B. Bersikap empati dan tidak mendiskriminasi",
                "C. Melarang menggunakan fasilitas umum", "D. Menyebarkan status kesehatannya"
            ], 1, "HIV tidak menular lewat interaksi sehari-hari sehingga diskriminasi harus dihentikan."),
        ],
    },

    # ==========================================================================
    # 3. REMAJA AKHIR (18–21 TAHUN)
    # ==========================================================================
    "Remaja_Akhir": {
        "topik_1": [
            _q(1, "Apa inti dari Hak Kesehatan Seksual dan Reproduksi (SRHR) bagi usia 18–21 tahun?", [
                "A. Kebebasan tanpa tanggung jawab", "B. Hak memperoleh informasi akurat, keamanan tubuh, privasi medis, dan layanan tanpa stigma",
                "C. Kewajiban menghindari fasilitas kesehatan", "D. Larangan bertanya ke dokter"
            ], 1, "SRHR menjamin akses informasi ilmiah, keamanan dari paksaan, dan kerahasiaan layanan medis."),
            _q(2, "Hak pasien atas kerahasiaan informasi kesehatannya di fasilitas medis disebut...", [
                "A. Konfidensialitas medis", "B. Publikasi terbuka", "C. Konsumsi publik", "D. Promosi kesehatan"
            ], 0, "Tenaga kesehatan wajib menjaga kerahasiaan rekam medis pasien."),
            _q(3, "Mengapa kepemilikan jaminan kesehatan (JKN/BPJS) penting pada fase transisi dewasa?", [
                "A. Memudahkan akses pemeriksaan preventif dan pengobatan di Faskes Tingkat Pertama",
                "B. Hanya untuk syarat melamar kerja", "C. Tidak berguna bagi usia muda", "D. Hanya berlaku di luar negeri"
            ], 0, "Akses faskes resmi menjamin layanan kesehatan reproduksi yang terjangkau dan aman."),
            _q(4, "Kewajiban etis yang menyertai hak kesehatan reproduksi adalah...", [
                "A. Menghormati otonomi, persetujuan, dan kesehatan diri sendiri maupun orang lain",
                "B. Memaksakan kehendak kepada pasangan", "C. Mengabaikan skrining kesehatan", "D. Menyebarkan informasi tanpa fakta"
            ], 0, "Setiap hak selalu diiringi tanggung jawab menjaga keselamatan diri dan sesama."),
            _q(5, "Sumber layanan resmi yang dapat diakses usia 18–21 tahun untuk konseling kesehatan reproduksi adalah...", [
                "A. Puskesmas, klinik resmi, atau PKBI", "B. Akun jual beli obat online",
                "C. Forum anonim tanpa dokter", "D. Iklan pengobatan alternatif tanpa izin"
            ], 0, "Puskesmas, rumah sakit, dan lembaga resmi menyediakan konseling berbasis medis."),
        ],
        "topik_2": [
            _q(1, "Kapan pemeriksaan payudara sendiri (SADARI) dianjurkan dilakukan setiap bulan?", [
                "A. 7–10 hari setelah hari pertama menstruasi", "B. Hanya setahun sekali",
                "C. Saat sedang demam tinggi", "D. Tidak perlu dilakukan usia muda"
            ], 0, "Pada hari ke-7 hingga ke-10 setelah haid pertama, jaringan payudara lebih lunak sehingga mudah diperiksa."),
            _q(2, "Kebiasaan gaya hidup yang terbukti dapat menurunkan kualitas sperma dan cadangan sel telur adalah...", [
                "A. Merokok/vape, stres kronis, dan kurang tidur", "B. Olahraga teratur",
                "C. Mengonsumsi sayur dan buah", "D. Minum air putih cukup"
            ], 0, "Zat oksidatif pada rokok/vape dan stres kronis berdampak negatif pada kesuburan."),
            _q(3, "Infeksi saluran reproduksi atau IMS yang dibiarkan tanpa pengobatan dapat menyebabkan...", [
                "A. Sumbatan saluran reproduksi dan risiko infertilitas", "B. Peningkatan kesuburan",
                "C. Kekebalan permanen", "D. Tidak ada dampak jangka panjang"
            ], 0, "Infeksi kronis dapat merusak jaringan tuba falopi maupun saluran sperma."),
            _q(4, "Zat gizi mikro yang penting disiapkan sejak dini untuk mendukung kesehatan darah dan reproduksi adalah...", [
                "A. Zat besi dan asam folat", "B. Gula tambahan berlebih",
                "C. Lemak trans", "D. Natrium tinggi"
            ], 0, "Zat besi mencegah anemia dan asam folat penting untuk regenerasi sel."),
            _q(5, "Jika mengalami siklus haid sangat tidak teratur dalam jangka panjang, langkah bijak adalah...", [
                "A. Memeriksakan diri ke dokter untuk evaluasi hormonal", "B. Minum jamu peluntur tanpa aturan",
                "C. Mengabaikannya bertahun-tahun", "D. Mengikuti saran pengobatan acak di internet"
            ], 0, "Evaluasi dokter membantu mendeteksi dini kondisi seperti PCOS atau gangguan tiroid."),
        ],
        "topik_3": [
            _q(1, "Apa syarat utama persetujuan (consent) yang sehat dalam relasi dewasa awal?", [
                "A. Sadar, sukarela, spesifik, dan dapat dicabut kapan saja tanpa ancaman",
                "B. Diberikan di bawah pengaruh alkohol", "C. Karena takut ditinggalkan pasangan",
                "D. Sekali setuju berarti berlaku selamanya"
            ], 0, "Consent sejati selalu bersifat sadar, bebas paksaan, dan menghormati hak menolak."),
            _q(2, "Tindakan menyebarkan foto atau video intim pasangan tanpa izin termasuk...", [
                "A. Tindak pidana kekerasan seksual berbasis elektronik", "B. Hal pribadi yang tidak diatur hukum",
                "C. Candaan wajar anak muda", "D. Hak kebebasan berekspresi"
            ], 0, "UU TPKS melarang keras penyebaran konten intim non-konsensual."),
            _q(3, "Ciri komunikasi asertif dalam menyelesaikan konflik relasi adalah...", [
                "A. Menyampaikan batasan dan perasaan dengan jelas tanpa merendahkan pasangan",
                "B. Berteriak dan mengancam", "C. Memilih diam sambil memendam dendam",
                "D. Menyalahkan pasangan di media sosial"
            ], 0, "Komunikasi asertif menjaga rasa saling menghormati dalam hubungan."),
            _q(4, "Kesiapan sebelum memasuki pernikahan mencakup aspek...", [
                "A. Kesiapan mental, kesehatan reproduksi, komunikasi, dan kemandirian tanggung jawab",
                "B. Hanya pesta pernikahan", "C. Tekanan lingkungan semata", "D. Usia semata tanpa kesiapan mental"
            ], 0, "Pernikahan sehat membutuhkan kematangan psikologis, kesehatan, dan komunikasi."),
            _q(5, "Layanan negara yang menyediakan pendampingan hukum dan psikologis bagi korban kekerasan adalah...", [
                "A. UPTD PPA / SAPA 129", "B. Layanan ekspedisi", "C. Komunitas gim", "D. Forum anonim"
            ], 0, "UPTD PPA dan layanan SAPA 129 KemenPPPA memberi pendampingan resmi bagi penyintas."),
        ],
        "topik_4": [
            _q(1, "Apa kepanjangan dan fungsi layanan VCT di Puskesmas atau rumah sakit?", [
                "A. Voluntary Counseling and Testing untuk konseling dan tes HIV secara sukarela dan rahasia",
                "B. Vaksinasi Campak Terpadu", "C. Verifikasi Catatan Tahunan", "D. Layanan operasi bedah"
            ], 0, "VCT menyediakan konseling dan tes HIV sukarela dengan jaminan kerahasiaan."),
            _q(2, "Mengapa skrining IMS tetap penting meskipun seseorang merasa tidak memiliki keluhan fisik?", [
                "A. Karena banyak IMS bersifat asimtomatik (tanpa gejala) namun tetap menular",
                "B. Karena tes hanya untuk hiburan", "C. Karena gejala selalu muncul dalam 1 jam",
                "D. Karena semua orang pasti sakit"
            ], 0, "Skrining laboratorium mendeteksi infeksi tersembunyi sebelum menimbulkan komplikasi."),
            _q(3, "Salah satu manfaat pemeriksaan kesehatan pranikah bagi pasangan adalah...", [
                "A. Mendeteksi dini penyakit menular atau kelainan darah seperti talasemia",
                "B. Menunda hari pernikahan tanpa alasan", "C. Mengganti pemeriksaan kehamilan",
                "D. Menghapus kebutuhan imunisasi"
            ], 0, "Skrining pranikah membantu pasangan merencanakan keluarga yang sehat."),
            _q(4, "Vaksinasi pencegahan infeksi menular yang dianjurkan sebelum memasuki usia dewasa penuh meliputi...", [
                "A. Hepatitis B dan HPV", "B. Antibiotik harian", "C. Vitamin dosis tinggi saja", "D. Tidak ada vaksin yang relevan"
            ], 0, "Vaksin Hepatitis B dan HPV melindungi dari infeksi serius jangka panjang."),
            _q(5, "Jika muncul luka atau cairan tidak normal pada area genital, tindakan paling tepat adalah...", [
                "A. Segera memeriksakan diri ke dokter di faskes resmi", "B. Membeli antibiotik warung",
                "C. Menunggu hingga berbulan-bulan", "D. Menggunakan obat oles sembarangan"
            ], 0, "Pemeriksaan dokter memastikan diagnosis akurat dan pengobatan tuntas."),
        ],
    },

    # ==========================================================================
    # 4. DEWASA MUDA (21–39 TAHUN)
    # ==========================================================================
    "Dewasa_Muda": {
        "topik_1": [
            _q(1, "Kapan persiapan prakonsepsi idealnya mulai dilakukan sebelum merencanakan kehamilan?", [
                "A. Minimal 3 bulan sebelum kehamilan", "B. Setelah usia kehamilan 7 bulan",
                "C. Hanya saat persalinan", "D. Tidak diperlukan persiapan"
            ], 0, "Persiapan nutrisi dan skrining 3 bulan prakonsepsi mengoptimalkan kondisi sel telur, sperma, dan rahim."),
            _q(2, "Suplemen utama prakonsepsi yang dianjurkan untuk mencegah cacat tabung saraf janin adalah...", [
                "A. Asam folat (400 mcg/hari)", "B. Kafein dosis tinggi", "C. Natrium berlebih", "D. Antibiotik"
            ], 0, "Asam folat sangat penting pada masa sebelum dan awal kehamilan untuk pembentukan tabung saraf janin."),
            _q(3, "Apakah kualitas kesehatan calon ayah memengaruhi keberhasilan kehamilan yang sehat?", [
                "A. Ya, nutrisi, bebas rokok, dan kebugaran pria memengaruhi kualitas sperma",
                "B. Tidak, hanya bergantung pada ibu", "C. Hanya bergantung pada cuaca", "D. Tidak ada hubungannya"
            ], 0, "Kesehatan prakonsepsi merupakan tanggung jawab bersama calon ayah dan calon ibu."),
            _q(4, "Pemeriksaan skrining prakonsepsi di Puskesmas umumnya mencakup...", [
                "A. Hemoglobin (anemia), golongan darah, tekanan darah, dan status imunisasi TT",
                "B. Hanya pengukuran tinggi badan", "C. Tes kebugaran lari", "D. Tidak ada pemeriksaan"
            ], 0, "Skrining prakonsepsi mendeteksi anemia atau penyakit penyerta sebelum kehamilan."),
            _q(5, "Mengapa paparan asap rokok harus dihindari saat merencanakan kehamilan?", [
                "A. Dapat menurunkan kesuburan dan meningkatkan risiko komplikasi janin",
                "B. Membuat rasa makanan berubah saja", "C. Tidak berpengaruh pada janin", "D. Hanya memengaruhi warna gigi"
            ], 0, "Zat beracun pada asap rokok mengganggu kesuburan dan suplai oksigen janin."),
        ],
        "topik_2": [
            _q(1, "Apa yang dimaksud dengan prinsip risiko '4 Terlalu' menurut BKKBN?", [
                "A. Terlalu muda, terlalu tua, terlalu dekat jarak kelahiran, dan terlalu banyak anak",
                "B. Terlalu banyak makan buah", "C. Terlalu sering olahraga ringan", "D. Terlalu rajin kontrol"
            ], 0, "Menghindari 4 Terlalu membantu menekan risiko komplikasi ibu dan bayi."),
            _q(2, "Berapa kali minimal pemeriksaan kehamilan (ANC) terstandar menurut Kemenkes RI?", [
                "A. Minimal 6 kali selama kehamilan", "B. Cukup 1 kali menjelang melahirkan",
                "C. Tidak perlu bila tidak sakit", "D. Hanya 2 kali"
            ], 0, "Kemenkes menganjurkan ANC minimal 6 kali termasuk pemeriksaan oleh dokter."),
            _q(3, "Berapa jarak antar-kehamilan yang ideal untuk pemulihan optimal tubuh ibu?", [
                "A. 2 hingga 5 tahun", "B. Kurang dari 6 bulan", "C. 3 bulan saja", "D. Tidak berpengaruh"
            ], 0, "Jarak minimal 2 tahun memberi waktu pemulihan fisik dan gizi ibu serta pengasuhan bayi."),
            _q(4, "Manakah yang termasuk tanda bahaya kehamilan yang wajib segera dibawa ke faskes?", [
                "A. Perdarahan jalan lahir, sakit kepala hebat dengan pandangan kabur, atau gerak janin berkurang",
                "B. Nafsu makan meningkat wajar", "C. Perut membesar sesuai usia kehamilan", "D. Mengantuk di malam hari"
            ], 0, "Perdarahan dan tanda preeklampsia memerlukan penanganan medis segera."),
            _q(5, "Dokumen resmi Kemenkes yang digunakan ibu hamil untuk memantau kesehatan hingga nifas dan balita adalah...", [
                "A. Buku KIA (Kesehatan Ibu dan Anak)", "B. Buku Tabungan", "C. Kartu Pelajar", "D. Brosur promosi"
            ], 0, "Buku KIA mencatat riwayat ANC, imunisasi, hingga tumbuh kembang anak."),
        ],
        "topik_3": [
            _q(1, "Manakah yang termasuk Metode Kontrasepsi Jangka Panjang (MKJP)?", [
                "A. IUD (AKDR), Implan, dan kontrasepsi mantap (MOW/MOP)", "B. Pil KB harian",
                "C. Kondom sekali pakai", "D. Pantang berkala saja"
            ], 0, "MKJP memberikan perlindungan jangka panjang dengan tingkat efektivitas sangat tinggi."),
            _q(2, "Metode kontrasepsi manakah yang sekaligus memberikan perlindungan ganda terhadap kehamilan dan IMS?", [
                "A. Kondom (metode barier)", "B. Pil KB", "C. Suntik KB", "D. Implan"
            ], 0, "Hanya metode barier seperti kondom yang membantu mencegah penularan IMS."),
            _q(3, "Mengapa konseling tenaga kesehatan penting sebelum memilih metode KB?", [
                "A. Untuk menyesuaikan metode dengan kondisi medis (misal tekanan darah, menyusui) dan tujuan keluarga",
                "B. Agar wajib memakai metode yang paling mahal", "C. Karena semua orang cocok dengan metode yang sama",
                "D. Tidak diperlukan konseling"
            ], 0, "Setiap metode kontrasepsi memiliki indikasi medis dan kecocokan masing-masing."),
            _q(4, "Kontrasepsi jangka panjang non-hormonal yang aman bagi ibu menyusui adalah...", [
                "A. AKDR / IUD tembaga", "B. Obat tanpa resep", "C. Tidak ada pilihan", "D. Jamu sembarangan"
            ], 0, "IUD non-hormonal tidak memengaruhi produksi ASI."),
            _q(5, "Bagaimana seharusnya pengambilan keputusan ber-KB dalam rumah tangga?", [
                "A. Diskusi setara antara suami dan istri bersama tenaga kesehatan",
                "B. Diputuskan sepihak tanpa komunikasi", "C. Mengikuti rumor tetangga", "D. Tanpa rencana"
            ], 0, "Komunikasi pasangan yang setara meningkatkan kenyamanan dan keberlanjutan ber-KB."),
        ],
        "topik_4": [
            _q(1, "Mengapa pengobatan IMS pada pasangan harus dilakukan terhadap kedua belah pihak?", [
                "A. Mencegah infeksi bolak-balik (ping-pong phenomenon)", "B. Agar biaya berlipat",
                "C. Hanya untuk formalitas", "D. Tidak perlu mengobati pasangan"
            ], 0, "Mengobati kedua pasangan memutus rantai penularan ulang."),
            _q(2, "Deteksi dini kanker leher rahim yang tersedia di Puskesmas bagi perempuan usia produktif adalah...", [
                "A. Tes IVA atau Pap Smear", "B. Rontgen kaki", "C. Tes golongan darah", "D. Cek penglihatan"
            ], 0, "Tes IVA/Pap Smear mendeteksi perubahan sel serviks sejak tahap prakanker."),
            _q(3, "Mengapa mengonsumsi antibiotik tanpa resep dokter untuk keluhan area intim berbahaya?", [
                "A. Memicu resistansi bakteri dan pengobatan tidak tepat sasaran", "B. Menyembuhkan semua virus",
                "C. Lebih aman daripada resep dokter", "D. Tidak ada efek samping"
            ], 0, "Pengobatan harus sesuai penyebab (bakteri, jamur, atau virus) berdasarkan pemeriksaan dokter."),
            _q(4, "Gejala yang menandakan perlunya segera memeriksakan diri ke Puskesmas atau dokter adalah...", [
                "A. Nyeri panggul menetap, perdarahan di luar siklus, atau cairan berbau abnormal",
                "B. Haid teratur 28 hari", "C. Tidak ada keluhan", "D. Berat badan stabil"
            ], 0, "Gejala tersebut memerlukan evaluasi medis untuk mencegah radang panggul atau komplikasi lain."),
            _q(5, "Layanan skrining dasar dan IVA Test bagi peserta JKN/BPJS dapat diakses pertama kali di...", [
                "A. Faskes Tingkat Pertama (Puskesmas / Klinik terdaftar)", "B. Toko obat biasa",
                "C. Media sosial", "D. Apotek tanpa pemeriksaan"
            ], 0, "Puskesmas melayani pemeriksaan KIA, KB, IMS, dan IVA secara terstandar."),
        ],
    },

    # ==========================================================================
    # 5. DEWASA MADYA / PARUH BAYA (40–59 TAHUN)
    # ==========================================================================
    "Dewasa_Madya": {
        "topik_1": [
            _q(1, "Secara klinis, kapan seorang perempuan dinyatakan memasuki masa menopause?", [
                "A. Setelah 12 bulan berturut-turut tidak mengalami menstruasi tanpa penyebab medis lain",
                "B. Setelah 1 bulan terlambat haid", "C. Saat berusia tepat 30 tahun", "D. Ketika rambut mulai beruban"
            ], 0, "Menopause ditegakkan setelah 12 bulan penuh tanpa menstruasi."),
            _q(2, "Apa yang terjadi pada fase perimenopause?", [
                "A. Masa transisi ketika kadar estrogen berfluktuasi dan siklus haid menjadi tidak teratur",
                "B. Fase setelah 10 tahun menopause", "C. Masa pertumbuhan anak-anak", "D. Infeksi hormon akut"
            ], 0, "Perimenopause adalah fase transisi beberapa tahun menjelang menopause."),
            _q(3, "Selama berada di fase perimenopause (belum genap 12 bulan bebas haid), apakah kehamilan masih mungkin terjadi?", [
                "A. Ya, ovulasi masih dapat terjadi sesekali sehingga kontrasepsi tetap perlu diperhatikan bila menunda hamil",
                "B. Tidak mungkin sama sekali", "C. Hanya terjadi pada usia 20 tahun", "D. Tidak berhubungan dengan ovulasi"
            ], 0, "Selama belum 12 bulan bebas haid, fungsi ovulasi masih bisa terjadi secara tidak terduga."),
            _q(4, "Perubahan hormonal alami yang juga dapat dialami pria pada usia 40–59 tahun adalah...", [
                "A. Penurunan bertahap kadar testosteron seiring bertambahnya usia",
                "B. Menstruasi bulanan", "C. Lonjakan hormon pubertas", "D. Tidak ada perubahan metabolik"
            ], 0, "Penurunan testosteron perlahan dapat memengaruhi energi dan metabolisme pria paruh baya."),
            _q(5, "Mengapa edukasi terstruktur tentang menopause penting bagi perempuan usia 40–59 tahun?", [
                "A. Meningkatkan kesiapan psikologis, literasi kesehatan, dan kualitas hidup",
                "B. Menyebabkan kecemasan", "C. Menghentikan proses penuaan", "D. Tidak bermanfaat"
            ], 0, "Literasi menopause terbukti meningkatkan adaptasi dan self-efficacy perempuan paruh baya."),
        ],
        "topik_2": [
            _q(1, "Manakah gejala vasomotor yang paling umum dirasakan saat perimenopause?", [
                "A. Hot flashes (sensasi panas mendadak) dan keringat malam",
                "B. Nyeri gigi", "C. Demam berdarah", "D. Penglihatan kabur mendadak"
            ], 0, "Fluktuasi estrogen memengaruhi pusat pengatur suhu tubuh sehingga memicu hot flashes."),
            _q(2, "Kondisi apa yang merupakan TANDA BAHAYA (red flag) dan wajib segera diperiksa dokter?", [
                "A. Perdarahan vagina setelah melewati menopause (setelah ≥12 bulan tidak haid)",
                "B. Sesekali merasa hangat di malam hari", "C. Siklus mulai memanjang saat perimenopause",
                "D. Sulit tidur ringan"
            ], 0, "Perdarahan pascamenopause harus dievaluasi dokter untuk menyingkirkan kelainan endometrium."),
            _q(3, "Penurunan hormon estrogen jangka panjang pada perempuan meningkatkan risiko...", [
                "A. Pengeroposan tulang (osteoporosis) dan perubahan risiko kardiovaskular",
                "B. Pertumbuhan tinggi badan", "C. Alergi dingin", "D. Anemia pubertas"
            ], 0, "Estrogen berperan menjaga kepadatan tulang dan elastisitas pembuluh darah."),
            _q(4, "Gejala urogenital yang wajar muncul akibat penurunan estrogen adalah...", [
                "A. Penipisan dan kekeringan jaringan intim", "B. Luka bernanah hebat",
                "C. Demam tinggi menggigil", "D. Pembengkakan kaki mendadak"
            ], 0, "Berkurangnya estrogen mengurangi kelembapan alami jaringan mukosa urogenital."),
            _q(5, "Manfaat mencatat frekuensi gejala transisi menopause setiap minggu adalah...", [
                "A. Membantu dokter menilai pola gejala dan menentukan saran penanganan yang tepat",
                "B. Tidak ada gunanya", "C. Menggantikan pemeriksaan laboratorium", "D. Memperburuk gejala"
            ], 0, "Catatan gejala memudahkan pemantauan mandiri dan konsultasi medis."),
        ],
        "topik_3": [
            _q(1, "Strategi perawatan diri (self-management) non-farmakologis untuk meredakan hot flashes adalah...", [
                "A. Mengenakan pakaian katun berlapis yang sejuk dan membatasi kafein berlebih",
                "B. Mengenakan jaket tebal di ruangan panas", "C. Minum kopi sebelum tidur", "D. Mengonsumsi hormon tanpa resep"
            ], 0, "Pakaian sejuk dan menghindari pemicu panas membantu mengendalikan hot flashes."),
            _q(2, "Latihan fisik yang membantu memperkuat otot dasar panggul dan mencegah inkontinensia urin adalah...", [
                "A. Senam Kegel", "B. Angkat beban ekstrem tanpa pengawasan",
                "C. Duduk diam sepanjang hari", "D. Menahan buang air kecil"
            ], 0, "Senam Kegel melatih otot dasar panggul pada perempuan maupun pria paruh baya."),
            _q(3, "Nutrisi penting untuk menjaga kepadatan tulang di usia 40–59 tahun adalah...", [
                "A. Kalsium dan Vitamin D", "B. Gula pasir berlebih", "C. Minuman bersoda", "D. Garam tinggi"
            ], 0, "Kalsium dan Vitamin D mendukung mineralisasi tulang untuk mencegah osteoporosis."),
            _q(4, "Apa yang dimaksud dengan self-efficacy dalam pengelolaan masa menopause?", [
                "A. Keyakinan diri dan kemampuan mengambil langkah aktif merawat kesehatan tubuh",
                "B. Ketakutan berkonsultasi ke dokter", "C. Mengonsumsi obat tanpa label", "D. Menyerah pada keluhan"
            ], 0, "Self-efficacy terbukti secara ilmiah memperbaiki kualitas hidup perempuan menopause."),
            _q(5, "Untuk membantu mengatasi kekeringan intim secara aman dan non-hormonal, dapat digunakan...", [
                "A. Pelembap atau pelumas berbahan dasar air yang aman",
                "B. Sabun antiseptik keras", "C. Alkohol gosok", "D. Minyak goreng"
            ], 0, "Pelumas berbahan dasar air aman bagi mukosa dan tidak menimbulkan iritasi."),
        ],
        "topik_4": [
            _q(1, "Pemeriksaan skrining berkala yang dianjurkan bagi usia 40–59 tahun meliputi...", [
                "A. Skrining serviks/payudara, tekanan darah, gula darah, dan profil kolesterol",
                "B. Hanya pengukuran lingkar kepala", "C. Tidak perlu cek kesehatan bila tidak pingsan",
                "D. Hanya tes mata"
            ], 0, "Skrining metabolik dan reproduksi mendeteksi penyakit kronis dan keganasan sejak dini."),
            _q(2, "Pemeriksaan kesehatan pria yang mulai perlu didiskusikan dengan dokter pada usia ≥45–50 tahun bila ada keluhan berkemih adalah...", [
                "A. Evaluasi kesehatan prostat", "B. Imunisasi bayi", "C. Tes tinggi badan", "D. Cek gigi saja"
            ], 0, "Deteksi dini gangguan prostat menjaga kesehatan saluran kemih pria dewasa madya."),
            _q(3, "Bagaimana peran komunikasi pasangan pada masa transisi usia 40–59 tahun?", [
                "A. Berdiskusi dengan jujur dan empatik mengenai perubahan fisik serta kelelahan agar saling memahami",
                "B. Saling diam dan menyalahkan", "C. Menghindari pembicaraan kesehatan", "D. Menganggap keluhan dibuat-buat"
            ], 0, "Dukungan pasangan mengurangi beban psikologis dan menjaga keharmonisan."),
            _q(4, "Jika gejala menopause terasa sangat berat dan mengganggu kualitas hidup, langkah tepat adalah...", [
                "A. Berkonsultasi dengan dokter untuk menilai perlu tidaknya terapi medis yang aman",
                "B. Membeli pil hormon ilegal", "C. Menahan sakit bertahun-tahun", "D. Mengikuti resep orang lain"
            ], 0, "Dokter menilai riwayat kesehatan sebelum merekomendasikan terapi apa pun."),
            _q(5, "Program Puskesmas untuk pemantauan rutin faktor risiko penyakit tidak menular usia dewasa adalah...", [
                "A. Posbindu PTM", "B. UKS SD", "C. Posyandu Balita", "D. Pramuka"
            ], 0, "Posbindu PTM memantau tekanan darah, gula darah, dan edukasi kesehatan usia dewasa."),
        ],
    },

    # ==========================================================================
    # 6. DEWASA AKHIR / LANJUT USIA (≥60 TAHUN)
    # ==========================================================================
    "Dewasa_Akhir": {
        "topik_1": [
            _q(1, "Apakah perubahan kecepatan respons fisik dan penurunan kelenturan jaringan di usia ≥60 tahun merupakan hal normal?", [
                "A. Ya, itu perubahan fisiologis alami akibat proses penuaan",
                "B. Tidak, itu tanda penyakit menular berbahaya", "C. Hanya terjadi pada orang yang kurang makan",
                "D. Berarti lansia tidak boleh merawat kesehatan"
            ], 0, "Penuaan membawa perubahan alami pada elastisitas jaringan dan respons fisik."),
            _q(2, "Keluhan pada pria lanjut usia yang sering berkaitan dengan pembesaran kelenjar prostat adalah...", [
                "A. Aliran urine melemah, terputus-putus, atau sering terbangun malam untuk berkemih",
                "B. Tumbuhnya jakun baru", "C. Sakit telinga", "D. Rambut cepat panjang"
            ], 0, "Pembesaran prostat jinak (BPH) umum terjadi pada lansia dan perlu dievaluasi dokter."),
            _q(3, "Manfaat latihan otot dasar panggul (senam Kegel) bagi kelompok lanjut usia adalah...", [
                "A. Membantu menguatkan otot panggul dan mengontrol buang air kecil",
                "B. Hanya untuk atlet muda", "C. Menyebabkan nyeri lutut", "D. Tidak ada manfaatnya"
            ], 0, "Senam Kegel aman dan efektif membantu kontrol kandung kemih pada lansia."),
            _q(4, "Mengapa lansia perlu memperhatikan daftar obat rutin (hipertensi/diabetes) saat berkonsultasi kesehatan seksual?", [
                "A. Karena kondisi kronis dan obat tertentu dapat memengaruhi energi dan fungsi vaskular",
                "B. Tidak ada hubungannya", "C. Agar obat langsung dihentikan sendiri", "D. Hanya untuk catatan apotek"
            ], 0, "Dokter dapat mengevaluasi interaksi obat dan menyesuaikan penanganan secara aman."),
            _q(5, "Kapan keluhan urogenital pada lansia harus diperiksakan ke dokter?", [
                "A. Bila disertai nyeri, keluar darah, atau kesulitan buang air kecil",
                "B. Tidak perlu diperiksa selamanya", "C. Tunggu hingga tidak bisa bangun", "D. Cukup minum air dingin"
            ], 0, "Pemeriksaan dini memastikan penanganan aman di Poli Santun Lansia."),
        ],
        "topik_2": [
            _q(1, "Apakah kelompok lanjut usia masih memiliki potensi risiko tertular Infeksi Menular Seksual (IMS)?", [
                "A. Ya, edukasi dan pencegahan tetap relevan di usia lanjut jika terdapat faktor risiko",
                "B. Tidak, lansia kebal sepenuhnya terhadap semua infeksi", "C. Hanya menular pada usia 20 tahun",
                "D. Tidak mungkin terjadi"
            ], 0, "Risiko infeksi tetap ada pada semua kelompok usia sehingga edukasi preventif penting."),
            _q(2, "Mengapa mukosa area intim pada perempuan lanjut usia lebih rentan mengalami iritasi?", [
                "A. Karena jaringan mukosa menipis akibat rendahnya hormon estrogen",
                "B. Karena terlalu sering berjalan", "C. Karena minum air putih", "D. Karena udara pagi"
            ], 0, "Jaringan yang tipis dan kering lebih mudah mengalami luka mikro atau iritasi."),
            _q(3, "Langkah pencegahan non-farmakologis yang aman untuk menjaga kesehatan urogenital lansia adalah...", [
                "A. Menjaga kebersihan dengan air bersih lembut, pakaian katun, dan pelindung bila berisiko",
                "B. Menggunakan sabun antiseptik keras setiap jam", "C. Membeli antibiotik tanpa resep",
                "D. Mengabaikan keluhan gatal"
            ], 0, "Perawatan lembut dan kebersihan harian mencegah iritasi dan infeksi sekunder."),
            _q(4, "Mengapa gejala infeksi saluran reproduksi pada lansia terkadang terlambat dikenali?", [
                "A. Karena kerap dianggap keluhan penuaan biasa atau infeksi saluran kemih ringan",
                "B. Karena lansia selalu memeriksakan diri tiap minggu", "C. Karena tidak ada dokter lansia",
                "D. Karena gejalanya langsung hilang dalam 5 menit"
            ], 0, "Pemeriksaan dokter membantu membedakan keluhan penuaan normal dan infeksi."),
            _q(5, "Bila muncul keluhan perih atau cairan tidak normal pada usia lanjut, langkah terbaik adalah...", [
                "A. Memeriksakan diri ke Poli Lansia Puskesmas atau dokter",
                "B. Menyembunyikannya karena merasa malu", "C. Mengoleskan bahan kimia bebas",
                "D. Minum obat sisa keluarga"
            ], 0, "Layanan medis resmi memberikan diagnosis tepat dan menjaga kenyamanan lansia."),
        ],
        "topik_3": [
            _q(1, "Berdasarkan penelitian uji klinis terbaru, manfaat edukasi kesehatan seksual bagi lansia adalah...", [
                "A. Meningkatkan kesehatan psikologis, kesejahteraan sosial, dan kepercayaan diri (sexual self-efficacy)",
                "B. Menurunkan kualitas tidur", "C. Menyebabkan stres", "D. Tidak memberikan dampak"
            ], 0, "Edukasi yang tepat terbukti secara ilmiah meningkatkan kesejahteraan psikososial lansia."),
            _q(2, "Keintiman sehat pada usia lanjut tidak hanya bersifat fisik, melainkan juga mencakup...", [
                "A. Kasih sayang, rasa aman, sentuhan hangat, dan komunikasi emosional",
                "B. Persaingan antar-pasangan", "C. Mengisolasi diri dari keluarga", "D. Memendam perasaan"
            ], 0, "Kedekatan emosional dan saling merawat merupakan inti kesejahteraan relasi usia senja."),
            _q(3, "Aktivitas sosial seperti Posyandu Lansia bermanfaat bagi kesehatan mental karena...", [
                "A. Mengurangi rasa kesepian dan memperkuat dukungan sebaya",
                "B. Membuat lelah tanpa manfaat", "C. Menggantikan pemeriksaan dokter", "D. Hanya untuk anak muda"
            ], 0, "Keterlibatan sosial menjaga kebugaran kognitif dan kebahagiaan lansia."),
            _q(4, "Apa arti 'sexual self-efficacy' pada kelompok dewasa akhir?", [
                "A. Rasa percaya diri dan kemampuan mengelola kesehatan serta komunikasi relasi secara bermartabat",
                "B. Kewajiban membeli suplemen mahal", "C. Menolak perubahan penuaan", "D. Takut berbicara dengan pasangan"
            ], 0, "Self-efficacy menumbuhkan ketenangan dan kemandirian menjaga kesehatan diri."),
            _q(5, "Sikap positif dalam menerima perubahan tubuh pada usia ≥60 tahun ditunjukkan dengan...", [
                "A. Merawat diri dengan sabar, bersyukur, dan tetap aktif bergerak sesuai kemampuan",
                "B. Merasa tidak berharga lagi", "C. Mengabaikan kebersihan diri", "D. Mengurung diri"
            ], 0, "Penerimaan diri dan aktivitas sehat mendukung kualitas hidup usia lanjut."),
        ],
        "topik_4": [
            _q(1, "Apa yang dimaksud dengan 'ageism' dalam konteks kesehatan usia lanjut?", [
                "A. Prasangka atau stereotip berdasarkan usia yang menganggap lansia tidak berhak mendapat edukasi/layanan",
                "B. Program olahraga lansia", "C. Pemeriksaan tekanan darah rutin", "D. Pola makan sehat lansia"
            ], 0, "Ageism menghambat lansia berkonsultasi secara nyaman mengenai kesehatannya."),
            _q(2, "Apakah lansia berhak menanyakan keluhan kesehatan seksual dan reproduksi kepada dokter?", [
                "A. Ya, setiap warga di segala usia berhak mendapat pelayanan kesehatan yang santun dan setara",
                "B. Tidak, hanya untuk usia di bawah 40 tahun", "C. Hanya jika ditemani 5 orang", "D. Dilarang oleh aturan medis"
            ], 0, "Tenaga medis profesional siap membantu keluhan kesehatan pasien pada seluruh rentang usia."),
            _q(3, "Persiapan praktis sebelum berkonsultasi ke Poli Santun Lansia Puskesmas adalah...", [
                "A. Mencatat 2–3 pertanyaan utama dan membawa daftar obat yang sedang dikonsumsi",
                "B. Tidak perlu memberi tahu obat rutin", "C. Menghafal semua istilah medis", "D. Datang tanpa menjelaskan keluhan"
            ], 0, "Catatan pertanyaan dan daftar obat membantu dokter memberi saran yang aman dan akurat."),
            _q(4, "Fasilitas kesehatan tingkat pertama di Indonesia yang memiliki program ramah usia lanjut adalah...", [
                "A. Puskesmas dengan layanan Santun Lansia dan Posyandu Lansia",
                "B. Bengkel kendaraan", "C. Pusat perbelanjaan", "D. Tidak ada layanan"
            ], 0, "Kemenkes menyediakan layanan Santun Lansia di Puskesmas untuk memudahkan akses lansia."),
            _q(5, "Peran keluarga atau pendamping dalam komunikasi kesehatan lansia adalah...", [
                "A. Mendengarkan dengan sabar, menjaga privasi, dan membantu akses ke fasilitas medis bila dibutuhkan",
                "B. Menertawakan pertanyaan lansia", "C. Mengabaikan keluhan kesehatan orang tua", "D. Memutus komunikasi"
            ], 0, "Dukungan keluarga yang penuh hormat menjaga martabat dan kesehatan lansia."),
        ],
    },
}


def get_quiz_by_topic(topic_id, age_range_key="Remaja_Awal"):
    """Mengembalikan daftar 5 pertanyaan kuis untuk topik & rentang usia tertentu."""
    if age_range_key not in BANK_SOAL_BY_AGE_RANGE:
        age_range_key = "Remaja_Awal"
    return BANK_SOAL_BY_AGE_RANGE[age_range_key].get(topic_id, [])


def get_quiz_length(topic_id, age_range_key="Remaja_Awal"):
    """Mengembalikan jumlah soal untuk topik & rentang usia tertentu."""
    return len(get_quiz_by_topic(topic_id, age_range_key))


def calculate_topic_score(topic_id, user_answers, age_range_key="Remaja_Awal"):
    """
    Menghitung skor kuis berdasarkan jawaban pengguna (5 soal x 20 poin = 100 poin).
    """
    soal_list = get_quiz_by_topic(topic_id, age_range_key)
    if not soal_list:
        return {
            "skor": 0,
            "benar": 0,
            "salah": 0,
            "total": 0,
            "persentase": 0.0,
            "kategori": "Perlu Belajar Lagi",
            "detail": [],
        }

    benar_count = 0
    detail = []

    for idx, soal in enumerate(soal_list):
        ans = user_answers.get(idx)
        jawaban_benar_idx = soal["jawaban_benar"]
        is_correct = ans == jawaban_benar_idx
        if is_correct:
            benar_count += 1

        detail.append({
            "soal_id": soal["id"],
            "pertanyaan": soal["pertanyaan"],
            "pilihan": soal["pilihan"],
            "jawaban_pengguna": ans,
            "jawaban_benar": jawaban_benar_idx,
            "is_correct": is_correct,
            "penjelasan": soal["penjelasan"],
        })

    total_soal = len(soal_list)
    salah_count = total_soal - benar_count
    poin_per_soal = 100 // total_soal
    skor = int(round((benar_count / total_soal) * 100)) if total_soal > 0 else 0
    if total_soal == 5:
        skor = benar_count * poin_per_soal
    persentase = (benar_count / total_soal) * 100.0

    if skor <= 50:
        kategori = "Perlu Belajar Lagi"
    elif skor <= 75:
        kategori = "Cukup Memahami"
    else:
        kategori = "Sudah Memahami"

    return {
        "skor": skor,
        "benar": benar_count,
        "salah": salah_count,
        "total": total_soal,
        "persentase": persentase,
        "kategori": kategori,
        "detail": detail,
    }
