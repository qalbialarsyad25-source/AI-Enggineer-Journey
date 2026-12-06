# meminta pengguna input data

name = input("Masukkan nama: ")
tahun = int(input("Masukkan tahun : "))
penjualan = input("Masukkan penjualan global: ")

penjualan = float(penjualan)

print()
print("===== Game Information =====")
print(f"Game Name: {name}")
print(f"Release Year: {tahun}")
print(f"Global Sales: {penjualan}")
print()

print("===== DATA TYPES =====")
print(type(name))
print(type(tahun))
print(type(penjualan))
