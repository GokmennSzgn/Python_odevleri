
# Açıklama: Görev 1 - Not İstatistiği

def ortalama(notlar):
    return sum(notlar) / len(notlar)


def medyan(notlar):
    sirali = sorted(notlar)
    n = len(sirali)
    orta = n // 2
    if n % 2 == 1:
        return sirali[orta]
    return (sirali[orta - 1] + sirali[orta]) / 2


def mod(notlar):
    en_cok_tekrar = -1
    en_sik_not = notlar[0]
    for deger in notlar:
        adet = notlar.count(deger)
        if adet > en_cok_tekrar:
            en_cok_tekrar = adet
            en_sik_not = deger
    return en_sik_not


def aralik(notlar):
    return max(notlar) - min(notlar)


def ortalamanin_ustundekiler(notlar, ort):
    return [not_degeri for not_degeri in notlar if not_degeri > ort]


def main():
    notlar = [int(t) for t in input().split()]
    if not notlar:
        return

    ort = ortalama(notlar)
    med = medyan(notlar)
    m = mod(notlar)
    fark = aralik(notlar)
    ustundekiler = ortalamanin_ustundekiler(notlar, ort)

    print(f"Notlar: {notlar}")
    print(f"n={len(notlar)} ortalama ={ort:.2f} medyan ={med} mod={m} aralık ={fark}")
    print(f"Ortalamanın üstü: {ustundekiler}")
   


if __name__ == "__main__":
    main()