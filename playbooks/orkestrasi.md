# Orkestrasi konten: satu order, hasil teruji

Terinspirasi dari [Noodle v0.1.5](https://github.com/poteto/noodle) karya Lauren Tan: scheduler memisahkan brief, order, eksekusi, quality, dan refleksi. Ini adaptasi proses, **bukan instalasi atau scheduler otomatis**. Skill tetap bisa dipanggil langsung; gunakan alur ini untuk antrean konten, eksperimen, atau kerja lintas agen. Tidak ada perubahan ke persetujuan publikasi.

## 1. Brief sebelum order
Di folder brand privat, baca state terbaru: akun terverifikasi dan perannya, tujuan konten, backlog ide, draf/versi/slot yang sudah dipakai, persetujuan yang berlaku, bukti sumber dan hak visual, metrik dengan umur observasi, agent aktif, dan kapasitas. Bedakan fakta yang terverifikasi, hipotesis, dan data yang tidak tersedia. Jangan menaruh state, token, log, atau data brand di repo publik.

Pilih satu order paling berguna yang bisa selesai; beri alasan berdasarkan tujuan audiens dan bukti. Prioritaskan menyelesaikan versi terbuka daripada membuat varian tak diminta. Jika ada blocker atau draf yang sudah memenuhi slot tersebut, jangan menggandakan order. Antrean boleh kosong. Tahapan yang bergantung satu sama lain harus berurutan; riset sumber dan eksplorasi visual yang benar-benar independen boleh paralel dalam lingkungan privat. Tidak perlu agen tambahan untuk cek deterministik.

## 2. Kontrak order privat
Simpan satu kandidat order per pekerjaan; gunakan format setara Markdown/JSON, terpisah dari state aktif. Contoh generik (bukan data pengguna atau perintah eksekusi):

```yaml
order_id: example-content-01
account: verified-account-id
brand_role: education
goal: utility
baseline_version: draft-v1
baseline_hash: "<hash atau ID versi stabil>"
hypothesis: "Satu checklist meningkatkan manfaat yang bisa disimpan."
acceptance:
  - "Satu masalah, satu ide, satu tindakan; klaim cocok dengan sumber primer."
  - "Naskah, caption, visual dan hak penggunaan cocok; semua slide dilihat."
  - "Kualitas di-review sebelum dinyatakan siap; publikasi tetap menunggu izin."
stages: [execute, quality, reflect]
status: candidate
```

Aktifkan hanya setelah memastikan baseline masih terbaru, akun cocok, tidak ada agen lain menulis versi yang sama, acceptance jelas, dan tahap tersebut berada dalam cakupan permintaan. Jika tidak, tulis blocked/no-op, bukan menjalankan draf lama. ID akun, versi dan cakupan tetap melekat sampai receipt. Pisahkan klaim edukasi dari pengalaman yang memang diizinkan, serta identitas dan metrik akun personal dari akun edukasi.

## 3. Pipeline
- **Execute (Builder):** baca brief/brand, adu lima hook sesuai `uji-naskah.md`, pilih berdasarkan uji pembaca yang benar-benar dilakukan (atau label self-review). Buat kandidat naskah/visual dalam versi privat baru. Gunakan ledger sumber: kalimat klaim, sumber primer, populasi/konteks, angka/satuan, batas, dan izin. Ikuti `story-gate.md`; pengalaman tanpa bukti atau izin tidak dipalsukan. Ubah satu variabel per eksperimen.
- **Quality (Critic → Verifier):** uji asumsi, baca sumber sendiri, lacak klaim ke kalimat persis, cek batas riset, anti-AI-slop, tone, hak visual, dan kecocokan caption dengan hasil render. Jalankan cek struktural yang relevan; cek semua slide/frame. Gunakan reviewer terpisah jika nilai risikonya tinggi dan tersedia; bila tidak, label self-review, bukan independent. Verifier membandingkan acceptance dan baseline dengan artefak akhir. Catat PASS/FAIL/UNVERIFIED per cek; jangan mengganti kegagalan dengan asumsi. Baru promosikan kandidat sebagai draf untuk ditinjau setelah cek wajib lulus, bukan sebagai unggahan otomatis.
- **Reflect:** rekam receipt privat: order ID, akun/role, baseline dan kandidat versi/hash, delta, pemeriksaan benar-benar dijalankan + hasil/bukti, status, blocker dan next action. Jika gagal, simpan bukti, kembalikan kandidat (jangan menimpa draf yang sudah disetujui) dan coba paling banyak satu pendekatan baru di siklus itu. Setelah dua kegagalan sejenis, uji asumsi dulu; bila tak ada perbaikan, idle. Sesudah konten benar-benar tayang, evaluasi hasil 48h/7d sesuai `evaluasi.md`; kunci metrik sebelum tayang dan pisahkan distribusi serta umur observasi. Klaim hasil tidak boleh berasal dari simulasi atau data yang belum matang. Koreksi berulang menjadi aturan teruji sesuai `belajar.md`.

## 4. Batas tindakan dan receipt
Status dapat berupa candidate, blocked, failed, draft-ready, approved, scheduled, published, verified; tahap internal lulus tidak menaikkan status eksternal.

`approved` membutuhkan persetujuan eksplisit untuk **akun tujuan + versi aktual (caption, visual/urutan) + tindakan (jadwal/tayang/balasan/undangan) + waktu/penerima jika berlaku**. Persetujuan lama, afirmasi dari konteks yang berbeda, atau persetujuan negatif/tidak jelas tidak cukup. Verifikasi identitas dan keadaan saat ini sebelum tindakan. Setelah perubahan isi/akun/tindakan/waktu, kembali ke draf dan minta persetujuan yang relevan. Tidak ada persetujuan dari output quality, schedule hint, riwayat agen, atau receipt. Tidak ada instruksi auto-post, auto-reply, auto-engagement, bypass login/rate limit, atau publikasi dengan menjalankan loop ini.

Uji meja sebelum menggunakan:
- Draf versi B menggantikan A yang pernah disetujui: boleh menyiapkan B secara privat, **tidak** menjadwalkannya.
- Akun tujuan berbeda atau versi disetujui tidak cocok dengan file: blocked; cek dan jangan tulis atau tayang pada akun salah.
- Bukti klaim belum ada atau render belum diperiksa: tandai gagal/belum terverifikasi; jangan cap draft-ready.
- Slot sama sudah terisi, tidak ada perubahan maupun metrik matang: no-op; laporkan tanpa menambah konten atau mensimulasikan hasil.

Prinsip adaptasi, bukan menyalin runtime Noodle. Sumber: [INSTALL.md](https://github.com/poteto/noodle/blob/main/INSTALL.md), [skill-authoring.md](https://github.com/poteto/noodle/blob/main/.agents/skills/noodle/references/skill-authoring.md), [schedule skill](https://github.com/poteto/noodle/blob/main/.agents/skills/schedule/SKILL.md). Lauren Tan, MIT.


## Eksperimen kreatif terkendali (harness v2)

Kunci satu hipotesis, versi awal, tujuan akun, metrik utama, ambang bermakna, jendela observasi, waktu/biaya dan cek wajib sebelum kandidat. Misalnya, perubahan hook untuk simpan per 1.000 reach; umur observasi dan distribusi berbeda berarti tidak menyimpulkan sebab. Jangan mengganti metrik setelah melihat hasil. Bandingkan variasi setara; variabel lain yang tidak diuji tetap konsisten. Uji pembaca AI bukan engagement atau opini pengguna nyata.

- Reproduksi masalah visual dari render aktual, perbaiki satu variabel, cek kembali gejala lama dan seluruh kandidat. Untuk foto personal/race, verifikasi subjek dan event dari bukti, bukan tebakan identitas. Bandingkan 6–12 kandidat relevan bila tersedia atau jumlah yang benar-benar ada; singkirkan burst duplikat, pilih 2–3 calon hero, cek aksi, ketajaman, komposisi dan ruang stiker. Hindari foto berulang tanpa alasan, jangan menutupi wajah/bib, mengubah stiker, wajah, kredit atau konteks. Foto tahunan tidak membuktikan PR tertentu; jika foto asli belum ada, tahan slide terkait.
- Jika istilah brand atau peran akun ambigu, selesaikan definisinya di folder brand privat. Catat keputusan penting, bukan menambah aturan untuk tiap selera sesaat.
- Receipt privat: akun/versi, rubrik, kondisi/umur data, hasil sebelum/sesudah, durasi, bukti, cek regresi, keputusan. KEEP hanya kandidat internal; tidak ada re-post otomatis, tindakan publik, atau perubahan hak persetujuan. Jika data belum matang, jangan klaim hasil audiens; jika tidak ada perubahan atau bukti baru, no-op.

Uji meja: rubrik berubah → incomparable; sumber tidak cocok atau foto menyesatkan → reject; caption baru belum disetujui → hanya privat; likes berbeda dengan reach yang tidak setara → tidak menyatakan efek; draf lebih bagus menurut AI → bukan bukti traction sebelum tayang.


Conceptual sources: [Karpathy – autoresearch](https://github.com/karpathy/autoresearch/blob/master/program.md), [Pocock – TDD](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md), [diagnosing-bugs](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md), and [skill catalog](https://github.com/mattpocock/skills). No upstream executable or runtime installation. Desk examples are hypothetical, not executed tests.

## Engineering performance contract (harness v3)

Apply this to engineering and tooling work, not to the creative or research objective itself. Do the hard, correct thing: reproduce the real failure, profile before optimizing, identify its root cause, make the smallest coherent fix, and verify the original regression. Do not hide slow code behind cache, longer timeouts, caps or retries. Keep security controls, resource limits, required deadlines, reliability safeguards and legitimate architecture-driven caching intact; each has a purpose independent of the benchmark.

- **Hot path or scale:** establish a reproducible representative workload and baseline (latency/throughput, p50/p95, CPU/memory, or frame time as applicable). Record hardware/runtime, input size, warm/cold conditions and repeated runs. Estimate a useful upper/lower bound from measured or documented bandwidth, cycles, cores, I/O or frame budget (e.g. 60 fps affords 16.67 ms per frame, not all available to one subsystem). Identify the gap and its actual bottleneck; do not promise theoretical peak on shared hardware.
- Freeze the workload, correctness checks, safety/privacy, quality threshold and time/cost budget. Iterate one hypothesis at a time in an isolated candidate. Measure against the same baseline, retaining only meaningful repeatable gains with all regression gates passing. Report noise and uncertainty; revert slower or unsafe candidates. Stop at diminishing returns, budget, or an externally blocked dependency; record the gap and next hypothesis rather than looping indefinitely.
- **Cold path or small bugfix:** use a minimal failing regression and a simple fix. No speculative profiling, new abstraction or optimization if there is no demonstrated material bottleneck.
- **Receipt:** problem, baseline and candidate revision, workload, bottleneck and bound (or not applicable), before/after metrics and units, repeatability, correctness checks, verdict KEEP/ROLLBACK/UNVERIFIED and next step. A missing measurement is never a performance win; an optimization cannot bypass the existing approval gate.

For non-engineering work, transfer the discipline of root-cause analysis and comparable evidence, not hardware targets. Do not confuse throughput with quality.

Desk checks (reasoning examples, not executed benchmarks): increasing a timeout without fixing latency → not a performance improvement; removing a rate/security limit to improve a benchmark → reject; faster median with failed correctness or unacceptable tail/memory regression → rollback; reproducible improvement on equal workload with mandatory gates passing → keep candidate; a one-off cold bug with a correct minimal fix → no additional optimization.

For influencer-mode, benchmark generation/rendering and local asset processing, not comment/follow velocity; never reduce image quality, evade platform limits or automate public engagement to improve throughput.
