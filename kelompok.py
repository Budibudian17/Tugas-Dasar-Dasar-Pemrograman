import random


def undi_kelompok(daftar_nama, ukuran, seed):
    rng = random.Random(seed)
    salinan = daftar_nama.copy()
    rng.shuffle(salinan)
    hasil = []
    for i in range(0, len(salinan), ukuran):
        hasil.append(salinan[i:i + ukuran])
    return hasil


def cari_kelompok(daftar_kelompok, nama):
    for nomor, anggota in enumerate(daftar_kelompok, start=1):
        if nama in anggota:
            return nomor
    return 0


def pilih_ketua(anggota, seed):
    rng = random.Random(seed)
    return rng.choice(anggota)


def buat_nilai(anggota, seed):
    rng = random.Random(seed)
    hasil = []
    for nama in anggota:
        tugas = rng.randint(60, 100)
        uts = rng.randint(60, 100)
        uas = rng.randint(60, 100)
        hasil.append([nama, tugas, uts, uas])
    return hasil


if __name__ == "__main__":
    kelas = ["A", "B", "C", "D", "E", "F", "G"]
    k = undi_kelompok(kelas, 3, 123)
    print("Uji undi:", k)
    print("Uji cari:", cari_kelompok(k, "C"), cari_kelompok(k, "Z"))
    print("Uji ketua:", pilih_ketua(k[0], 123))
    print("Uji nilai:", buat_nilai(k[0], 123))
