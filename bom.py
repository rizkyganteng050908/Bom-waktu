import time
import os
import winsound

def clear():
    os.system('cls')

def kedip(teks, jumlah=6, delay=0.2):
    for _ in range(jumlah):
        clear()
        time.sleep(delay)
        print(teks)
        winsound.Beep(2000, 100)
        time.sleep(delay)

def boom_waktu(detik):
    while detik > 0:
        clear()
        print("💣 BOOM AKAN MELEDAK DALAM:")
        print(f"\n⏳ {detik} DETIK")
        winsound.Beep(1000, 300)
        time.sleep(1)
        detik -= 1

    # Efek berkedip sebelum boom
    kedip("⚠️  WARNING !!! ⚠️", 8, 0.15)

    clear()
    print("""
██████╗  ██████╗  ██████╗ ███╗   ███╗
██╔══██╗██╔═══██╗██╔═══██╗████╗ ████║
██████╔╝██║   ██║██║   ██║██╔████╔██║
██╔══██╗██║   ██║██║   ██║██║╚██╔╝██║
██████╔╝╚██████╔╝╚██████╔╝██║ ╚═╝ ██║
╚═════╝  ╚═════╝  ╚═════╝ ╚═╝     ╚═╝
💥💥💥 BOOOOOMMMM !!! 💥💥💥
""")

    # Suara ledakan dramatis
    winsound.Beep(500, 800)
    winsound.Beep(300, 1200)

# Program utama
try:
    waktu = int(input("Masukkan waktu hitung mundur (detik): "))
    boom_waktu(waktu)
except ValueError:
    print("Masukkan angka yang valid!")