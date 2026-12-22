from pathlib import Path

# membuka file data_baru.txt dengan mode append
file_path = Path(__file__).parent / "data_baru.txt"
with open(file_path, "a", encoding="utf-8") as data:
    # menambahkan kalimat di file data_baru.txt
    data.write("Muhammad Bilal Mahasiswa ITB \n")
