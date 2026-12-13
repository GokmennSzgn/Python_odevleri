# Ad Soyad: [Adınız Soyadınız]
# Numara: [Öğrenci Numaranız]
# Tarih: 2026-12-13
# Açıklama: Görev 5 - Conway'in Hayat Oyunu (8x8 Planör Simülasyonu)


def komsu_say(t, i, j):
    """(i, j) hücresinin 8 komşusundaki canlı (1) hücre sayısını döndürür."""
    satir_sayisi = len(t)
    sutun_sayisi = len(t[0])
    sayac = 0

    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            if di == 0 and dj == 0:
                continue
            ni = i + di
            nj = j + dj
            if 0 <= ni < satir_sayisi and 0 <= nj < sutun_sayisi:
                sayac += t[ni][nj]

    return sayac


def sonraki_nesil(t):
    """Mevcut tahtayı bozmadan bir sonraki neslin tahtasını yeni matris olarak döndürür."""
    satir_sayisi = len(t)
    sutun_sayisi = len(t[0])
    yeni_t = [[0] * sutun_sayisi for _ in range(satir_sayisi)]

    for i in range(satir_sayisi):
        for j in range(sutun_sayisi):
            komsu = komsu_say(t, i, j)
            if t[i][j] == 1:
                if komsu == 2 or komsu == 3:
                    yeni_t[i][j] = 1
            else:
                if komsu == 3:
                    yeni_t[i][j] = 1

    return yeni_t


def tahta_yazdir(t):
    """Tahtayı canlılar '■', ölüler '·' olacak şekilde yazdırır."""
    for satir in t:
        print(" ".join("■" if hucre == 1 else "·" for hucre in satir))


def canli_konumlar(t):
    """Tahtadaki canlı hücrelerin (satır, sütun) koordinatlarını liste olarak döndürür."""
    return [
        (i, j)
        for i in range(len(t))
        for j in range(len(t[0]))
        if t[i][j] == 1
    ]


def main():
    """8x8 tahtada planör (glider) desenini 4 nesil ilerletip adım adım gösterir."""
    tahta = [[0] * 8 for _ in range(8)]
    baslangic = [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)]
    for r, c in baslangic:
        tahta[r][c] = 1

    print("Nesil 0:")
    tahta_yazdir(tahta)
    print("Canlılar:", canli_konumlar(tahta))

    for nesil in range(1, 5):
        tahta = sonraki_nesil(tahta)
        print(f"\nNesil {nesil}:")
        tahta_yazdir(tahta)

    print("4 nesil sonra canlılar:", canli_konumlar(tahta))


if __name__ == "__main__":
    main()