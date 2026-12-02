import statistics
import nilai


def lengkapi(data):
    hasil = []
    for nama, tugas, uts, uas in data:
        akhir = round(nilai.hitung_akhir(tugas, uts, uas), 2)
        huruf = nilai.konversi_huruf(akhir)
        hasil.append([nama, tugas, uts, uas, akhir, huruf])
    return hasil


def ringkasan(data_lengkap):
    kolom = [baris[4] for baris in data_lengkap]
    return {
        "rata-rata": round(statistics.mean(kolom), 2),
        "median": round(statistics.median(kolom), 2),
        "tertinggi": max(kolom),
        "terendah": min(kolom),
    }


def tabel(data_lengkap):
    headers = ["Nama", "Tugas", "UTS", "UAS", "Akhir", "Huruf"]
    baris = [headers] + [[str(nilai) for nilai in data] for data in data_lengkap]
    lebar = [max(len(baris[i][kolom]) for i in range(len(baris)))
             for kolom in range(len(headers))]
    batas = "+" + "+".join("-" * (ukuran + 2) for ukuran in lebar) + "+"

    def format_baris(data):
        return "| " + " | ".join(
            isi.ljust(lebar[kolom]) for kolom, isi in enumerate(data)
        ) + " |"

    return "\n".join([batas, format_baris(headers), batas]
                     + [format_baris(data) for data in baris[1:]]
                     + [batas])
