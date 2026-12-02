def hitung_akhir(tugas, uts, uas):
    return tugas * 0.3 + uts * 0.3 + uas * 0.4


def konversi_huruf(nilai):
    if nilai >= 80:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 60:
        return "C"
    elif nilai >= 50:
        return "D"
    return "E"


if __name__ == "__main__":
    # kode uji: hanya jalan saat file ini dijalankan langsung
    print("Uji 1:", konversi_huruf(hitung_akhir(80, 80, 80)))   # A
    print("Uji 2:", konversi_huruf(hitung_akhir(60, 60, 60)))   # C
    print("Uji 3:", konversi_huruf(hitung_akhir(40, 40, 40)))   # E
