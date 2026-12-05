
# Açıklama: Bonus - Eratosten Kalburu (2-100 Asal Sayılar)


def eratosten_kalburu(ust_sinir=100):
    asal_mi = [True] * (ust_sinir + 1)
    asal_mi[0] = False
    asal_mi[1] = False

    sayi = 2
    while sayi * sayi <= ust_sinir:
        if asal_mi[sayi]:
            for kat in range(sayi * sayi, ust_sinir + 1, sayi):
                asal_mi[kat] = False
        sayi += 1

    return [i for i in range(2, ust_sinir + 1) if asal_mi[i]]


def main():
    asallar = eratosten_kalburu(100)
    print(f"2-100 arasındaki asal sayılar ({len(asallar)} adet):")
    print(asallar)


if __name__ == "__main__":
    main()