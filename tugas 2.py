# soal:
# masukan nama anda ;{nama pendek anda}
# jika benar akan lanjut akan lanjut ke program selanjutnya
# jika salah,akan muncul pesan "silahkan coba lagi" 

# buat program yang menampilkan tabel perkalian dari angka yang di masukan user (1,10).
# contoh:
# 3 x 1= 3
# 3 x 2= 6
# ...
# 3 x 1= 10

# jawab:
nama= input ("masukan nama pendek anda") 
if nama== "hamzun":
    print("terima kasih telah mengisi nama pendek dengan benar") 
    print("silahkan lajut ke program berikutnya") 

else:
    print("nama pendek yang anda masukan salah") 
    print("silahkan coba lagi") 

    angka= int (input("mau lihat perkalian berapa")) 
    
    for i in range (1,11):
        hasil= angka*i 
        print(f"{angka}*{i}={hasil}") 
