"""Ayni kayit defterinin sozluk kullanmayan, yalnizca listelerle yazilmis surumu.
Alan sirasi: [ad, etkinlik, tarih, ucret].
"""

from datetime import datetime


def kayit_ekle(kayitlar, ad, etkinlik, tarih, ucret):
    try:
        parsed_tarih = datetime.strptime(tarih, "%Y-%m-%d")
        if parsed_tarih.strftime("%Y-%m-%d") != tarih:
            return False
        ucret = float(ucret)
    except (TypeError, ValueError):
        return False
    if not ad.strip() or not etkinlik.strip() or ucret < 0:
        return False
    kayitlar.append([ad.strip(), etkinlik.strip(), tarih, ucret])
    return True


def kayitlari_listele(kayitlar):
    for sira, kayit in enumerate(kayitlar, start=1):
        print(f"{sira}. {kayit[0]} | {kayit[1]} | {kayit[2]} | {kayit[3]:.2f} TL")
    return len(kayitlar)


def tarihe_gore_filtrele(kayitlar, baslangic_tarihi):
    try:
        parsed_tarih = datetime.strptime(baslangic_tarihi, "%Y-%m-%d")
        if parsed_tarih.strftime("%Y-%m-%d") != baslangic_tarihi:
            return None
    except ValueError:
        return None
    return [kayit for kayit in kayitlar if kayit[2] >= baslangic_tarihi]


def ucret_ozeti_hesapla(kayitlar):
    ucretler = [kayit[3] for kayit in kayitlar]
    if not ucretler:
        return [0.0, 0.0, 0.0]
    return [sum(ucretler), sum(ucretler) / len(ucretler), max(ucretler)]


def main():
    kayitlar = []
    while True:
        print("\n1-Ekle  2-Listele  3-Tarihe gore filtrele  4-Ucret ozeti  5-Cikis")
        secim = input("Seciminiz: ").strip()
        if secim == "1":
            ad = input("Katilimci adi: ")
            etkinlik = input("Etkinlik adi: ")
            tarih = input("Tarih (YYYY-AA-GG): ").strip()
            ucret = input("Ucret (TL): ").strip()
            print("Kayit eklendi." if kayit_ekle(kayitlar, ad, etkinlik, tarih, ucret) else "Gecersiz kayit.")
        elif secim == "2":
            print(f"Toplam kayit: {kayitlari_listele(kayitlar)}")
        elif secim == "3":
            sonuc = tarihe_gore_filtrele(kayitlar, input("Baslangic tarihi: ").strip())
            if sonuc is None:
                print("Gecersiz tarih.")
            elif sonuc:
                kayitlari_listele(sonuc)
            else:
                print("Kayit bulunamadi.")
        elif secim == "4":
            ozet = ucret_ozeti_hesapla(kayitlar)
            print(f"Toplam: {ozet[0]:.2f} TL | Ortalama: {ozet[1]:.2f} TL | En yuksek: {ozet[2]:.2f} TL")
        elif secim == "5":
            print("Programdan cikiliyor.")
            break
        else:
            print("Gecersiz secim.")


if __name__ == "__main__":
    main()
