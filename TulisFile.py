from pathlib import Path

# membuka file data_baru.txt dengan mode write
file_path = Path(__file__).parent / "data_baru.txt"
with open(file_path, "w", encoding="utf-8") as data:
    # menulis kalimat di file data_baru.txt
    data.write("Adi Muhamad adalah Dosen UNIKU \n")
    data.write("Debian adalah Mahasiswa Bisnis Digital \n")
