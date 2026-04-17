while True:
    print("\nNIM Ganjil")
    print("1. A pangkat B")
    print("2. Hitung deret: 1 - 2/1 + 5/8 - 13/12 + ...")
    print("0. Keluar")

    pilihan = int(input("Masukkan pilihan: "))

    # MENU 1: A pangkat B
    if pilihan == 1:
        a = int(input("Masukkan bilangan (A): "))
        b = int(input("Masukkan pangkat (B): "))

        for i in range(1, b + 1):
            hasil = a ** i
            print(f"hasil {a} pangkat {i} adalah {hasil}")

    # MENU 2: Deret
    elif pilihan == 2:
        n = int(input("Masukkan jumlah suku: "))

        pembilang = [1, 2, 5, 13]
        penyebut = [1, 1, 8, 12]

        total = 0
        for i in range(n):
            if i % 2 == 0:
                total += pembilang[i] / penyebut[i]
            else:
                total -= pembilang[i] / penyebut[i]

        print("Hasil =", total)

    elif pilihan == 0:
        print("Program selesai")
        break

    else:
        print("Pilihan tidak valid")