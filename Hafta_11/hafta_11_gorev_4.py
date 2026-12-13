
# Açıklama: Görev 4 - Sinema Salonu Koltuk Rezervasyon Sistemi

SIRALAR = "ABCDE"

def salon_olustur(satir=5, sutun=8):
    return [["."] * sutun for _ in range(satir)]


def kod_coz(kod, salon):
    temiz = kod.strip().upper()
    if len(temiz) < 2:
        return None

    harf = temiz[0]
    sayi_kismi = temiz[1:]

    satir_idx = SIRALAR.find(harf)
    if satir_idx == -1 or satir_idx >= len(salon):
        return None

    if not sayi_kismi.isdigit():
        return None

    sutun_no = int(sayi_kismi)
    sutun_idx = sutun_no - 1
    if sutun_idx < 0 or sutun_idx >= len(salon[0]):
        return None

    return [satir_idx, sutun_idx]


def plan_yazdir(salon):
    sutun_sayisi = len(salon[0])
    print("  " + " ".join(str(j + 1) for j in range(sutun_sayisi)))
    for i in range(len(salon)):
        print(f"{SIRALAR[i]} " + " ".join(salon[i]))


def doluluk_ve_en_bos(salon):
    toplam_koltuk = len(salon) * len(salon[0])
    dolu_sayisi = 0
    en_cok_bos = -1
    en_bos_sira = SIRALAR[0]

    for i in range(len(salon)):
        bos_sayisi = 0
        for j in range(len(salon[0])):
            if salon[i][j] == "x":
                dolu_sayisi += 1
            else:
                bos_sayisi += 1
        if bos_sayisi > en_cok_bos:
            en_cok_bos = bos_sayisi
            en_bos_sira = SIRALAR[i]

    oran = (dolu_sayisi / toplam_koltuk) * 100
    return dolu_sayisi, toplam_koltuk, oran, en_bos_sira


def main():
    salon = salon_olustur(5, 8)

    while True:
        print("\n1- Koltuk Ayır | 2- İptal Et | 3- Salon Planı | 4- Doluluk & En Boş Sıra | 0- Çıkış")
        secim = input("Seçiminiz: ").strip()

        if secim == "0":
            break
        elif secim == "1":
            kod = input("Koltuk kodu: ")
            konum = kod_coz(kod, salon)
            if konum is None:
                print(f"{kod.strip()} Geçersiz koltuk")
            else:
                r, c = konum
                etiket = f"{SIRALAR[r]}{c + 1}"
                if salon[r][c] == "x":
                    print(f"{etiket} dolu")
                else:
                    salon[r][c] = "x"
                    print(f"{etiket} ayrıldı")
        elif secim == "2":
            kod = input("İptal edilecek koltuk kodu: ")
            konum = kod_coz(kod, salon)
            if konum is None:
                print(f"{kod.strip()} Geçersiz koltuk")
            else:
                r, c = konum
                etiket = f"{SIRALAR[r]}{c + 1}"
                if salon[r][c] == ".":
                    print(f"{etiket} zaten boş")
                else:
                    salon[r][c] = "."
                    print(f"{etiket} iptal edildi")
        elif secim == "3":
            plan_yazdir(salon)
        elif secim == "4":
            dolu, toplam, oran, en_bos = doluluk_ve_en_bos(salon)
            print(f"Doluluk: {dolu}/{toplam} = %{oran:.1f} En boş sıra: {en_bos}")
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    main()