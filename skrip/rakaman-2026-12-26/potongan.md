# Potongan rakaman 26 Dis (malam) dan rakaman kedua 25 Dis (Idris, sesi Asyraf 27 Dis selepas mp3 di-attach)

Masa dalam saat dari awal fail; sempadan ialah titik tengah antara perkataan terakhir dan perkataan pertama skrip berikutnya, dan `batch/finalize.py` memotong pada jeda senyap terdekat. Masa perkataan: transkrip-rakaman*.json (penjajaran ElevenLabs, teks sama dengan skrip termasuk tag arahan; BUKAN transkrip bebas, jadi kandungan audio belum disahkan secara bebas).

## rakaman-2026-12-26/rakaman1.mp3 (SRC_Q, 306.36 s, 9 skrip)
- sirah-usaid-bin-hudair: 0.000 hingga 51.610 s, pad 0.25
- sirah-rabiah-bin-kaab: 51.610 hingga 98.670 s, pad 0.25
- sirah-ukkasyah-bin-mihsan: 98.670 hingga 145.790 s, pad 0.25
- sirah-abu-hurairah-ayat-kursi: 145.790 hingga 196.870 s, pad 0.25
- tips-kulit-terbakar-matahari: 196.870 hingga 218.050 s, pad 0.25
- tips-sembelit-umrah: 218.050 hingga 238.310 s, pad 0.25
- tips-demam-umrah: 238.310 hingga 258.490 s, pad 0.25
- tips-elak-terjatuh-umrah: 258.490 hingga 283.010 s, pad 0.25
- tips-cirit-birit-umrah: 283.010 hingga 306.364 s, pad 0.25

## rakaman-2026-12-26/rakaman2.mp3 (SRC_R, 284.60 s, 11 skrip)
- tips-bas-awam-madinah: 0.000 hingga 25.065 s, pad 0.25
- tips-kemudahan-oku-masjidil-haram: 25.065 hingga 51.265 s, pad 0.25
- wangian-sebelum-niat-ihram: 51.265 hingga 79.425 s, pad 0.25
- idtiba-dan-ramal-tawaf: 79.425 hingga 106.525 s, pad 0.25
- batal-wuduk-ketika-sai: 106.525 hingga 132.785 s, pad 0.25
- miqat-ke-madinah-dahulu: 132.785 hingga 158.785 s, pad 0.25
- ziarah-telaga-zamzam: 158.785 hingga 180.345 s, pad 0.25
- ziarah-safa-marwah: 180.345 hingga 205.665 s, pad 0.25
- ziarah-bukit-pemanah-uhud: 205.665 hingga 231.185 s, pad 0.25
- ziarah-kubah-hijau: 231.185 hingga 256.705 s, pad 0.25
- ziarah-jabal-rahmah: 256.705 hingga 284.604 s, pad 0.25

## rakaman-2026-12-25/rakaman2.mp3 (SRC_S, 93.96 s, 3 skrip)
- sirah-abu-bakar-dan-umar-sedekah: 0.000 hingga 53.585 s, pad 0.25
- tips-hujan-di-masjidil-haram: 53.585 hingga 71.905 s, pad 0.25
- tips-waktu-sesak-masjidil-haram: 71.905 hingga 93.962 s, pad 0.25

Render: `batch/render.sh` (18 video tips_batch; Jabal Rahmah, Bukit Pemanah dan Kubah Hijau guna cabang khas dalam tips_batch.py) dan enjin bespoke `usaid.py`, `rabiah.py`, `ukkasyah.py`, `ayatkursi.py`, `sedekah.py`. Mux: `SRC_Q=... SRC_R=... SRC_S=... python3 batch/finalize.py <dir> - - <slug...>` (finalize.py kini menerima huruf sumber hingga z).
