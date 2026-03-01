while True:
    operasi = input("\nMasukkan Operasi : ")

    if operasi == "exit":
        print("Terima Kasih Sudah Menggunakan Aplikasi Kami")
        break

    if operasi == "+":
        angka1 = float(input("Masukkan Angka Pertama : "))
        angka2 = float(input("Masukkan Angka Ke Dua : "))
        print("Hasil :", angka1 + angka2)

    elif operasi == "-":
        angka1 = float(input("Masukkan Angka Pertama : "))
        angka2 = float(input("Masukkan Angka Ke Dua : "))
        print("Hasil :", angka1 - angka2)

    elif operasi == "*":
        angka1 = float(input("Masukkan Angka Pertama : "))
        angka2 = float(input("Masukkan Angka Ke Dua : "))
        print("Hasil :", angka1 * angka2)

    elif operasi == "/":
        angka1 = float(input("Masukkan Angka Pertama : "))
        angka2 = float(input("Masukkan Angka Ke Dua : "))
        print("Hasil :", angka1 / angka2)

    else:
        print("Perintah Tidak Dikenali")