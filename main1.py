import json
import datetime
import os
from customtkinter import CTkFont
from customtkinter import CTk, CTkFrame, CTkLabel, CTkButton
################################################################################
## COLOR CODES VARIABLE
################################################################################

class colors:
    def __init__(self):
        self.main_color = "#09E8AD"
        self.hover_main_color = "#0BA47C"
        self.background_dark = "#181818"
        self.surface_dark = "#2B2B2B"
        self.text_color_dark = "#ffffff"
        self.text_button_dark = "#1F1F1F"

        self.danger_button = "#B50404"
        self.hover_danger_button = "#6B0303"

        self.success_button = "#13B507"
        self.hover_success_button = "#0B6B04"

        
        self.surface_light = "#d1d1d1"
        self.background_light = "#ffffff"
        self.text_color_light = "#1e1e1e"

class font:
    def __init__(self):
        self.logo = CTkFont(family="Eras ITC",size=41, weight="normal")
        self.heading1 = CTkFont(family="Poppins",size=30,weight="bold")
        self.paragraf = CTkFont(family="Poppins",size=20,weight="bold")

########################################################################
## Method 
########################################################################


def Geometri(window):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    width = int(screen_width)
    height = int(screen_height)

    x = int((screen_width - width) / 2)
    y = int((screen_height - height) / 2)

    window.title("RIASEC App")
    window.geometry(f"{width}x{height}+{x}+{y}")

def load_pertanyaan():
    current_dir = os.path.dirname(__file__)
    path = os.path.abspath(os.path.join(current_dir, 'question.json'))
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def decision_tree_from_scores(skor):
    tree = build_decision_tree()
    return traverse_tree(skor, tree)

def build_decision_tree():
    class TreeNode:
        def __init__(self, kategori=None):
            self.kategori = kategori
            self.children = {}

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

def get_rekomendasi(interest_code):
    if not os.path.exists("RIASEC.json"):
        return [], []
    with open("RIASEC.json", "r", encoding="utf-8") as f:
        data_rekomendasi = json.load(f)
    data = data_rekomendasi.get(interest_code.upper(), {})
    return data.get("jurusan", []), data.get("karier", [])

def simpan_hasil(biodata, skor, interest_code, rekomendasi):
    hasil = {
        "nama": biodata.get("nama", "Pengguna"),
        "usia": biodata.get("usia", None),
        "jenis kelamin": biodata.get("jenis kelamin", "Tidak diketahui"),
        "scores": skor,
        "interest_code": interest_code,
        "rekomendasi": {
            "jurusan": rekomendasi[0],
            "karier": rekomendasi[1]
        },
        "timestamp": datetime.now().isoformat()
    }
    if os.path.exists("hasil_riasec.json"):
        os.remove("hasil_riasec.json")
    with open("hasil_riasec.json", "w", encoding="utf-8") as f:
        json.dump(hasil, f, indent=4, ensure_ascii=False)

def export_txt(nama_file="hasil_user.txt"):
    try:
        with open("hasil_riasec.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        with open(nama_file, "w", encoding="utf-8") as txt:
            txt.write(f"Nama: {data['nama']}\n")
            txt.write(f"Usia: {data['usia']}\n")
            txt.write(f"Jenis Kelamin: {data['jenis kelamin']}\n")
            txt.write(f"Interest Code: {data['interest_code']}\n")
            txt.write("Skor:\n")
            for k, v in data['scores'].items():
                txt.write(f"  {k}: {v}\n")
            txt.write("\nRekomendasi Jurusan:\n")
            for jurusan in data['rekomendasi']['jurusan']:
                txt.write(f"- {jurusan}\n")
            txt.write("\nRekomendasi Karier:\n")
            for karier in data['rekomendasi']['karier']:
                txt.write(f"- {karier}\n")
            txt.write(f"\nWaktu: {data['timestamp']}\n")
        print(f"File teks berhasil dibuat: {nama_file}")
    except Exception as e:
        print(f"Gagal export ke teks: {e}")

########################################################################
## GUI Class
########################################################################


class tampilan_awal:
    def __init__(self, master):
        self.window = master
        Geometri(self.window)
        # Frame utama
        self.main_frame = CTkFrame(
            master=self.window,
            bg_color=colors().background_dark,
            fg_color=colors().background_dark,
        )
        self.main_frame.pack(fill="both", expand=True)

        # Navbar di atas
        self.navbar_frame = CTkFrame(
            master=self.main_frame,
            height=78,
            fg_color=colors().surface_dark
        )
        self.navbar_frame.pack(fill="x", side="top", anchor="n", pady=0)

        self.text_RIASEC = CTkLabel(
            master=self.navbar_frame,
            text="RIASEC",
            text_color=colors().text_color_dark,
            font=CTkFont(family="Eras Bold ITC", size=41, weight="normal"),
            width=10, height=50
        )
        self.text_RIASEC.place(relx=.1, rely=.175)

        # Kontainer layout grid untuk konten utama
        self.layout_grid = CTkFrame(
            master=self.main_frame,
            fg_color=colors().background_dark
        )
        self.layout_grid.pack(fill="both", expand=True, padx=120, pady=0)

        # Konfigurasi 12 kolom dengan jarak 20px (gunakan uniform weight supaya responsif)
        for col in range(12):
            self.layout_grid.grid_columnconfigure(col, weight=1, uniform="col", pad=20, minsize=40)
            self.layout_grid.grid_rowconfigure(0, weight=1)

        # for col in range(12):
        #     color = "#ddd" if col % 2 == 0 else "#aaa"  # selang seling terang dan gelap
        #     dummy = CTkFrame(
        #         master=self.layout_grid,
        #         fg_color= color,  # warna unik tiap kolom
        #         height=50,
        #     )
        #     dummy.grid(row=0, column=col, padx=10, pady=10, sticky="nsew")

        # Tambahkan ini setelah konfigurasi 12 kolom di __init__:

        self.main_content = CTkFrame(
            master=self.layout_grid,
            fg_color=colors().background_dark,
        )
        self.main_content.grid(
            row=0, column=0, columnspan=5,  # Mulai dari kolom ke-4, span 5 kolom
            padx=0, pady=83,
            sticky = "n",
        )

        self.right_content = CTkFrame(
            master=self.layout_grid,
            fg_color=colors().background_dark,
        )
        self.right_content.grid(
            row=0, column=5, columnspan=6,  # Mulai dari kolom ke-4, span 5 kolom
            padx=0, pady=83,
            sticky = "n",
        )
        # for col in range(12):
        #     color = "#ddd" if col % 2 == 0 else "#aaa"  # selang seling terang dan gelap
        #     dummy = CTkFrame(
        #         master=self.right_content,
        #         fg_color= color,  # warna unik tiap kolom
        #         width=15,
        #     )
        #     dummy.grid(row=0, rowspan=3,column=col, padx=5, pady=10, sticky="ns")


        CTkFrame(self.right_content, fg_color="#4A90E2", width = 140, height=80).grid(row=0, column=0, columnspan=4, padx = 20, pady=20)
        CTkFrame(self.right_content, fg_color="#50E3C2", width = 140, height=80).grid(row=0, column=4, columnspan=4, padx = 20, pady=20)
        CTkFrame(self.right_content, fg_color="#F5A623", width = 140, height=80).grid(row=0, column=8, columnspan=4, padx = 20, pady=20)
        CTkFrame(self.right_content, fg_color="#7ED321", width = 140, height=80).grid(row=1, column=0, columnspan=4, padx = 20, pady=20)
        CTkFrame(self.right_content, fg_color="#D0021B", width = 140, height=80).grid(row=1, column=4, columnspan=4, padx = 20, pady=20)
        CTkFrame(self.right_content, fg_color="#9B9B9B", width = 140, height=80).grid(row=1, column=8, columnspan=4, padx = 20, pady=20)

        # Setiap huruf RIASEC dengan warna berbeda
        label_r = CTkLabel(master=self.right_content, text="R", text_color="#4A90E2", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        label_r.grid(row=2, column=0, padx=5, pady=5)
        # Setiap huruf RIASEC dengan warna berbeda
        label_i = CTkLabel(master=self.right_content, text="I", text_color="#50E3C2", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        label_i.grid(row=3, column=0, padx=5, pady=5)
        # Setiap huruf RIASEC dengan warna berbeda
        label_a = CTkLabel(master=self.right_content, text="A", text_color="#F5A623", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        label_a.grid(row=4, column=0, padx=5, pady=5)
        # Setiap huruf RIASEC dengan warna berbeda
        label_s = CTkLabel(master=self.right_content, text="S", text_color="#7ED321", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        label_s.grid(row=5, column=0, padx=5, pady=5)
        # Setiap huruf RIASEC dengan warna berbeda
        label_e = CTkLabel(master=self.right_content, text="E", text_color="#D0021B", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        label_e.grid(row=6, column=0, padx=5, pady=5)
        # Setiap huruf RIASEC dengan warna berbeda
        label_c = CTkLabel(master=self.right_content, text="C", text_color="#9B9B9B", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        label_c.grid(row=7, column=0, padx=5, pady=5)


        # Setiap huruf RIASEC dengan warna berbeda
        h_r = CTkLabel(master=self.right_content, text="ealistic", text_color="#4A90E2",justify="left", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal"))
        h_r.grid(row=2, column=1, padx=0, pady=5, sticky="w")
        # Setiap huruf RIASEC dengan warna berbeda
        h_i = CTkLabel(master=self.right_content, text="nvestigative", text_color="#50E3C2", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        h_i.grid(row=3, column=1, padx=0, pady=5, sticky="w")
        # Setiap huruf RIASEC dengan warna berbeda
        h_a = CTkLabel(master=self.right_content, text="rtistic", text_color="#F5A623", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        h_a.grid(row=4, column=1, padx=0, pady=5, sticky="w")
        # Setiap huruf RIASEC dengan warna berbeda
        h_s = CTkLabel(master=self.right_content, text="ocial", text_color="#7ED321", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        h_s.grid(row=5, column=1, padx=0, pady=5, sticky="w")
        # Setiap huruf RIASEC dengan warna berbeda
        h_e= CTkLabel(master=self.right_content, text="ntreprening", text_color="#D0021B", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        h_e.grid(row=6, column=1, padx=0, pady=5, sticky="w")
        # Setiap huruf RIASEC dengan warna berbeda
        h_c = CTkLabel(master=self.right_content, text="onventional", text_color="#9B9B9B", font=CTkFont(family="Franklin Gothic Demi", size=21, weight="normal",))
        h_c.grid(row=7, column=1, padx=0, pady=5,sticky="w")


        CTkLabel(self.main_content, text="Selamat Datang di Tes Kecocokan Kerja RIASEC!", justify="left", font=CTkFont(family="Franklin Gothic Demi", size=41, weight="normal",), wraplength=407, text_color=colors().text_color_dark).pack(padx=0, pady=10, anchor="w")
        CTkLabel(self.main_content, text="Tes RIASEC (Realistic, Investigative, Artistic, Social, Enterprising, Conventional) membantu Anda memahami tipe pekerjaan yang cocok berdasarkan minat dan bakat alami Anda.", justify="left", font=CTkFont(family="Franklin Gothic Book", size=15, weight="normal"), wraplength=407, text_color=colors().text_color_dark).pack(padx=0, pady=5)
        CTkButton(master=self.main_content,fg_color=colors().main_color,
                            hover_color=colors().hover_main_color,
                            font=CTkFont(family="Franklin Gothic Demi", size=20),
                            text="Mulai Test Sekarang",
                            command=self.go_to_pertanyaan,
                            text_color=colors().text_button_dark,
                            ).pack(
                                expand="True", fill = "x",
                                pady=20,
            ipadx=50, ipady=20,
        )
        CTkLabel(self.main_content, text="Ayo, mulai petualangan kariermu di sini! 🚀", justify="left", font=CTkFont(family="Franklin Gothic Demi", size=18, weight="normal"), wraplength=407, text_color=colors().text_color_dark).pack(padx=0, pady=35, anchor="w")

    def go_to_pertanyaan(self):
        for widget in self.window.winfo_children():
            widget.destroy()
        tampilan_pertanyaan(self.window, selesai_callback=self.go_to_selesai)

    def go_to_selesai(self):
        for widget in self.window.winfo_children():
            widget.destroy()
        tampilan_selesai(self.window)


class tampilan_pertanyaan:  
    def __init__(self, master, selesai_callback=None):
        self.window = master    
        self.selesai_callback = selesai_callback
        self.index_pertanyaan = 0
        self.pertanyaan_list = load_pertanyaan()
        self.skor = {"R": 0, "I": 0, "A": 0, "S": 0, "E": 0, "C": 0}

        Geometri(self.window)
        # Frame utama
        self.main_frame = CTkFrame(
            master=self.window,
            bg_color=colors().background_dark,
            fg_color=colors().background_dark,
        )
        self.main_frame.pack(fill="both", expand=True)

        # Navbar di atas
        self.navbar_frame = CTkFrame(
            master=self.main_frame,
            height=78,
            fg_color=colors().surface_dark
        )
        self.navbar_frame.pack(fill="x", side="top", anchor="n", pady=0)

        self.text_RIASEC = CTkLabel(
            master=self.navbar_frame,
            text="RIASEC",
            text_color=colors().text_color_dark,
            font=CTkFont(family="Eras Bold ITC", size=41, weight="normal"),
            width=10, height=50
        )
        self.text_RIASEC.place(relx=.1, rely=.175)

        # Kontainer layout grid untuk konten utama
        self.layout_grid = CTkFrame(
            master=self.main_frame,
            fg_color=colors().background_dark
        )
        self.layout_grid.pack(fill="both", expand=True, padx=120, pady=0)

        # Konfigurasi 12 kolom dengan jarak 20px (gunakan uniform weight supaya responsif)
        for col in range(12):
            self.layout_grid.grid_columnconfigure(col, weight=1, uniform="col", pad=20, minsize=40)
            self.layout_grid.grid_rowconfigure(0, weight=1)
            self.layout_grid.grid_rowconfigure(1, weight=1)


        # Tambahkan ini setelah konfigurasi 12 kolom di __init__:





        self.main_content = CTkFrame(
            master=self.layout_grid,
            fg_color=colors().background_light,
            width= 919,
            height=261,
            corner_radius=30,
        )
        self.main_content.grid(
            row=0, column=1, columnspan=10,  # Mulai dari kolom ke-4, span 5 kolom
            padx=0, pady=53,
            sticky = "nsew",
        )

        for col in range(10):
            self.main_content.grid_columnconfigure(col, weight=1, uniform="col", pad=20, minsize=40)
            self.main_content.grid_rowconfigure(0, weight=1)



        # Label untuk "Soal ke -"
        self.label_soal_ke = CTkLabel(
            master=self.main_content,
            text=f"Soal ke - {self.index_pertanyaan + 1}",
            font=CTkFont(family="Franklin Gothic Demi", size=20),
            text_color=colors().text_color_light
        )
        self.label_soal_ke.pack(pady=(20, 10), anchor="center")

        # Label untuk isi pertanyaan (tengah secara horizontal & wrap)
        self.label_pertanyaan = CTkLabel(
            master=self.main_content,
            text=self.pertanyaan_list[self.index_pertanyaan]["question"],
            font=CTkFont(family="Franklin Gothic Demi", size=42),
            wraplength=700,
            justify="center",
            text_color=colors().text_color_light
        )
        self.label_pertanyaan.pack(pady=(50, 20), anchor="center")

        
        
        
        self.no_button = CTkButton(master=self.layout_grid,fg_color=colors().danger_button,
                            hover_color=colors().hover_danger_button,
                            width=426, height=102,
                            font=CTkFont(family="Franklin Gothic Demi", size=40),
                            text="Tidak",
                            command=lambda: self.jawab(0)
                            )
        self.no_button.grid(
            row=1, column=1, columnspan=5,  # Mulai dari kolom ke-4, span 5 kolom
            padx=0, pady=0,
            sticky = "n",
        )
        self.yes_button = CTkButton(master=self.layout_grid,fg_color=colors().success_button,
                            hover_color=colors().hover_success_button,
                            width=426, height=102,
                            font=CTkFont(family="Franklin Gothic Demi", size=40),
                            text="Ya",
                            text_color=colors().text_button_dark,
                            command=lambda: self.jawab(1),
                            )
        self.yes_button.grid(
            row=1, column=6, columnspan=5,  # Mulai dari kolom ke-4, span 5 kolom
            padx=0, pady=-0,
            sticky = "n",
        )

    # def tampilkan_pertanyaan_berikutnya(self):
    #     self.index_pertanyaan += 1
    #     if self.index_pertanyaan < len(self.pertanyaan_list):
    #         self.label_soal_ke.configure(text=f"Soal ke - {self.index_pertanyaan + 1}")
    #         self.label_pertanyaan.configure(text=self.pertanyaan_list[self.index_pertanyaan]["question"])
    #     else:
    #         self.label_pertanyaan.configure(text="Selesai! Terima kasih sudah mengisi tes.")
    #         self.label_soal_ke.configure(text="")  # Kosongkan penomoran jika selesai
    
    def jawab(self, nilai):
        if self.index_pertanyaan < len(self.pertanyaan_list):
            current_question = self.pertanyaan_list[self.index_pertanyaan]
            kategori = current_question["category"]

            # Tambah skor hanya jika Ya
            self.skor[kategori] += nilai

            self.index_pertanyaan += 1

            if self.index_pertanyaan < len(self.pertanyaan_list):
                self.label_soal_ke.configure(text=f"Soal ke - {self.index_pertanyaan + 1}")
                self.label_pertanyaan.configure(
                    text=self.pertanyaan_list[self.index_pertanyaan]["question"]
                )
            else:
                self.tampilkan_hasil()

    def tampilkan_hasil(self):
        # Cetak hasil skor
        print("Hasil Skor RIASEC:")
        for kategori, nilai in self.skor.items():
            print(f"{kategori}: {nilai}")

        sorted_skor = sorted(self.skor.items(), key=lambda item: item[1], reverse=True)
        interest_code = "".join([item[0] for item in sorted_skor[:3]])
        print(f"Interest Code: {interest_code}")

        # Ambil rekomendasi
        jurusan, karier = get_rekomendasi(interest_code)

        # Buat dan simpan hasil ke file hasil_riasec.json
        hasil = {
            "scores": self.skor,
            "interest_code": interest_code,
            "rekomendasi": {
                "jurusan": jurusan,
                "karier": karier
            },
            "timestamp": datetime.datetime.now().isoformat()
        }

        if os.path.exists("hasil_riasec.json"):
            os.remove("hasil_riasec.json")

        with open("hasil_riasec.json", "w", encoding="utf-8") as f:
            json.dump(hasil, f, indent=4, ensure_ascii=False)

        # Panggil tampilan selesai
        if self.selesai_callback:
            for widget in self.window.winfo_children():
                widget.destroy()
            self.selesai_callback()


class tampilan_selesai:
    def __init__(self, master):
        self.window = master    

        Geometri(self.window)
        
        # Frame utama
        self.main_frame = CTkFrame(
            master=self.window,
            bg_color=colors().background_dark,
            fg_color=colors().background_dark,
        )
        self.main_frame.pack(fill="both", expand=True)

        # Navbar di atas
        self.navbar_frame = CTkFrame(
            master=self.main_frame,
            height=78,
            fg_color=colors().surface_dark
        )
        self.navbar_frame.pack(fill="x", side="top", anchor="n", pady=0)

        self.text_RIASEC = CTkLabel(
            master=self.navbar_frame,
            text="RIASEC",
            text_color=colors().text_color_dark,
            font=CTkFont(family="Eras Bold ITC", size=41, weight="normal"),
            width=10, height=50
        )
        self.text_RIASEC.place(relx=.1, rely=.175)

        # Kontainer layout grid untuk konten utama
        self.layout_grid = CTkFrame(
            master=self.main_frame,
            fg_color=colors().background_dark
        )
        self.layout_grid.pack(fill="both", expand=True, padx=120, pady=0)

        # Konfigurasi 12 kolom dengan jarak 20px (gunakan uniform weight supaya responsif)
        for col in range(12):
            self.layout_grid.grid_columnconfigure(col, weight=1, uniform="col", pad=20, minsize=40)
            self.layout_grid.grid_rowconfigure(0, weight=1)
            self.layout_grid.grid_rowconfigure(1, weight=1)


        # Tambahkan ini setelah konfigurasi 12 kolom di __init__:





        self.main_content = CTkFrame(
            master=self.layout_grid,
            fg_color=colors().background_light,
            width= 919,
            height=261,
            corner_radius=30,
        )
        self.main_content.grid(
            row=0, column=1, columnspan=10,  # Mulai dari kolom ke-4, span 5 kolom
            padx=0, pady=53,
            sticky = "nsew",
        )

        for col in range(10):
            self.main_content.grid_columnconfigure(col, weight=1, uniform="col", pad=20, minsize=40)
            self.main_content.grid_rowconfigure(0, weight=1)



        # Label untuk "Soal ke -"
        # Label untuk isi pertanyaan (tengah secara horizontal & wrap)
        self.label_selesai = CTkLabel(
            master=self.main_content,
            text="Selesai! Terima kasih sudah mengisi tes.",
            font=CTkFont(family="Franklin Gothic Demi", size=42),
            wraplength=700,
            justify="center",
            text_color=colors().text_color_light
        )
        self.label_selesai.pack(pady=(50, 20), anchor="center", expand="y")

        self.done_button = CTkButton(master=self.layout_grid,fg_color=colors().main_color,
                            hover_color=colors().hover_main_color,
                            width=426, height=82,
                            font=CTkFont(family="Franklin Gothic Demi", size=40),
                            text="Lihat Hasil",
                            text_color=colors().text_button_dark,
                            command=self.go_to_hasil
                            )
        self.done_button.grid(
            row=1, column=1, columnspan=10,  # Mulai dari kolom ke-4, span 5 kolom
            padx=0, pady=0,
            sticky = "new",
            
        )
    
    def go_to_hasil(self):
        for w in self.window.winfo_children():
            w.destroy()
        tampilan_hasil(self.window)

class tampilan_hasil:
    def __init__(self, master):
        self.window = master
        Geometri(self.window)

        with open("hasil_riasec.json", "r", encoding="utf-8") as f:
            hasil = json.load(f)

        scores = hasil["scores"]
        kode = hasil["interest_code"]
        jurusan = hasil["rekomendasi"]["jurusan"]
        karier = hasil["rekomendasi"]["karier"]

        main_frame = CTkFrame(master=self.window, bg_color="#1e1e1e", fg_color="#1e1e1e")
        main_frame.pack(fill="both", expand=True)

        CTkLabel(main_frame, text="Hasil Tes RIASEC", font=CTkFont(size=30, weight="bold"), text_color=colors().text_color_dark).pack(pady=20)

        for kategori, nilai in sorted(scores.items(), key=lambda i: i[1], reverse=True):
            CTkLabel(main_frame, text=f"{kategori}: {nilai}", font=CTkFont(size=20), text_color=colors().text_color_dark).pack(anchor="w", padx=50)

        CTkLabel(main_frame, text=f"Interest Code: {kode}", font=CTkFont(size=24, weight="bold"), text_color=colors().main_color).pack(pady=20)

        CTkLabel(main_frame, text="Rekomendasi Jurusan:", font=CTkFont(size=20, weight="bold"), text_color=colors().text_color_dark).pack(anchor="w", padx=50, pady=(10,0))
        for j in jurusan:
            CTkLabel(main_frame, text=f"- {j}", font=CTkFont(size=18), text_color=colors().text_color_dark).pack(anchor="w", padx=70)

        CTkLabel(main_frame, text="Rekomendasi Karier:", font=CTkFont(size=20, weight="bold"), text_color=colors().text_color_dark).pack(anchor="w", padx=50, pady=(10,0))
        for k in karier:
            CTkLabel(main_frame, text=f"- {k}", font=CTkFont(size=18), text_color=colors().text_color_dark).pack(anchor="w", padx=70)


if __name__ == "__main__":
    window = CTk()
    window.resizable(True, True)
    gui = tampilan_awal(window)
    window.mainloop()
