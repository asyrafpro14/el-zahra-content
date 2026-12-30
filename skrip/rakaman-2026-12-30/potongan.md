# Potongan rakaman 30 Dis (Idris, run berjadual)

rakaman1.mp3 BELUM ada di repo (muat turun disekat dari sesi cloud; Asyraf perlu attach). 129.36 s, 3 skrip, 917 kredit. Flow ElevenLabs: TBBhXMk7RZNW8yfmlZoq.
Masa dari awal fail; sempadan ialah titik tengah antara perkataan terakhir dan perkataan pertama skrip berikutnya. Potong pada jeda senyap terdekat (silencedetect) selepas mp3 ada. Masa perkataan: transkrip-rakaman1.json (penjajaran ElevenLabs, 0 kredit; teks sama dengan skrip perkataan demi perkataan, BUKAN pengesahan bebas kandungan audio).

- sirah-hanzalah-sesaat-dan-sesaat: 0.000 hingga 53.650 s (perkataan pertama 0.170 s, terakhir tamat 53.450 s; 100 patah)
- tips-jemaah-alahan: 53.650 hingga 77.130 s (perkataan pertama 53.850 s, terakhir tamat 76.890 s; 48 patah)
- sirah-salman-dan-abu-darda: 77.130 hingga 129.450 s (perkataan pertama 77.370 s, terakhir tamat 129.450 s; 100 patah)

engine/words/<slug>.json: masa relatif kepada sempadan di atas, dengan pad 0.25 s (anggaran; semak semula selepas potongan sebenar).
Teks yang dirakam: rakaman1.txt (Hanzalah dan Salman dengan pembetulan wajib Zaid 29 Dis; alahan tanpa perubahan).

31 Dis (sesi Asyraf): rakaman1.mp3 di-attach Asyraf (129.41 s) dan disimpan di sini. Jeda senyap sebenar di sempadan: 53.36 hingga 53.85 s dan 76.77 hingga 77.33 s. Potongan dalam `engine/batch/cuts.json` (src "u"). Render: `engine/hanzalah.py`, `engine/salman.py` (objek bersama `engine/halaman.py`) dan `batch/render.sh`; mux: `SRC_U=../skrip/rakaman-2026-12-30/rakaman1.mp3 python3 batch/finalize.py <dir> - - sirah-hanzalah-sesaat-dan-sesaat tips-jemaah-alahan sirah-salman-dan-abu-darda`.
