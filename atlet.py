import random

# daftar pertanyaan sepak bola
pertanyaan = [
    {
        "soal": "Siapa pemain dengan julukan 'La Pulga'?",
        "jawaban": "messi"
    },
    {
        "soal": "Negara mana yang memenangkan Piala Dunia 2018?",
        "jawaban": "prancis"
    },
    {
        "soal": "Klub mana yang bermarkas di Old Trafford?",
        "jawaban": "manchester united"
    },
    {
        "soal": "Siapa pemain yang dikenal dengan selebrasi 'Siuuu'?",
        "jawaban": "ronaldo"
    },
    {
        "soal": "Negara mana yang memiliki julukan 'Samba' dalam sepak bola?",
        "jawaban": "brasil"
    },
    {
        "soal": "Siapa pencetak gol terbanyak sepanjang sejarah Piala Dunia?",
        "jawaban": "klose"
    },
    {
        "soal": "Klub mana yang dijuluki 'The Blues' di Liga Inggris?",
        "jawaban": "chelsea"
    },
    {
        "soal": "Siapa kapten Argentina saat menjuarai Piala Dunia 2022?",
        "jawaban": "messi"
    },
    {
        "soal": "Negara mana yang pertama kali menjadi juara Piala Dunia (1930)?",
        "jawaban": "uruguay"
    },
    {
        "soal": "Siapa pemain legendaris Brasil yang dikenal dengan nama 'O Rei'?",
        "jawaban": "pele"
    }
]

def tebak_tebakan():
    print("=== TEBAK-TEBAKAN SEPAK BOLA ===\n")
    skor = 0

    # acak urutan pertanyaan
    random.shuffle(pertanyaan)

    for p in pertanyaan:
        print(p["soal"])
        jawaban = input("Jawabanmu: ").lower().strip()

        if jawaban == p["jawaban"]:
            print("✅ Benar!\n")
            skor += 1
        else:
            print(f"❌ Salah! Jawaban yang benar: {p['jawaban'].title()}\n")

    print("=== HASIL AKHIR ===")
    print(f"Skor kamu: {skor} dari {len(pertanyaan)}")

# jalankan game
tebak_tebakan()