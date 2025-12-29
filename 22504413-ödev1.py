import random
import time

renkler = [
    "kırmızı","mavi","yeşil","sarı","mor","turuncu","pembe",
    "beyaz","siyah","gri","koyu gri","açık yeşil",
    "koyu mor","kahverengi","turkuaz"
]

def balonlari_goster(renkler, aktif):
    print("\n🎈 BALONLAR 🎈")
    for i, renk in enumerate(renkler):
        if i == aktif:
            print(f"👉 [{i}] 🎈 {renk.upper()} 🎈 👈")
        else:
            print(f"   [{i}] 🎈 {renk}")
    print()

print("🎮 BALON PATLATMA OYUNUNA HOŞ GELDİN 🎮")
print("Balon renkleri:")
print(renkler)

# Başlangıç pozisyonu
while True:
    try:
        baslangic = int(input(f"\nBaşlangıç pozisyonu seç (0-{len(renkler)-1}): "))
        if 0 <= baslangic < len(renkler):
            break
        else:
            print("❌ Geçersiz aralık")
    except ValueError:
        print("❌ Sayı gir")

ilerleme = baslangic
tur = 1

while len(renkler) > 1:
    print(f"\n🌀 TUR {tur}")
    balonlari_goster(renkler, ilerleme)

    print("🎲 Zar atılıyor", end="")
    for _ in range(3):
        time.sleep(0.5)
        print(".", end="")
    print()

    zar = random.randint(1, 6)
    print(f"🎲 Zar sonucu: {zar}")

    ilerleme = (ilerleme + zar) % len(renkler)
    time.sleep(1)

    patlayan = renkler.pop(ilerleme)
    print(f"\n💥 💥 💥")
    print(f"🎈 {patlayan.upper()} BALONU PATLADI!")
    print(f"💥 💥 💥")

    if ilerleme >= len(renkler):
        ilerleme = 0

    tur += 1
    time.sleep(1)

print("\n🏆 OYUN BİTTİ 🏆")
print(f"🎉 KALAN SON BALON: 🎈 {renkler[0].upper()} 🎈")
