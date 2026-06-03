import json

def proses_biodata(nama, usia, jenis_kelamin):
    return {
        "Nama": nama,
        "Usia": usia,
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

def ambil_interest_code(skor):
    sorted_skor = sorted(skor.items(), key=lambda item: item[1], reverse=True)
    interest_code = "".join([item[0] for item in sorted_skor[:3]])
    return interest_code

def proses_riasec(nama, usia, jenis_kelamin, jawaban):
    biodata = proses_biodata(nama, usia, jenis_kelamin)
    questions = load_pertanyaan()
    skor = hitung_skor(jawaban, questions)
    interest_code = ambil_interest_code(skor)
    hasil = {
        "Biodata": biodata,
        "skor": skor,
        "interest_code": interest_code
    }
    return hasil

if __name__ == "__main__":
    nama = "Rinesa"
    usia = 17
    jenis_kelamin = "Perempuan"
    jawaban = [1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0]  # Sesuaikan dengan jumlah pertanyaan di JSON
    
    hasil = proses_riasec(nama, usia, jenis_kelamin, jawaban)
    print(json.dumps(hasil, indent=4))

