
# Açıklama: Görev 3 - Arama Yarışması
import random

def lineer_ara(liste, hedef):
    adim = 0
    for i in range(len(liste)):
        adim += 1
        if liste[i] == hedef:
            return i, adim
    return -1, adim


def ikili_ara(liste, hedef):
    sol = 0
    sag = len(liste) - 1
    adim = 0
    while sol <= sag:
        orta = (sol + sag) // 2
        adim += 1
        if liste[orta] == hedef:
            return orta, adim
        if liste[orta] < hedef:
            sol = orta + 1
        else:
            sag = orta - 1
    return -1, adim


def ortalama_adim_hesapla(liste, arama_fonksiyonu):
    toplam_adim = 0
    for k in range(20):
        idx = k * 5000
        _, adim = arama_fonksiyonu(liste, liste[idx])
        toplam_adim += adim
    return toplam_adim / 20


def main():
    random.seed(2026)
    liste = sorted(random.sample(range(1, 1_000_001), 100_000))

    ort_lineer = ortalama_adim_hesapla(liste, lineer_ara)
    ort_ikili = ortalama_adim_hesapla(liste, ikili_ara)

    _, yok_lineer = lineer_ara(liste, -5)
    _, yok_ikili = ikili_ara(liste, -5)

    print("Ortalama adım (20 arama)")
    print(f"doğrusal: {ort_lineer}")
    print(f"ikili: {ort_ikili}")
    print("Olmayan eleman (-5)")
    print(f"doğrusal: {yok_lineer}")
    print(f"ikili: {yok_ikili}")
    


if __name__ == "__main__":
    main()