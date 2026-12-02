import math
import kelompok
import jadwal
import rekap

# ===== Isi dengan data Anda =====
NIM = "0110226030"
NAMA_PANGGILAN = "Hilmi"
# ================================
A = int(NIM[-1]) if NIM[-1] != "0" else 10
B = int(NIM[-2:]) if int(NIM[-2:]) >= 10 else int(NIM[-2:]) + 10
SEED = int(NIM)
UKURAN = A % 3 + 3
KELAS = [NAMA_PANGGILAN, "Naufal Rizky", "Syifa Zahra", "Raka Mahendra",
         "Nadia Putri", "Fikri Ramadhan", "Keyla Anindya", "Daffa Pratama",
         "Zahra Aulia", "Farhan Akbar", "Tiara Safitri", "Rafi Alfarizi"]


def menu():
    print("\n=== ASISTEN PROYEK KELOMPOK ===")
    print("1. Undi kelompok")
    print("2. Jadwal presentasi")
    print("3. Rekap nilai kelompok saya")
    print("0. Keluar")
    return input("Pilih: ")


def main():
    semua = kelompok.undi_kelompok(KELAS, UKURAN, SEED)
    nomor = kelompok.cari_kelompok(semua, NAMA_PANGGILAN)
    anggota = semua[nomor - 1]
    while True:
        pilihan = menu()
        if pilihan == "1":
            print("Ukuran kelompok:", UKURAN)
            print("Jumlah kelompok:", math.ceil(len(KELAS) / UKURAN))
            for i, k in enumerate(semua, start=1):
                print("Kelompok", i, ":", ", ".join(k))
            print("Ketua kelompok Anda:", kelompok.pilih_ketua(anggota, SEED))
        elif pilihan == "2":
            tgl = jadwal.tanggal_presentasi(B)
            print("Kelompok nomor:", nomor)
            print("Hari:", jadwal.nama_hari(tgl))
            print("Tanggal:", tgl)
            print("Sisa hari:", jadwal.sisa_hari(tgl))
        elif pilihan == "3":
            data = kelompok.buat_nilai(anggota, SEED)
            lengkap = rekap.lengkapi(data)
            print(rekap.tabel(lengkap))
            for kunci, nilai_ in rekap.ringkasan(lengkap).items():
                print(kunci + ":", nilai_)
        elif pilihan == "0":
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak dikenal")


if __name__ == "__main__":
    main()
