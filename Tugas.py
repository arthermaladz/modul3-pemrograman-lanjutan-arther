import os
from pathlib import Path

base_dir = Path(__file__).parent
output_path = base_dir / "output.txt"
new_output_path = base_dir / "new_output.txt"

# Menulis ke file baru
with open(output_path, "w", encoding="utf-8") as file:
    file.write("Python File Handling\nLearning File Operations in Python")

# Membaca isi file setelah ditulis
with open(output_path, "r", encoding="utf-8") as file:
    data = file.read()
    print("Isi file 'output.txt' setelah ditulis:")
    print(data)

# Mengganti nama file dari 'output.txt' menjadi 'new_output.txt'
os.rename(output_path, new_output_path)
print("\nFile berhasil diganti nama menjadi 'new_output.txt'.")

# Menghapus file 'new_output.txt'
os.remove(new_output_path)
print("\nFile 'new_output.txt' berhasil dihapus.")
