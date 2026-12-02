import datetime

MULAI_PRESENTASI = datetime.date(2026, 12, 14)  # hari Senin
NAMA_HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]


def tanggal_presentasi(B):
    return MULAI_PRESENTASI + datetime.timedelta(days=B % 5)


def nama_hari(tanggal):
    return NAMA_HARI[tanggal.weekday()]


def sisa_hari(tanggal):
    return (tanggal - datetime.date.today()).days


if __name__ == "__main__":
    t = tanggal_presentasi(7)
    print("Uji tanggal:", t)            # 2026-12-16
    print("Uji hari:", nama_hari(t))    # Rabu
    print("Uji sisa hari:", sisa_hari(t))
