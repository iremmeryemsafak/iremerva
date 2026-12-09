# app/modules/module_3/demo.py
from app.modules.module_3.implementations import SiloStorage, ColdStorage, DryStorage
from app.modules.module_3.repository import HarvestRepository


def demo_calistir() -> None:
    # depo kayıtlarını tutmak için
    depo = HarvestRepository()

    # su an kafadan ornek veri giriyorum, test calissin diye
    bugday_silo = SiloStorage(
        hasat_id=1,
        parsel_id=101,
        urun_adi="Bugday",
        miktar_kg=4500.0,
        kalite="A",
        durum="stored",
        depo_konumu="Kuzey Silo 1",
        silo_numarasi=1,
        kapasite_limiti_kg=8000.0,
    )
    # doluluk yuzdesini burda guncellemezsem 0 kaliyo
    bugday_silo.doluluk_guncelle()

    elma_soguk = ColdStorage(
        hasat_id=2,
        parsel_id=102,
        urun_adi="Elma",
        miktar_kg=1800.0,
        kalite="B",
        durum="stored",
        depo_konumu="Soguk Hava Odasi 2",
        sicaklik_c=3.0,
        kg_basina_sogutma_maliyeti=1.25,
    )

    mercimek_kuru = DryStorage(
        hasat_id=3,
        parsel_id=103,
        urun_adi="Kirmizi Mercimek",
        miktar_kg=3200.0,
        kalite="A",
        durum="stored",
        depo_konumu="Kuru Ambar A",
        havalandirma_skoru=8,
        maksimum_nem=48.0,
        ilaclandi_mi=True,
    )

    # hepsini tek tek depoya atiyorum
    depo.hasat_ekle(bugday_silo)
    depo.hasat_ekle(elma_soguk)
    depo.hasat_ekle(mercimek_kuru)

    # genel toplamlar dogru mu bakalim
    print("Toplam kayit sayisi:", depo.toplam_kayit_sayisi())
    print("Toplam agirlik (kg):", depo.toplam_miktar_kg_hesapla())
    print("Toplam net deger (TL):", round(depo.toplam_depo_degeri_hesapla(), 2))

    # kucuk harf yazinca da buluyo mu diye deniyorum
    print("\n--- Elma Arama Sonuclari ---")
    bulunan_elmalar = depo.urun_ismine_gore_ara("elma")
    for kayit in bulunan_elmalar:
        print(kayit.ozet_getir())

    # sadece A kaliteleri cekelim
    print("\n--- A Kalite Urunler ---")
    a_kalite_urunler = depo.kaliteye_gore_filtrele("A")
    for kayit in a_kalite_urunler:
        print(f"ID: {kayit.hasat_id} | Urun: {kayit.urun_adi} | Deger: {kayit.depo_degeri_hesapla():.2f} TL")

    # en son toplu ozet satirlarini basalim
    print("\n--- Depo Ozet Raporu ---")
    for satir in depo.ozet_rapor_olustur():
        print(satir)


if __name__ == "__main__":
    demo_calistir()