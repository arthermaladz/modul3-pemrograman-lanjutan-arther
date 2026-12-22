from pathlib import Path

# Membuat file baru
file_path = Path(__file__).parent / "data.txt"
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Hello, world!\n")
    file.write("Ini adalah contoh penulisan ke file.")

# Membaca file
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
