def konversi_suhu(nilai,dari,ke):

    dari = dari.lower()
    ke = ke.lower()

    if dari not in ['c','f','k']:
        return "Satuan asal tidak valid. Gunakan 'C', 'F', atau 'K'."
    if dari == 'k' and nilai < 0:
        return "Nilai suhu dalam Kelvin tidak boleh negatif."
    if dari == ke:
        return nilai
    
    if dari == 'c' and ke  ==  'f':
        return (nilai * 9/5) + 32
    elif dari == 'c' and ke == 'k':
        return nilai + 273.15
    elif dari == 'f' and ke == 'c':                             
        return (nilai - 32) * 5/9
    elif dari == 'f' and ke == 'k':
        return (nilai - 32) * 5/9 + 273.15
    elif dari == 'k' and ke == 'c':
        return nilai - 273.15
    elif dari == 'k' and ke == 'f':
        return (nilai - 273.15) * 9/5 + 32
    
input_nilai = float(input("Masukkan nilai suhu: "))
input_dari = input("Masukkan satuan asal (C, F, K): ")
input_ke = input("Masukkan satuan tujuan (C, F, K): ")
hasil = konversi_suhu(input_nilai, input_dari, input_ke)
print(f"Hasil konversi: {hasil} {input_ke.upper()}")