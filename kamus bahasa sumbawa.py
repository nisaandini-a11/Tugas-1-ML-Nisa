# ==================================
# KAMUS SUMBAWA SEDERHANA
# ==================================

# dictionary kamus
kamus_sumbawa = {
    "saya": "kaji",
    "kamu": "sia",
    "mandi": "maneng",
    "makan": "mangan",
    "minum": "inum",
    "tidur": "tedung"
}

# input dari user
kalimat = input("Masukkan satu kata yang ingin di translate : ")

# ubah jadi list (jika lebih dari satu kata)
kata_list = kalimat.lower().split()

print()

# proses setiap kata
for kata in kata_list:
    if kata in kamus_sumbawa:
        print(f"translate dari kata ['{kata}'] adalah = {kamus_sumbawa[kata]}")
    else:
        print(f"Kata ['{kata}'] tidak ditemukan dalam kamus")