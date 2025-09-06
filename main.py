from utils import konversi_suhu


print("=== KONVERSI SUHU ===")

input_nilai = float(input("Masukkan nilai suhu: "))
input_dari = input("Masukkan satuan asal (C, F, K): ")
input_ke = input("Masukkan satuan tujuan (C, F, K): ")      

hasil = konversi_suhu(input_nilai, input_dari, input_ke)

print(f"Hasil: {input_nilai} {input_dari.upper()} = {hasil} {input_ke.upper()}")