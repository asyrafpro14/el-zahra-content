# Potongan rakaman 31 Dis (Idris, run berjadual)

rakaman1.mp3 BELUM ada di repo (muat turun disekat dari sesi cloud; Asyraf perlu attach). 94.4 s, 3 skrip, 688 kredit. Flow ElevenLabs: mVZUCxaG3IgvCiB7zHpM.
Masa dari awal fail; sempadan ialah titik tengah antara perkataan terakhir dan perkataan pertama skrip berikutnya (jeda lebih kurang 0.32 s pada kedua-dua sempadan). Potong pada jeda senyap terdekat (silencedetect) selepas mp3 ada. Masa perkataan: transkrip-rakaman1.json (penjajaran ElevenLabs, 0 kredit; teks sama dengan skrip perkataan demi perkataan, BUKAN pengesahan bebas kandungan audio).

- sirah-ibu-dan-tiga-biji-kurma: 0.000 hingga 51.625 s (perkataan pertama 0.105 s, terakhir tamat 51.465 s; 94 patah)
- tips-beg-ubat-kecil: 51.625 hingga 74.025 s (perkataan pertama 51.785 s, terakhir tamat 73.865 s; 45 patah)
- ziarah-lantai-marmar-dataran-tawaf: 74.025 hingga 94.705 s (perkataan pertama 74.185 s, terakhir tamat 94.505 s; 42 patah)

engine/words/<slug>.json: masa relatif kepada sempadan di atas, dengan pad 0.25 s (anggaran; semak semula selepas potongan sebenar). Potongan dalam `engine/batch/cuts.json` (src "v").
Teks yang dirakam: rakaman1.txt (kurma tanpa perubahan; beg ubat "bawa secukupnya"; lantai marmar tanpa ayat penyaman udara: pembetulan wajib Zaid 30 Dis).

Sedia untuk render selepas mp3 ada (dari engine/):
- Sirah: `engine/kurma.py` (baru; objek bersama `engine/halaman.py`). `EVENTS=ev.json python3 kurma.py && python3 sfx.py ev.json sfx.wav && OUT=silent.mp4 python3 kurma.py`.
- Tips dan ziarah: spec dalam `engine/batch/specs.py` (`tips-beg-ubat-kecil` PRESET madinah, `ziarah-lantai-marmar-dataran-tawaf` PRESET haram). `batch/render.sh <dir> tips-beg-ubat-kecil ziarah-lantai-marmar-dataran-tawaf`.
- Mux: `SRC_V=../skrip/rakaman-2026-12-31/rakaman1.mp3 python3 batch/finalize.py <dir> - - sirah-ibu-dan-tiga-biji-kurma tips-beg-ubat-kecil ziarah-lantai-marmar-dataran-tawaf`.
Frame semakan (PREVIEW, masa perkataan anggaran) sudah dilihat Idris 31 Dis untuk ketiga-tiganya: susun atur muat, tiada manusia, label ilustrasi ada.
