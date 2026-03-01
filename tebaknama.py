# ===============================
# GAME TEBAK NAMA SEDERHANA
# Menggunakan While dan State
# ===============================

# daftar nama
daftar_nama = [
    "Septi", "Bayu", "Budi",
    "Tono", "Dika", "Danu",
    "Anto", "Elga", "Safi", "Anto"
]

# STATE GAME
state = True
max_percobaan = 3
percobaan = 0

print("=== GAME TEBAK NAMA ===")
print()

# Player 1 input secret name
secret_name = input("Player 1: Masukkan secret name: ")

print("\nSecret name yang anda masukkan sudah tersimpan di sistem kami.")
print("Biarkan teman anda untuk menebaknya")
print()

print("Daftar Nama :", ", ".join(daftar_nama))
print()
print("Sekarang Giliran Lawan mu yang menebak")
print()

# Loop game
while state:
    tebakan = input("Player 2: Masukkan secret name yang akan kamu tebak: ")
    percobaan += 1

    # jika benar
    if tebakan == secret_name:
        print("\n🎉 Selamat! Tebakan kamu benar!")
        print("Terima Kasih Sudah Mencoba Games Kami")
        state = False

    # jika salah
    else:
        sisa = max_percobaan - percobaan
        
        if sisa > 0:
            print(f"\n{percobaan}. Maaf Tebakan mu salah | coba lagi ya...")
            print(f"Sisa anda mencoba {sisa} kali lagi\n")
        else:
            print("\nSayang Sekali Kesempatan Mu Sudah Habis")
            print("Terima Kasih Sudah Mencoba Games Kami")
            state = False