# Cuci Piring — Latihan OpenCV dengan Python

Kumpulan contoh sederhana untuk belajar membaca gambar, mengubah gambar menjadi grayscale, membuka kamera, menyimpan hasil capture, mendeteksi warna merah, dan mencoba deteksi warna yang menyerupai api secara real-time.

> **Penting:** `06_deteksi_api.py` hanya demo pengolahan warna HSV. Ini bukan sistem alarm atau detektor kebakaran yang andal dan tidak boleh digunakan untuk keselamatan.

## Isi proyek

| File | Fungsi | Input/output |
| --- | --- | --- |
| `01_baca_gambar.py` | Membaca dan menampilkan gambar | Membaca `image.png` |
| `02_grayscale.py` | Mengubah gambar menjadi grayscale | Membaca `image.png`, menyimpan `gambar_gray.png` |
| `03_buka_kamera.py` | Menampilkan video kamera | Memerlukan kamera |
| `04_sisipkan_teks.py` | Menampilkan teks pada video dan mengambil foto | Tekan `s` untuk menyimpan `hasil_capture.png` |
| `05_deteksi_warna.py` | Menyaring warna merah dari gambar | Membaca `haha.png` |
| `06_deteksi_api.py` | Demo deteksi area berwarna merah/oranye/kuning dari kamera | Memerlukan kamera |

## Persyaratan

- Python **3.10 atau lebih baru** (disarankan).
- Git, jika ingin mengunduh proyek dengan `git clone`.
- Kamera yang dapat diakses komputer untuk menjalankan file `03`, `04`, dan `06`.
- Dependensi Python: `opencv-python` dan `numpy`.
- Izin akses kamera pada sistem operasi. Skrip menampilkan jendela, jadi jalankan di komputer dengan desktop/display grafis, bukan terminal server tanpa GUI.

## Instalasi dari awal

### 1. Pasang Python dan Git

Pasang Python 3.10+ dari [python.org/downloads](https://www.python.org/downloads/) atau melalui pengelola paket sistem operasi. Saat memasang Python di Windows, centang **Add Python to PATH** bila opsi tersebut tersedia.

Pasang Git dari [git-scm.com/downloads](https://git-scm.com/downloads) jika belum tersedia. Periksa instalasi di terminal:

```bash
python --version
 git --version
```

Di macOS/Linux, perintah Python biasanya `python3`, jadi periksa dengan:

```bash
python3 --version
 git --version
```

### 2. Unduh repository

Buka terminal (PowerShell/Command Prompt di Windows, Terminal di macOS/Linux), lalu jalankan:

```bash
git clone https://github.com/Boerhan06/cuci-piring.git
cd cuci-piring
```

Jika belum memasang Git, buka halaman repository di GitHub, pilih **Code → Download ZIP**, ekstrak ZIP, lalu buka terminal pada folder hasil ekstrak.

### 3. Buat dan aktifkan virtual environment

Virtual environment menjaga paket proyek ini terpisah dari paket Python lain di komputer.

**Windows — PowerShell:**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Jika PowerShell menolak aktivasi karena kebijakan skrip, gunakan **Command Prompt** dan jalankan:

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Setelah aktif, biasanya prompt terminal menampilkan `(.venv)`.

> Jika pembuatan environment di Ubuntu/Debian gagal karena `venv` belum tersedia, pasang paket sistemnya lalu ulangi: `sudo apt update && sudo apt install python3-venv`.

### 4. Pasang dependensi

Dengan virtual environment masih aktif, jalankan:

```bash
python -m pip install --upgrade pip
python -m pip install opencv-python numpy
```

Di macOS/Linux, jika perintah `python` tidak ditemukan, gunakan `python3 -m pip ...`. Paket `opencv-python` sudah menyediakan modul `cv2`; jangan memasang `opencv-python-headless` untuk contoh ini karena skrip menggunakan jendela `cv2.imshow`.

## Menjalankan contoh

Pastikan terminal sedang berada di folder utama `cuci-piring` dan virtual environment sudah aktif. Jalankan satu file setiap kali:

```bash
python 01_baca_gambar.py
python 02_grayscale.py
python 03_buka_kamera.py
python 04_sisipkan_teks.py
python 05_deteksi_warna.py
python 06_deteksi_api.py
```

Di macOS/Linux jika `python` tidak tersedia, ganti `python` dengan `python3`. Di Windows, `py` juga dapat digunakan, misalnya `py 01_baca_gambar.py`.

### Kontrol kamera

- `03_buka_kamera.py`: tekan **q** pada jendela kamera untuk keluar.
- `04_sisipkan_teks.py`: tekan **s** untuk menyimpan foto sebagai `hasil_capture.png`; tekan **q** untuk keluar.
- `06_deteksi_api.py`: tekan **q** pada jendela video untuk keluar. Jendela ini menunjukkan kamera, mask warna, dan hasil penyaringan.

Tekan tombol saat jendela OpenCV aktif. Foto hasil capture disimpan pada folder kerja saat skrip dijalankan.

## Gambar yang digunakan

Repository menyertakan `image.png` dan `haha.png`. Skrip gambar mencari file dengan nama tersebut relatif terhadap folder kerja terminal. Karena itu, jalankan perintah dari folder utama proyek seperti pada langkah di atas. Jika mengganti gambar, pertahankan nama file atau ubah nama/path di skrip terkait.

## Troubleshooting

- **`ModuleNotFoundError: No module named 'cv2'`** — aktifkan `.venv`, lalu jalankan `python -m pip install opencv-python numpy`.
- **`ModuleNotFoundError: No module named 'numpy'`** — aktifkan `.venv`, lalu jalankan `python -m pip install numpy`.
- **Gambar tidak ditemukan / `imread` gagal** — pastikan `image.png` atau `haha.png` ada dan terminal berada di direktori utama repository.
- **Kamera tidak dapat dibuka** — tutup aplikasi lain yang sedang memakai kamera, cek izin kamera untuk terminal/Python, dan pastikan kamera tersedia. `0` pada `cv2.VideoCapture(0)` adalah kamera default; perangkat dengan beberapa kamera mungkin perlu indeks berbeda.
- **Jendela tidak muncul atau error GUI** — jalankan pada sesi desktop lokal, bukan lingkungan headless/SSH tanpa display; pastikan memasang `opencv-python`, bukan `opencv-python-headless`.
- **Tidak bisa menjalankan `python`** — Windows dapat memakai `py`; macOS/Linux biasanya memakai `python3`.
- **PowerShell menolak aktivasi `.venv`** — gunakan Command Prompt dengan `.venv\Scripts\activate.bat`, atau ikuti kebijakan eksekusi PowerShell yang berlaku pada komputer Anda.

## Menonaktifkan virtual environment

Saat selesai, jalankan:

```bash
deactivate
```

Untuk sesi kerja berikutnya, buka terminal di folder proyek dan aktifkan kembali environment (`.\.venv\Scripts\Activate.ps1` di PowerShell Windows, atau `source .venv/bin/activate` di macOS/Linux).