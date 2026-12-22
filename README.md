# Modul 3: Pengelolaan File dengan Python

Folder ini berisi contoh dan latihan dasar untuk membaca serta mengelola file teks menggunakan Python. Materi ini cocok untuk pemula yang baru belajar bagaimana program menyimpan dan mengambil data dari file.

## Materi yang dipelajari

- Membaca isi file teks.
- Membaca file seluruhnya atau baris demi baris.
- Menulis teks ke file.
- Menambahkan teks tanpa menghapus isi yang sudah ada.
- Mengganti nama dan menghapus file.
- Menggunakan `Path` agar lokasi file merujuk ke folder project.

## Persiapan

Pastikan Python sudah terpasang. Contoh di folder ini menggunakan fitur bawaan Python, jadi tidak perlu memasang paket tambahan.

Buka terminal di folder ini, lalu jalankan file yang ingin dipelajari. Contoh:

```bash
python BacaFile.py
```

Di beberapa komputer, perintahnya mungkin `python3`:

```bash
python3 BacaFile.py
```

Jalankan satu contoh pada satu waktu. Beberapa program mengubah atau menghapus file, jadi baca bagian **Perhatian** sebelum menjalankannya.

## Daftar file

### Contoh program

| File | Kegunaan |
|---|---|
| `BacaFile.py`, `BacaFile2.py`, `BacaFile3.py` | Membaca dan menampilkan isi `Latihan1.txt`. Ketiganya adalah variasi contoh yang serupa. |
| `LoopFile.py` | Membaca file baris demi baris dengan perulangan `for`. |
| `TulisFile.py` | Menulis beberapa baris ke `data_baru.txt`. |
| `AppendFile.py` | Menambahkan baris ke akhir `data_baru.txt`. |
| `BacaTulisFile.py` | Menulis isi ke `data.txt`, lalu membacanya kembali. |
| `RenameFile.py` | Mencoba mengganti nama `Latihan1.txt` menjadi `LatihanSaya.txt`. |
| `HapusFile.py` | Menghapus `data_baru.txt` jika file tersebut tersedia. |
| `Latihan.py` | Membandingkan cara membaca seluruh isi file dengan `read()` dan membaca per baris dengan `for`. |
| `Tugas.py` | Contoh alur menulis, membaca, mengganti nama, lalu menghapus file. |

### File teks untuk latihan

- `Latihan1.txt` dan `LatihanSaya.txt`: contoh isi teks untuk latihan membaca.
- `data.txt`: contoh file yang digunakan oleh `BacaTulisFile.py` dan `Latihan.py`.
- `data_baru.txt`: contoh file yang digunakan oleh `TulisFile.py`, `AppendFile.py`, dan `HapusFile.py`.

## Memahami mode file

Saat menggunakan `open()`, huruf mode menentukan apa yang dilakukan Python:

| Mode | Arti | Yang perlu diingat |
|---|---|---|
| `"r"` | Membaca | File harus sudah ada. |
| `"w"` | Menulis | Membuat file jika belum ada, tetapi menghapus isi lama jika file sudah ada. |
| `"a"` | Menambahkan | Menulis di akhir file dan mempertahankan isi yang sudah ada. |

Pola yang sering digunakan:

```python
from pathlib import Path

file_path = Path(__file__).parent / "Latihan1.txt"

with open(file_path, "r", encoding="utf-8") as file:
    isi = file.read()
    print(isi)
```

`Path(__file__).parent` menunjuk ke folder tempat file Python berada. Dengan begitu, program mencari file teks di folder yang sama dengan programnya. Blok `with` akan menutup file secara otomatis setelah selesai digunakan.

## Perhatian

- `TulisFile.py` membuka `data_baru.txt` dengan mode `"w"`. Menjalankannya akan mengganti isi file tersebut.
- `AppendFile.py` memakai mode `"a"`, sehingga menjalankannya berkali-kali akan menambahkan baris yang sama berkali-kali.
- `HapusFile.py` menghapus `data_baru.txt`.
- `Tugas.py` membuat `output.txt`, mengganti namanya menjadi `new_output.txt`, lalu menghapus file tersebut. File keluaran tidak tersisa setelah program selesai.
- `RenameFile.py` tidak akan mengganti nama jika `LatihanSaya.txt` sudah ada. Pastikan memahami kondisi file sebelum mencoba mengubah nama.

## Urutan belajar yang disarankan

1. Mulai dengan `BacaFile.py` dan `LoopFile.py` untuk memahami cara membaca.
2. Pelajari `TulisFile.py` untuk memahami cara menyimpan teks.
3. Bandingkan dengan `AppendFile.py` untuk melihat perbedaan menulis dan menambahkan.
4. Lanjutkan ke `BacaTulisFile.py` dan `Latihan.py`.
5. Pelajari `RenameFile.py`, `HapusFile.py`, dan `Tugas.py` setelah memahami bahwa program tersebut mengubah file.
