# Potongan rakaman 28 Dis (Idris, run berjadual)

rakaman1.mp3 SUDAH ada di repo (di-attach Asyraf 29 Dis; SRC_T dalam batch/cuts.json). 75.68 s, 2 skrip, 574 kredit.
Masa dari awal fail; sempadan ialah titik tengah antara perkataan terakhir dan perkataan pertama skrip berikutnya. Potong pada jeda senyap terdekat (silencedetect) selepas mp3 ada. Masa perkataan: transkrip-rakaman1.json (penjajaran ElevenLabs, 0 kredit; teks sama dengan skrip perkataan demi perkataan, BUKAN pengesahan bebas kandungan audio).

- sirah-abu-umair-burung-kecil: 0.000 hingga 52.405 s (perkataan pertama 0.105 s)
- tips-jemaah-buah-pinggang: 52.405 hingga 75.785 s

engine/words/sirah-abu-umair-burung-kecil.json dan engine/words/tips-jemaah-buah-pinggang.json: anggaran daripada sempadan di atas (tanpa pad); semak semula selepas potongan sebenar.

29 Dis (sesi Asyraf): masa perkataan dibetulkan daripada transkrip (sirah 102 patah, tips 52 patah; fail asal tersilap satu perkataan di sempadan) dengan pad 0.25 s. Jeda senyap sebenar di sempadan: 51.66 hingga 52.33 s. Render: `engine/abuumair.py` dan `batch/render.sh`; mux: `SRC_T=../skrip/rakaman-2026-12-28/rakaman1.mp3 python3 batch/finalize.py <dir> - - sirah-abu-umair-burung-kecil tips-jemaah-buah-pinggang`.
