import json
from datetime import datetime


# --- Struktur Data Tree ---
class TreeNode:
    def __init__(self, kategori=None):
        self.kategori = kategori
        self.children = {}

# membangun pohon 3 level:
#Level 1: huruf pertama dari RIASEC
#Level 2: huruf kedua yang berbeda dari yang pertama
#Level 3: huruf ketiga yang berbeda dari dua sebelumnya
def build_decision_tree():
    root = TreeNode()
    for k1 in "RIASEC":
        node1 = TreeNode(k1)
        root.children[k1] = node1
        for k2 in "RIASEC":
            if k2 != k1:
                node2 = TreeNode(k2)
                node1.children[k2] = node2
                for k3 in "RIASEC":
                    if k3 != k1 and k3 != k2:
                        node3 = TreeNode(k3)
                        node2.children[k3] = node3
    return root

#Ini mengambil 3 skor tertinggi dari kategori RIASEC 
# dan menelusuri pohon untuk membentuk kombinasi interest code seperti "IRS" atau "SEC".
def traverse_tree(skor, tree_root):
    sorted_keys = sorted(skor, key=skor.get, reverse=True)
    kode = ""
    node = tree_root

    for k in sorted_keys:
        if k in node.children:
            kode += k
            node = node.children[k]
        if len(kode) == 3:
            break
    return kode

# --- Fungsi Umum ---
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
    tree = build_decision_tree()
    return traverse_tree(skor, tree)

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


# --- MAIN PROGRAM ---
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