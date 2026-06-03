import json
from datetime import datetime

def proses_biodata(nama, usia, jenis_kelamin):
    return {
        "nama": nama,
        "usia": usia,
        "jenis kelamin": jenis_kelamin
    }

def load_pertanyaan():
    with open(r'H:\sem 2\PROJECT SDA\pertanyaan.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def hitung_skor(jawaban, questions):
    skor = {"R": 0, "I": 0, "A": 0, "S": 0, "E": 0, "C": 0}
    for i, answer in enumerate(jawaban):
        if answer == 1:
            kategori = questions[i]["category"]
            skor[kategori] += 1
    return skor

with open(r'H:\sem 2\PROJECT SDA\RIASEC.json', 'r', encoding='utf-8') as f:
    data_rekomendasi = json.load(f)

def decision_tree_from_scores(skor):
    R, I, A, S, E, C = skor["R"], skor["I"], skor["A"], skor["S"], skor["E"], skor["C"]

    def max_kategori(kategori_list, exclude=[]):
        filtered = {k: skor[k] for k in kategori_list if k not in exclude}
        return max(filtered, key=filtered.get)

    if R >= max(I, A, S, E, C):
        kode_1 = "R"
        kode_2 = max_kategori(["I", "A", "S", "E", "C"])
        kode_3 = max_kategori(["I", "A", "S", "E", "C"], exclude=[kode_2])
    elif I >= max(R, A, S, E, C):
        kode_1 = "I"
        kode_2 = max_kategori(["R", "A", "S", "E", "C"])
        kode_3 = max_kategori(["R", "A", "S", "E", "C"], exclude=[kode_2])
    elif A >= max(R, I, S, E, C):
        kode_1 = "A"
        kode_2 = max_kategori(["R", "I", "S", "E", "C"])
        kode_3 = max_kategori(["R", "I", "S", "E", "C"], exclude=[kode_2])
    elif S >= max(R, I, A, E, C):
        kode_1 = "S"
        kode_2 = max_kategori(["R", "I", "A", "E", "C"])
        kode_3 = max_kategori(["R", "I", "A", "E", "C"], exclude=[kode_2])
    elif E >= max(R, I, A, S, C):
        kode_1 = "E"
        kode_2 = max_kategori(["R", "I", "A", "S", "C"])
        kode_3 = max_kategori(["R", "I", "A", "S", "C"], exclude=[kode_2])
    else:
        kode_1 = "C"
        kode_2 = max_kategori(["R", "I", "A", "S", "E"])
        kode_3 = max_kategori(["R", "I", "A", "S", "E"], exclude=[kode_2])

    return kode_1 + kode_2 + kode_3

def get_rekomendasi(interest_code):
    data = data_rekomendasi.get(interest_code.upper(), {})
    return data.get("jurusan", []), data.get("karier", [])

def simpan_hasil(biodata, skor, interest_code, rekomendasi):
    hasil = {
        "nama": biodata.get("nama", "Pengguna"),
        "usia": biodata.get("usia", None),
        "jenis kelamin": biodata.get("jenis kelamin", "Tidak diketahui"),
        "skor": skor,
        "interest_code": interest_code,
        "jurusan": rekomendasi[0],
        "karier": rekomendasi[1],
        "pesan": f"Halo {biodata.get('nama', 'Pengguna')}, hasil kamu adalah {interest_code}.",
        "timestamp": datetime.now().isoformat()
    }

    try:
        with open("hasil_user.json", "w", encoding="utf-8") as f:
            json.dump(hasil, f, indent=4, ensure_ascii=False)
        print("Hasil berhasil disimpan ke hasil_user.json")
    except Exception as e:
        print(f"Gagal menyimpan hasil: {e}")

def export_txt(nama_file="hasil_user.txt"):
    try:
        with open("hasil_user.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        with open(nama_file, "w", encoding="utf-8") as txt:
            txt.write(f"Nama: {data['nama']}\n")
            txt.write(f"Usia: {data['usia']}\n")
            txt.write(f"Jenis Kelamin: {data['jenis kelamin']}\n")
            txt.write(f"Interest Code: {data['interest_code']}\n")
            txt.write("Skor:\n")
            for k, v in data['skor'].items():
                txt.write(f"  {k}: {v}\n")
            txt.write("\nRekomendasi Jurusan:\n")
            for jurusan in data['jurusan']:
                txt.write(f"- {jurusan}\n")
            txt.write("\nRekomendasi Karier:\n")
            for karier in data['karier']:
                txt.write(f"- {karier}\n")
            txt.write(f"\nPesan: {data['pesan']}\n")
            txt.write(f"Waktu: {data['timestamp']}\n")
        print(f"File teks berhasil dibuat: {nama_file}")
    except Exception as e:
        print(f"Gagal export ke teks: {e}")


if __name__ == "__main__":
    biodata = proses_biodata("Rinesa", 20, "Perempuan")
    jawaban = [1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0,
               1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0]

    questions = load_pertanyaan()
    skor = hitung_skor(jawaban, questions)
    interest_code = decision_tree_from_scores(skor)
    rekomendasi = get_rekomendasi(interest_code)

    simpan_hasil(biodata, skor, interest_code, rekomendasi)
    export_txt()

    print(f"Hasil RIASEC untuk {biodata['nama']}: {interest_code}")
    print("Rekomendasi Jurusan:", rekomendasi[0])
    print("Rekomendasi Karier:", rekomendasi[1])