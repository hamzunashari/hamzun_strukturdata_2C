# index  0(-4)   1(-3)   2(-2)    3(-1)
nama = ["iyan", "zun", "yaser", "rezky"]
dosen = ["puad", "dwi", "jarir", "akbar"]

# mengambil data dari list
data_pertama = nama[-2]
print(f"data pertama : {data_pertama}")

# mengambil data terakhir
data_terakhir = nama[-1]
print(f"data terakhir : {data_terakhir}")

# menambah data
# nama.insert (posisi,item)
nama.insert(1,"iyan")
print(f"data setelah di tambah : {nama}")

# menambah data paling akhir
# nama.insert(-1,"aidil")
nama.append("aidil")
print(f"data setelah di tambah di akhir: {nama}")

# menggabungkan list
nama.extend(dosen)
print(f"data list gabungan : {nama}")

# menggabungkan nama dosen di tengah
nama[2:2] = dosen 
print(f"data list gabungan di tengah : {nama}")

# merubah data 
nama[0] = "yogi"
print(f"data setelah di edit : {nama}")

# menghapus data
nama.remove("yogi")
print(f"data setelah di hapus : \n{nama}")

# menghapus data paling akhir
nama.pop()
print(f"data paling akhir di hapus : \n{nama}")








# menambahkan data
