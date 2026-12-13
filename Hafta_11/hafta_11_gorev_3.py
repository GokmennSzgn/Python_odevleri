# Ad Soyad: [Adınız Soyadınız]
# Numara: [Öğrenci Numaranız]
# Tarih: 2026-12-13
# Açıklama: Görev 3 - Sihirli Kare Denetimi ve Siyam Yöntemiyle Üretimi


def sihirli_mi(m):
    """n x n matrisin 1..n^2 sayılarını eksiksiz içerdiğini ve tüm hat toplamlarını denetler."""
    n = len(m)
    if n == 0 or any(len(satir) != n for satir in m):
        return False

    goruldu = [False] * (n * n + 1)
    for i in range(n):
        for j in range(n):
            deger = m[i][j]
            if deger < 1 or deger > n * n or goruldu[deger]:
                return False
            goruldu[deger] = True

    hedef = n * (n * n + 1) // 2

    for i in range(n):
        if sum(m[i]) != hedef:
            return False

    for j in range(n):
        if sum(m[i][j] for i in range(n)) != hedef:
            return False

    if sum(m[i][i] for i in range(n)) != hedef:
        return False

    if sum(m[i][n - 1 - i] for i in range(n)) != hedef:
        return False

    return True


def siyam(n):
    """Tek n için Siyam yöntemiyle n x n sihirli kare üretir."""
    if n % 2 == 0 or n < 1:
        return None

    kare = [[0] * n for _ in range(n)]
    r = 0
    c = n // 2

    for sayi in range(1, n * n + 1):
        kare[r][c] = sayi
        yeni_r = (r - 1) % n
        yeni_c = (c + 1) % n
        if kare[yeni_r][yeni_c] != 0:
            r = (r + 1) % n
        else:
            r, c = yeni_r, yeni_c

    return kare


def yazdir(m):
    """Matrisi hizalı biçimde yazdırır."""
    for satir in m:
        print(" ".join(f"{x:2d}" for x in satir))


def main():
    """Örnek matrisi doğrular ve n=5 için Siyam karesini oluşturup yazdırır."""
    ornek = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    print("Örnek sihirli mi:", sihirli_mi(ornek))

    kare5 = siyam(5)
    yazdir(kare5)
    hedef = 5 * (5 * 5 + 1) // 2
    print(f"siyam(5) sihirli mi: {sihirli_mi(kare5)}, her hat toplamı {hedef}")


if __name__ == "__main__":
    main()