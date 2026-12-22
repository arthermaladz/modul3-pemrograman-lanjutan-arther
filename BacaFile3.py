from pathlib import Path

# membuka file Latihan1.txt dengan mode read
path_data = Path(__file__).parent / "Latihan1.txt"
with open(path_data, "r", encoding="utf-8") as data:
    # mencetak isi Latihan1.txt
    print(data.read())
