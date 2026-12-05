
# Açıklama: Görev 4 - Kabarcık ve Seçmeli Sıralama


def kabarcik_sirala(liste):
    karsilastirma = 0
    takas = 0
    n = len(liste)

    for i in range(n - 1):
        takas_oldu = False
        for j in range(0, n - 1 - i):
            karsilastirma += 1
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
                takas += 1
                takas_oldu = True
        if not takas_oldu:
            break

    return karsilastirma, takas


def secmeli_sirala(liste):

    karsilastirma = 0
    takas = 0
    n = len(liste)

    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            karsilastirma += 1
            if liste[j] < liste[min_idx]:
                min_idx = j
        if min_idx != i:
            liste[i], liste[min_idx] = liste[min_idx], liste[i]
            takas += 1

    return karsilastirma, takas


def main():
    l1 = [5, 2, 9, 1, 7, 3]
    l2 = [1, 2, 3, 4, 5, 6]
    l3 = [6, 5, 4, 3, 2, 1]

    k1 = kabarcik_sirala(l1[:])
    s1 = secmeli_sirala(l1[:])

    k2 = kabarcik_sirala(l2[:])
    s2 = secmeli_sirala(l2[:])

    k3 = kabarcik_sirala(l3[:])
    s3 = secmeli_sirala(l3[:])

    print(f"{'Liste':<24} {'Kabarcık (karş., takas)':<26} {'Seçmeli (karş., takas)'}")
    print("-" * 76)
    print(f"{str([5, 2, 9, 1, 7, 3]):<24} {str(k1):<26} {str(s1)}")
    print(f"{str([1, 2, 3, 4, 5, 6]):<24} {str(k2):<26} {str(s2)}")
    print(f"{str([6, 5, 4, 3, 2, 1]):<24} {str(k3):<26} {str(s3)}")


if __name__ == "__main__":
    main()