# Program ASCII Art EVANDA + Kapitalisasi Input User

ascii_art = {
    "A": [
        "   @   ",
        "  @ @  ",
        " @   @ ",
        "@@@@@@@",
        "@     @",
        "@     @"
    ],
    "E": [
        "@@@@@@ ",
        "@      ",
        "@@@@@  ",
        "@      ",
        "@      ",
        "@@@@@@ "
    ],
    "V": [
        "@     @",
        "@     @",
        " @   @ ",
        " @   @ ",
        "  @ @  ",
        "   @   "
    ],
    "N": [
        "@     @",
        "@@    @",
        "@ @   @",
        "@  @  @",
        "@   @ @",
        "@    @@"
    ],
    "D": [
        "@@@@@  ",
        "@    @ ",
        "@     @",
        "@     @",
        "@    @ ",
        "@@@@@  "
    ]
}

# Cetak ASCII art EVANDA (tetap)
teks_art = "EVANDA"
for baris in range(6):
    for huruf in teks_art:
        if huruf in ascii_art:
            print(ascii_art[huruf][baris], end="  ")
    print()



# Kompotensi 1
teks = input("Masukkan string 4 huruf kecil: ")


if len(teks) != 4 or not teks.islower():
    print("Input harus 4 huruf kecil semua!")
else:
    hasil = ""
    proses = []
    for ch in teks:
        kode_awal = ord(ch)              
        kode_kapital = kode_awal - 32   
        hasil += chr(kode_kapital)
        proses.append(f"{ch} -> {kode_awal} -> {kode_kapital} -> {chr(kode_kapital)}")

    
    print("\nHasil string kapital:", hasil)

    
    print("\nProses konversi:")
    for p in proses:
        print(p)





# Kompotensi 2
string1 = input("Masukkan string pertama : ")
print()
string2 = input("Masukkan string kedua   : ")
print()
string3 = input("Masukkan string ketiga  : ")
print()


hasil = string1 + " " + string2 + " " + string3


print("Hasil penggabungan tiga string tersebut adalah", hasil)





# Kompotensi 3
def hitung_karakter(teks, huruf):
    jumlah = 0
    for ch in teks:
        if ch == huruf:
            jumlah += 1
    return jumlah


kalimat = input("Masukkan sebuah kalimat: ")


kar = input("Masukkan karakter yang ingin dicari: ")


if len(kar) != 1:
    print("Input pencarian harus satu karakter saja!")
else:
    hasil = hitung_karakter(kalimat, kar)
    print(f"\nJumlah karakter '{kar}' pada kalimat adalah: {hasil}")

