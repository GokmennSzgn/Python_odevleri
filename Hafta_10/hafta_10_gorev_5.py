
# Açıklama: Görev 5 - Sayısal Loto Simülasyonu

import math
import random


def kupon():
    
    secilenler = []
    while len(secilenler) < 6:
        sayi = random.randint(1, 49)
        if sayi not in secilenler:
            secilenler.append(sayi)
    return sorted(secilenler)


def eslesen_adet(kupon1, kupon2):
    
    adet = 0
    for sayi in kupon1:
        if sayi in kupon2:
            adet += 1
    return adet


def teorik_beklenen(cekilis_sayisi):
    
    payda_toplam = math.comb(49, 6)
    beklenenler = []
    for k in range(7):
        olasilik = (math.comb(6, k) * math.comb(43, 6 - k)) / payda_toplam
        beklenenler.append(olasilik * cekilis_sayisi)
    return beklenenler


def main():
    
    benim_kuponum = kupon()
    cekilis_sayisi = 10_000
    sayaclar = [0] * 7

    for _ in range(cekilis_sayisi):
        cekilis_kuponu = kupon()
        tutma = eslesen_adet(benim_kuponum, cekilis_kuponu)
        sayaclar[tutma] += 1

    beklenenler = teorik_beklenen(cekilis_sayisi)

    print(f"Kuponum: {benim_kuponum}")
    print(f"{'İsabet':<8} {'Simülasyon':<12} {'Teorik Beklenen'}")
    print("-" * 38)
    for k in range(7):
        print(f"{k:<8} {sayaclar[k]:<12} {beklenenler[k]:.2f}")


if __name__ == "__main__":
    main()