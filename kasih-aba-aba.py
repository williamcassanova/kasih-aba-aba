from time import sleep

# Fungsi untuk animasi ngetik
def type_text(line, letter_delay, animate):
    if animate:
        for char in line:
            print(char, end='', flush=True)
            sleep(letter_delay)
        print()
    else:
        print(line)

# Daftar lirik (4 elemen: line, letter_delay, line_delay, animate)
lyrics = [
    ("Aku mau cari jalan tengah", 0.06, 0, True),
    ("Buat kamu, apa yang nggak bisa?", 0.06, 0, True),
    ("Ajak kamu ke angkasa", 0.06, 0, True),
    ("Go to the moon, kita berdansa", 0.06, 0, True),
    ("Aku wish you best", 0.06, 1.8, False),
    ("Kamu yang the best", 0.06, 1.6, False),
    ("Kata mamaku", 0.06, 1.7, False),
    ("Masih muda", 0.06, 0.8, False),
    ("Banyak Waktu", 0.06, 1.5, False),
    ("KU MERASAKAN APA", 0.06, 0.6, True),
    ("YANG KAU RASAKAN", 0.06, 0.6, True),
    ("TANPA RAGU", 0.06, 1, False),
    ("KU BILANG", 0.06, 1, False),
    ("KAMU YANG PALING", 0.06, 0.7, False),
    ("PAHAM AKU", 0.06, 0.6, False)
]

# Jalankan animasi teks
for line, letter_delay, line_delay, animate in lyrics:
    type_text(line, letter_delay, animate)
    sleep(line_delay)

    # Tambah jeda baris di bagian tertentu
    if "Go to the moon, kita berdansa" in line:
        print("\n" * 2)
    if "Banyak Waktu" in line:
        print("\n" * 2)