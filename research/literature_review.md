# Tinjauan Literatur — Proyek B: Kompleksitas Rademacher dan Batas Generalisasi

Status: **Fase 1, draf terverifikasi**. Tinjauan ini bersifat pemetaan literatur, bukan audit kebaruan lengkap. Belum ada klaim kebaruan.

Metode pencarian: Crossref (verifikasi DOI), arXiv API (verifikasi ID), dan halaman JMLR. Kandidat yang gagal verifikasi dibuang. Saya belum membaca isi lengkap setiap makalah; klaim "hasil utama" berasal dari judul dan abstrak yang terverifikasi.

Catatan kejujuran tentang sumber yang dibuang: DOI untuk Bartlett & Mendelson (JMLR 2002) di Crossref adalah entri "deleted DOI" dan tidak dipakai. DOI Wainwright (2019) di Crossref rusak (memuat teks placeholder), sehingga entri itu dicantumkan tanpa DOI dan ditandai untuk verifikasi.

## A. Fondasi klasik (sebelum 2021)

| Sumber | Fondasi matematika | Hasil yang relevan | Hubungan |
|---|---|---|---|
| [1] Bartlett & Mendelson, COLT 2001 (LNCS) | Kompleksitas Rademacher dan Gaussian | Batas risiko dan hasil struktural | **Inti** untuk Hasil B1–B3 |
| [2] Bartlett & Mendelson, JMLR 3 (2002) | Sama dengan [1], versi jurnal | Dicantumkan melalui URL jmlr.org/papers/v3/bartlett02a.html; halaman terverifikasi, DOI tidak tersedia | Versi jurnal |
| [3] Koltchinskii, IEEE TIT 2001 | Penalti Rademacher | Structural risk minimization dengan penalti Rademacher | Hasil B3 |
| [4] Bartlett, Bousquet & Mendelson, Ann. Stat. 2005 | Kompleksitas Rademacher lokal | Batas lokal dan ketaksamaan orakel | Perluasan opsional |
| [5] Ledoux & Talagrand, 1991 (buku) | Ruang Banach dan proses empiris | Ketaksamaan kontraksi (contraction principle) | Hasil B4 |
| [6] Boucheron, Lugosi & Massart, 2013 (buku) | Ketaksamaan konsentrasi | Hoeffding, McDiarmid | Hasil B3 |
| [7] Tikhomirov, 1993 | Entropi-ε | Definisi entropi metrik | Hasil B5 |
| [8] Edmunds & Triebel, 1996 (buku) | Ruang fungsi dan entropi | Angka entropi operator | Hasil B5 |
| [9] Mohri, Rostamizadeh & Talwalkar, 2018 (buku) | Teori pembelajaran | Teks standar batas Rademacher | Referensi pengajaran |
| [10] Wainwright, 2019 (buku) | Statistik berdimensi tinggi | Ketaksamaan non-asimtotik | DOI rusak; verifikasi ulang |

## B. Literatur 2017–2026 (lima tahun terakhir: batas norma untuk jaringan)

| Sumber | Fondasi | Hasil utama (dari judul) | Hubungan |
|---|---|---|---|
| [11] Bartlett, Foster & Telgarsky, arXiv:1706.08498 (2017) | Batas margin | Batas margin ternormalisasi spektral untuk jaringan saraf | **Sangat dekat** dengan kendala norma; harus dibaca penuh |
| [12] Golowich, Rakhlin & Shamir, arXiv:1712.06541 (2017) | Kompleksitas sampel | Kompleksitas sampel jaringan saraf yang tidak bergantung ukuran | Dekat dengan Hasil B2–B3 |
| [13] Neyshabur, Tomioka & Srebro, arXiv:1503.00036 (2015) | Kontrol kapasitas berbasis norma | Kapasitas berbasis norma | Kendala norma, Hasil B2 |

## Ringkasan celah (jujur)

1. Hasil dasar (kelas linear dengan norma ℓ2 dan kontraksi Lipschitz) **sudah mapan**; proyek ini hanya dapat mereplikasi dan memverifikasinya.
2. Untuk ruang Sobolev, pendekatan covering number dan entropi metrik sudah banyak dikaji (lihat [7], [8]). Hasil B5 harus dibatasi pada kasus 1D dengan penurunan eksplisit.
3. Belum ada audit yang sistematis untuk perbandingan "batas teoretis vs galat generalisasi empiris" pada sintetis terkontrol dengan CPU. Ini kandidat untuk kontribusi kecil yang jujur, tetapi belum diverifikasi kebaruannya.
4. Pencarian pada Semantic Scholar terbatas oleh pembatasan laju; audit literatur lanjutan diperlukan.

## Daftar pustaka (IEEE)

[1] P. L. Bartlett and S. Mendelson, "Rademacher and Gaussian complexities: Risk bounds and structural results," dalam *Proc. COLT 2001*, LNCS, 2001, doi: 10.1007/3-540-44581-1_15. (Volume dan halaman belum diverifikasi.)
[2] P. L. Bartlett and S. Mendelson, "Rademacher and Gaussian complexities: Risk bounds and structural results," *J. Mach. Learn. Res.*, vol. 3, 2002. [Daring]. Tersedia: https://www.jmlr.org/papers/v3/bartlett02a.html (halaman dan DOI belum diverifikasi)
[3] V. Koltchinskii, "Rademacher penalties and structural risk minimization," *IEEE Trans. Inf. Theory*, 2001, doi: 10.1109/18.930926. (Volume dan halaman belum diverifikasi.)
[4] P. L. Bartlett, O. Bousquet, and S. Mendelson, "Local Rademacher complexities," *Ann. Statist.*, 2005, doi: 10.1214/009053605000000282. (Volume dan halaman belum diverifikasi.)
[5] M. Ledoux and M. Talagrand, *Probability in Banach Spaces*. Berlin, Germany: Springer, 1991, doi: 10.1007/978-3-642-20212-4.
[6] S. Boucheron, G. Lugosi, and P. Massart, *Concentration Inequalities*. Oxford, U.K.: Oxford Univ. Press, 2013, doi: 10.1093/acprof:oso/9780199535255.001.0001.
[7] V. M. Tikhomirov, "ε-Entropy and ε-capacity," dalam *Mathematics and Its Applications*, Springer, 1993, doi: 10.1007/978-94-017-2973-4_17. (Judul buku induk belum diverifikasi.)
[8] D. E. Edmunds and H. Triebel, *Function Spaces, Entropy Numbers, Differential Operators*. Cambridge, U.K.: Cambridge Univ. Press, 1996, doi: 10.1017/CBO9780511662201.
[9] M. Mohri, A. Rostamizadeh, and A. Talwalkar, *Foundations of Machine Learning*. Cambridge, MA, USA: MIT Press, 2018, doi: 10.7551/mitpress/10290.001.0001.
[10] M. J. Wainwright, *High-Dimensional Statistics: A Non-Asymptotic Viewpoint*. Cambridge, U.K.: Cambridge Univ. Press, 2019. [DOI belum terverifikasi.]
[11] P. Bartlett, D. J. Foster, and M. Telgarsky, "Spectrally-normalized margin bounds for neural networks," arXiv:1706.08498, 2017.
[12] N. Golowich, A. Rakhlin, and O. Shamir, "Size-independent sample complexity of neural networks," arXiv:1712.06541, 2017.
[13] B. Neyshabur, R. Tomioka, and N. Srebro, "Norm-based capacity control in neural networks," arXiv:1503.00036, 2015.

Catatan: referensi [5] dan [6] diverifikasi lewat DOI buku; nomor halaman dan edisi belum dicocokkan dengan halaman penerbit.


## Catatan verifikasi yang belum selesai
- Volume, nomor, dan halaman untuk entri jurnal dan prosiding belum diverifikasi dari sumber penerbit. Entri yang bertanda "belum diverifikasi" tidak boleh dikutip dengan rincian itu di laporan final.
- Entri buku dengan tahun terbit yang berbeda di Crossref harus diperiksa di halaman penerbit.
- Koreksi dari audit ini: Tikhomirov dan Kolmogorov tidak berada dalam *Selected Works of A. N. Kolmogorov* seperti versi awal draf; judul buku induk diganti dengan entri Crossref.
