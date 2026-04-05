# Studi Kasus 2 - Pelayanan Masyarakat

def cukup_memuaskan(x):
    if x <= 40 or x >= 80:
        return 0
    elif x == 60:
        return 1
    elif x < 60:
        return (x - 40) / 20
    else:
        return (80 - x) / 20

def memuaskan(x):
    if x <= 60:
        return 0
    elif x >= 80:
        return 1
    else:
        return (x - 60) / 20

info = 80
syarat = 60
petugas = 50
sarpras = 90

info_cukup = cukup_memuaskan(info)
info_puas = memuaskan(info)

syarat_cukup = cukup_memuaskan(syarat)
syarat_puas = memuaskan(syarat)

petugas_cukup = cukup_memuaskan(petugas)

sarpras_puas = memuaskan(sarpras)

r1 = min(info_cukup, syarat_cukup, petugas_cukup, sarpras_puas)
r2 = min(info_cukup, syarat_puas, petugas_cukup, sarpras_puas)
r3 = min(info_puas, syarat_puas, petugas_cukup, sarpras_puas)

puas = r1
sangat_puas = max(r2, r3)

hasil = ((puas * 75) + (sangat_puas * 90)) / (puas + sangat_puas)

print("=== Studi Kasus 2: Pelayanan Masyarakat ===")
print("Nilai memuaskan     :", puas)
print("Nilai sangat puas   :", sangat_puas)
print("Kepuasan pelayanan =", hasil)        