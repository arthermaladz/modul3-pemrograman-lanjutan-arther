from pathlib import Path

# membuka file Latihan1.txt dengan mode read
file_path = Path(__file__).parent / "Latihan1.txt"
with open(file_path, "r", encoding="utf-8") as data:
    # mencetak isi Latihan1.txt
    print(data.read())
