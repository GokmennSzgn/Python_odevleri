
# Açıklama: Görev 1 - Matris Araçları


def yazdir(m):
    for satir in m:
        print("".join(f"{eleman:3d}" for eleman in satir))


def satir_toplamlari(m):
    return [sum(satir) for satir in m]


def sutun_toplamlari(m):
    satir_sayisi = len(m)
    sutun_sayisi = len(m[0]) if satir_sayisi > 0 else 0
    return [sum(m[i][j] for i in range(satir_sayisi)) for j in range(sutun_sayisi)]


def en_buyuk(m):
    satir_sayisi = len(m)
    sutun_sayisi = len(m[0]) if satir_sayisi > 0 else 0

    maks_deger = m[0][0]
    for i in range(satir_sayisi):
        for j in range(sutun_sayisi):
            if m[i][j] > maks_deger:
                maks_deger = m[i][j]

    konumlar = [
        [i, j]
        for i in range(satir_sayisi)
        for j in range(sutun_sayisi)
        if m[i][j] == maks_deger
    ]
    return maks_deger, konumlar


def main():
    m = [
        [3, 8, 1, 5],
        [7, 2, 9, 4],
        [4, 6, 5, 0],
    ]

    yazdir(m)
    satirlar = satir_toplamlari(m)
    sutunlar = sutun_toplamlari(m)
    maks_deger, konumlar = en_buyuk(m)

    print(f"Satırlar: {satirlar} Sütunlar: {sutunlar} En büyük: {maks_deger} -> {konumlar}")


if __name__ == "__main__":
    main()