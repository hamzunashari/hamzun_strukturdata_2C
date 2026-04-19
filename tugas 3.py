# minta user masukan angka 
# jika angka negatif,minta user untuk memasukan angka positif

# contoh:
# masukan angka : -3
# harus positif 
# masukan angka 

# jawab:

while True:
    angka = int(input("masukan angka yang anda mau:"))

    if angka >= 0:
        print(f"nilai angka:{angka}")
        print 
        ("hamzun ganteng sekali")

    else:
        print("harus positif")
        print("silahkan masukan amgka positif di halaman berikut")

        print(f"terima kasih anda telah memasukan angka{angka}")
        