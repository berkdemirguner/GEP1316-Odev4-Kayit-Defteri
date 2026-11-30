"""GEP1316 Kodlama Okuryazarligi - Odev 4
Kulup etkinlikleri icin katilimci kayit defteri.
"""

from datetime import datetime


def tarih_gecerli_mi(tarih):
    """Tarihin YYYY-AA-GG biciminde olup olmadigini denetler."""
    try:
        parsed_tarih = datetime.strptime(tarih, "%Y-%m-%d")
        return parsed_tarih.strftime("%Y-%m-%d") == tarih
    except ValueError:
        return False


def kayit_ekle(kayitlar, ad, etkinlik, tarih, ucret):
    """Gecerli bir katilimci kaydini sozluk olarak listeye ekler."""
    ad = ad.strip()
    etkinlik = etkinlik.strip()

    if not ad or not etkinlik:
        return False, "Ad ve etkinlik alanlari bos birakilamaz."
    if not tarih_gecerli_mi(tarih):
        return False, "Tarih YYYY-AA-GG biciminde olmali."

    try:
        ucret = float(ucret)
    except (TypeError, ValueError):
        return False, "Ucret sayisal bir deger olmalidir."

    if ucret < 0:
        return False, "Ucret negatif olamaz."

    kayit = {
        "ad": ad,
        "etkinlik": etkinlik,
        "tarih": tarih,
        "ucret": ucret,
    }
    kayitlar.append(kayit)
    return True, "Kayit basariyla eklendi."


def kayitlari_listele(kayitlar):
    """Tum kayitlari okunabilir sekilde yazdirir ve kayit sayisini dondurur."""
    if not kayitlar:
        print("Henuz kayit bulunmuyor.")
        return 0

    print("\n--- KATILIMCI KAYITLARI ---")
    for sira, kayit in enumerate(kayitlar, start=1):
        print(
            f"{sira}. {kayit['ad']} | {kayit['etkinlik']} | "
            f"{kayit['tarih']} | {kayit['ucret']:.2f} TL"
        )
    return len(kayitlar)


def tarihe_gore_filtrele(kayitlar, baslangic_tarihi):
    """Baslangic tarihinden sonraki veya o tarihteki kayitlari dondurur."""
    if not tarih_gecerli_mi(baslangic_tarihi):
        return None
    return [kayit for kayit in kayitlar if kayit["tarih"] >= baslangic_tarihi]


def ucret_ozeti_hesapla(kayitlar):
    """Ucretlerin toplamini, ortalamasini ve en yuksek degerini hesaplar."""
    if not kayitlar:
        return {"toplam": 0.0, "ortalama": 0.0, "en_yuksek": 0.0, "adet": 0}

    ucretler = [kayit["ucret"] for kayit in kayitlar]
    return {
        "toplam": sum(ucretler),
        "ortalama": sum(ucretler) / len(ucretler),
        "en_yuksek": max(ucretler),
        "adet": len(ucretler),
    }


def menu_goster():
    """Kullaniciya ana menu seceneklerini gosterir."""
    print("\n===== KULUP KAYIT DEFTERI =====")
    print("1 - Yeni katilimci ekle")
    print("2 - Tum kayitlari listele")
    print("3 - Tarihe gore filtrele")
    print("4 - Ucret ozeti")
    print("5 - Cikis")


def main():
    """Menu secimlerini, kullanici cikis yapana kadar calistirir."""
    kayitlar = []

    while True:
        menu_goster()
        secim = input("Seciminiz: ").strip()

        if secim == "1":
            ad = input("Katilimci adi: ")
            etkinlik = input("Etkinlik adi: ")
            tarih = input("Etkinlik tarihi (YYYY-AA-GG): ").strip()
            ucret = input("Katilim ucreti (TL): ").strip()
            basarili, mesaj = kayit_ekle(kayitlar, ad, etkinlik, tarih, ucret)
            print(mesaj)

        elif secim == "2":
            kayit_sayisi = kayitlari_listele(kayitlar)
            print(f"Toplam kayit sayisi: {kayit_sayisi}")

        elif secim == "3":
            baslangic = input("Baslangic tarihi (YYYY-AA-GG): ").strip()
            bulunanlar = tarihe_gore_filtrele(kayitlar, baslangic)
            if bulunanlar is None:
                print("Gecersiz tarih. Ornek bicim: 2026-11-20")
            elif not bulunanlar:
                print("Bu tarihten itibaren kayit bulunamadi.")
            else:
                print("\n--- FILTRELENMIS KAYITLAR ---")
                kayitlari_listele(bulunanlar)
                print(f"Filtre sonucunda {len(bulunanlar)} kayit bulundu.")

        elif secim == "4":
            ozet = ucret_ozeti_hesapla(kayitlar)
            print("\n--- UCRET OZETI ---")
            print(f"Kayit sayisi: {ozet['adet']}")
            print(f"Toplam ucret: {ozet['toplam']:.2f} TL")
            print(f"Ortalama ucret: {ozet['ortalama']:.2f} TL")
            print(f"En yuksek ucret: {ozet['en_yuksek']:.2f} TL")

        elif secim == "5":
            print("Programdan cikiliyor. Iyi gunler!")
            break

        else:
            print("Gecersiz secim. Lutfen 1-5 arasinda bir secenek girin.")


if __name__ == "__main__":
    main()
