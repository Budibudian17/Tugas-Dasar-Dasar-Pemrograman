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


# --- uji coba ---
if __name__ == "__main__":
    print("Uji 1:", konversi_huruf(hitung_akhir(76, 76, 76)))
    coba = float(input("Masukkan nilai baru untuk diuji: "))
    print("Uji 2:", konversi_huruf(coba))
