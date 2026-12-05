
# Açıklama: Görev 2 - Türkçe Harf Frekansı

ALFABE = "abccdefgğhiijklmnoöprsştuüvyz"


def turkce_kucult(metin):
    metin = metin.replace("I", "ı").replace("İ", "i")
    return metin.lower()


def harf_sayaclari_hesapla(metin):
    sayaclar = [0] * len(ALFABE)
    kucuk_metin = turkce_kucult(metin)
    for ch in kucuk_metin:
        idx = ALFABE.find(ch)
        if idx != -1:
            sayaclar[idx] += 1
    return sayaclar


def en_sik_harf_bilgisi(sayaclar):
    en_iyi_idx = 0
    for i in range(1, len(sayaclar)):
        if sayaclar[i] > sayaclar[en_iyi_idx]:
            en_iyi_idx = i
    return ALFABE[en_iyi_idx], sayaclar[en_iyi_idx]


def main():
    metin = input()
    sayaclar = harf_sayaclari_hesapla(metin)

    for i in range(len(ALFABE)):
        adet = sayaclar[i]
        if adet >= 3:
            yildiz = "*" * adet
            print(f"{ALFABE[i]}: {yildiz} {adet}")

    toplam_harf = sum(sayaclar)
    en_sik_harf, en_sik_adet = en_sik_harf_bilgisi(sayaclar)
    print(f"Toplam {toplam_harf} harf")
    print(f"en sık: {en_sik_harf} ({en_sik_adet})")


if __name__ == "__main__":
    main()