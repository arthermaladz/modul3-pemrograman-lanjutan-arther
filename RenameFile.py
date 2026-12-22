import os
from pathlib import Path

base_dir = Path(__file__).parent
sumber = base_dir / "Latihan1.txt"
tujuan = base_dir / "LatihanSaya.txt"

if not sumber.exists():
    print(f"File sumber '{sumber.name}' tidak ditemukan.")
elif tujuan.exists():
    print(f"File tujuan '{tujuan.name}' sudah ada; rename dilewati agar tidak menimpa file yang ada.")
else:
    os.rename(sumber, tujuan)
    print(f"File '{sumber.name}' berhasil diubah nama menjadi '{tujuan.name}'.")
