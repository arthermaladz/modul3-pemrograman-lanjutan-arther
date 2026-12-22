import os
from pathlib import Path

# perintah menghapus file
file_path = Path(__file__).parent / "data_baru.txt"
if file_path.exists():
    os.remove(file_path)
    print(f"File '{file_path.name}' berhasil dihapus.")
else:
    print(f"File '{file_path.name}' tidak ditemukan.")
