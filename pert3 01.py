# Studi Kasus 1 - Toko Hewan

def bt_sedang(x):
    if x <= 30 or x >= 90:
        return 0
    elif x == 60:
        return 1
    elif x < 60:
        return (x - 30) / 30
    else:
        return (90 - x) / 30

def bt_tinggi(x):
    if x <= 60:
        return 0
    elif x >= 90:
        return 1
    else:
        return (x - 60) / 30

def p_sedang(x):
    if x <= 100 or x >= 300:
        return 0
    elif x == 200:
        return 1
    elif x < 200:
        return (x - 100) / 100
    else:
        return (300 - x) / 100

def p_tinggi(x):
    if x <= 200:
        return 0
    elif x >= 300:
        return 1
    else:
        return (x - 200) / 100

def h_murah(x):
    if x <= 20000:
        return 1
    elif x >= 50000:
        return 0
    else:
        return (50000 - x) / 30000

def pr_sedang(x):
    if x <= 1000000 or x >= 4000000:
        return 0
    elif x == 2500000:
        return 1
    elif x < 2500000:
        return (x - 1000000) / 1500000
    else:
        return (4000000 - x) / 1500000

def pr_tinggi(x):
    if x <= 2500000:
        return 0
    elif x >= 4000000:
        return 1
    else:
        return (x - 2500000) / 1500000

barang = 80
permintaan = 255
harga = 25000
profit = 3500000

r1 = min(bt_tinggi(barang), p_tinggi(permintaan), h_murah(harga), pr_tinggi(profit))
r2 = min(bt_tinggi(barang), p_tinggi(permintaan), h_murah(harga), pr_sedang(profit))
r3 = min(bt_tinggi(barang), p_sedang(permintaan), h_murah(harga), pr_sedang(profit))
r4 = min(bt_sedang(barang), p_tinggi(permintaan), h_murah(harga), pr_sedang(profit))
r5 = min(bt_sedang(barang), p_tinggi(permintaan), h_murah(harga), pr_tinggi(profit))

stok_sedang = max(r2, r3, r4)
stok_banyak = max(r1, r5)

hasil = ((stok_sedang * 500) + (stok_banyak * 900)) / (stok_sedang + stok_banyak)

print("=== Studi Kasus 1: Toko Hewan ===")
print("Nilai stok sedang :", stok_sedang)
print("Nilai stok banyak :", stok_banyak)
print("Jumlah stok makanan =", hasil, "unit")