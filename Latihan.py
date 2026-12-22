from pathlib import Path

file_path = Path(__file__).parent / "data.txt"

# Membaca seluruh isi file dengan .read()
with open(file_path, "r", encoding="utf-8") as file:
    data = file.read()
    print("Di bawah ini adalah Isi file data.txt yang di baca menggunakan metode .read():")
    print(data)

print("\nDi bawah ini adalah Isi file data.txt yang di baca menggunakan metode for")
# Membaca file baris per baris dengan for
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())  # strip() menghapus karakter newline di akhir baris
