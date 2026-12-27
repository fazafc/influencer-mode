# Evaluasi traction dan pertumbuhan akun

## Ambil data sebelum mendiagnosis
- Pastikan akun dan rentang tanggal. Gunakan Insights/analitik dari konektor yang berwenang; catat sumber, waktu pengambilan, umur unggahan, format, topik, hook, tujuan, durasi, reach unik, reach non-pengikut, views, likes, komentar, shares, saves, follows, retensi/average watch time, paid/pinned/collab. Gunakan hanya data akun yang diminta. Story, Reel dan carousel dibandingkan terpisah. Bedakan angka aktual dan data yang belum tersedia; kosongkan metrik yang tidak disediakan atau nol placeholder (misalnya reach 0 dengan komentar/likes >0). Jangan menganggap tidak tersedia berarti nol. Jangan simpan cuplikan privat atau metrik akun di repo skill publik.
- Bandingkan median akun sendiri pada format, sumber, distribusi, dan umur observasi yang sepadan (24–48 jam sinyal awal; hari ke-7 evaluasi). Data historis dengan umur campur hanya untuk indikasi dan mencari contoh, bukan bukti kausal. Tandai jumlah sampel dan metrik yang hilang. Jangan jumlahkan reach per post sebagai jumlah orang unik akun.
- Hitung shares, saves, follows per 1.000 reach positif, median per post, dan proporsi reach non-pengikut jika tersedia. Likes/comments bukan pengganti share/follow. Metrik yang tidak tersedia tidak masuk median. Jika reach tidak valid, jangan hitung rate itu. Jangan gabungkan followers vs nonfollowers dari metrik/sumber yang definisinya berbeda.
- Opsional: `python3 scripts/traction.py <snapshot.csv>` memberi ringkasan kohort tanpa mengakses internet. Format CSV (UTF-8; satu snapshot per post dalam jendela; `published_at` dan `observed_at` ISO dengan offset; kolom kosong = tidak diketahui): 
  `account,post_id,format,distribution,cohort,published_at,observed_at,reach,non_follower_reach,likes,comments,shares,saves,follows,views,avg_watch_seconds,duration_seconds`.
  Gunakan format story/reel/carousel/photo; distribusi organic/collab/paid/pinned/mixed/unknown; cohort baseline/test atau label periode yang jelas. Ringkasan `other` dan distribusi unknown/mixed deskriptif; tidak sebanding. Simpan CSV di folder brand privat.

## Bedakan hambatan di funnel
| Observasi (bukan diagnosis mutlak) | Hipotesis | Uji kecil |
|---|---|---|
| Reach/non-follower reach rendah, likes per reach tetap baik | Distribusi kepada orang baru terbatas, bukan berarti konten buruk | Coba bentuk discovery dengan hook jelas, footage asli, atau Trial Reels jika tersedia |
| Reach memadai, retensi jatuh pada awal (jika data ada) | Pembuka tidak menjawab masalah penonton baru | Uji first frame/hook; hilangkan salam dan pengantar panjang |
| Reach/likes tinggi, shares atau saves rendah | Tidak cukup relevan untuk teman atau belum bisa diterapkan | Cerita nyata yang relatable untuk share; satu checklist konkret untuk save |
| Banyak share/reach, sedikit follows | Profil/janji seri kurang jelas; bisa juga audiens baru hanya tertarik sekali | Satu kalimat posisi di bio/penutup dan seri yang punya alasan diikuti |
| Data tidak tersedia, sampel kecil, akun baru | Bukti belum cukup | Ambil snapshot yang sebanding; jangan klaim shadowban, penalti AI, waktu terbaik, atau sebab algoritma |
| Komentar negatif/retensi tinggi karena kontroversi | Perhatian belum tentu membangun kepercayaan | Periksa isi, tone, dan ketepatan; jangan ulang otomatis |

Jika menduga pembatasan rekomendasi, lihat Account Status yang dapat diakses pemilik; jangan menyimpulkan dari reach semata. Gunakan penjelasan resmi Meta untuk fitur yang benar-benar tersedia, bukan trik algoritma: https://about.fb.com/news/2024/10/best-practices-education-hub-creators-instagram/ dan https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfoms-best/. Jangan menjanjikan jangkauan.

## Eksperimen 14 hari
1. Tentukan satu tujuan utama per jenis konten: discovery (reach non-pengikut), utility (saves per 1.000 reach), atau konversi (follows per 1.000 reach). Tulis hipotesis dan metrik sebelum tayang; periksa kualitas data.
2. Uji satu variabel di satu seri, misalnya hook berupa cerita pribadi vs tips umum (format, rentang panjang, jam, distribusi, topik setara). Jangan gabungkan hasil Reel vs carousel sebagai bukti kausal. Jika akun pribadi berisi pengalaman nyata dan akun brand berisi edukasi, pertahankan peran masing-masing. Kolaborasi hanya bila cerita dan manfaatnya sama; evaluasi collab terpisah.
3. Draft lebih banyak boleh, tayang hanya sesuai ritme yang disetujui. Jika volume mengurangi kualitas atau tidak memberi data berguna, usulkan ritme yang lebih ringan; jangan ubah jadwal, tayang, atau auto-share Trial Reel tanpa persetujuan. Tidak perlu menambah unggahan untuk mengejar target kosong.
4. Catat 48 jam, lalu 7 hari; pakai snapshot umur setara. Kurang dari 5 post per varian yang sebanding = DUGAAN, bahkan bila selisih besar. Evaluasi dengan `playbooks/belajar.md`; jika ada faktor eksternal (iklan, collab, pinned, musim/isu, topik, jam) tandai atau pisahkan. Eksperimen kecil memberi arah, tidak memastikan kausalitas.
5. Laporkan baseline → delta → keputusan (pertahankan / lanjut uji / hentikan) → satu perubahan berikutnya. Jika dua percobaan gagal, ganti asumsi, bukan tambah volume. Catat pengalaman dan preferensi yang dikonfirmasi di folder brand privat. Jangan mengklaim naik followers sebagai hasil skill sebelum data nyata.

## Cek kualitas sebelum merekomendasikan
- Beri 2–3 contoh post terbaik dan terlemah, metrik dan konteksnya. Jelaskan mengapa isi mungkin berhasil *menurut hipotesis*, bukan mengatribusikan pasti.
- Tunjukkan bukti konkret yang hanya kreator miliki: pengalaman, data milik sendiri yang ia setujui, foto/footage asli, percobaan dan koreksi. Buat yang bermanfaat bagi penonton meski belum mengenal kreator. Jangan mereka-reka pengalaman atau mengungkap data kesehatan/keluarga/kantor tanpa persetujuan khusus.
- Bandingkan draf vs versi tayang/diucapkan; pelajari perubahan yang dikonfirmasi pengguna. Anti-AI-slop: apakah bukti, suara, visual, dan takeaway terasa milik orang itu, bukan ringkasan generik?
