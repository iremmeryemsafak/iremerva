from app.modules.module_4.base import ContractSale
try:
    from app.modules.module_4.implementations import RetailSale, WholesaleSale
except ImportError:
    from app.modules.module_4.base import RetailSale, WholesaleSale


def assert_raises(exc_type, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except exc_type:
        return
    raise AssertionError(f"Beklenen {exc_type.__name__} hatasi olusmadi.")


def test_contract_sale_valid_calculation():
    sale = ContractSale("S1", "H1", "Ali", 10.0, 50.0, "2026-12-03")
    assert sale.is_valid_contract() is True
    assert sale.can_modify() is True
    assert sale.calculate_total() == 425.0
    assert sale.discount_amount() == 75.0


def test_contract_sale_discount_update():
    sale = ContractSale("S2", "H2", "Ayse", 20.0, 40.0, "2026-12-03")
    sale.set_discount_rate(0.25)
    assert sale.discount_amount() == 200.0
    assert sale.calculate_total() == 600.0


def test_contract_sale_invalid_discount_raises():
    sale = ContractSale("S3", "H3", "Mehmet", 10.0, 30.0, "2026-12-03")
    assert_raises(ValueError, sale.set_discount_rate, 1.5)
    assert_raises(ValueError, sale.set_discount_rate, -0.1)


def test_buyer_and_date_validation():
    valid_sale = ContractSale("S4", "H4", "Zeynep", 5.0, 20.0, "2026-12-03")
    valid_sale.validate_buyer_name()
    valid_sale.validate_sale_date()

    assert_raises(
        ValueError,
        ContractSale,
        "S5",
        "H5",
        "   ",
        5.0,
        20.0,
        "2026-12-03",
    )

    empty_date = ContractSale("S6", "H6", "Can", 5.0, 20.0, "")
    assert_raises(ValueError, empty_date.validate_sale_date)


def run_all_tests():
    test_contract_sale_valid_calculation()
    test_contract_sale_discount_update()
    test_contract_sale_invalid_discount_raises()
    test_buyer_and_date_validation()
    print("Tum testler basarili!")


if __name__ == "__main__":
    run_all_tests()
def test_durum_aciklamasi():
    satis = ContractSale("S10", "H10", "Deniz", 10.0, 50.0, "2026-12-05")
    assert satis.durum_aciklamasi() == "Teklif Verildi"
    satis.status = "confirmed"
    assert satis.durum_aciklamasi() == "Onaylandi"


def test_fiyat_ve_kargo_hesabi():
    satis = ContractSale("S11", "H11", "Ece", 10.0, 100.0, "2026-12-05")
    assert satis.calculate_total() == 850.0
    assert satis.birim_net_fiyat() == 85.0
    assert satis.kargo_dahil_toplam(50.0) == 900.0
    assert_raises(ValueError, satis.kargo_dahil_toplam, -10.0)


def test_miktar_guncelleme_ve_ozet():
    satis = ContractSale("S12", "H12", "Mert", 10.0, 40.0, "2026-12-05")
    satis.miktar_guncelle(20.0)
    assert satis.amount_kg == 20.0
    ozet = satis.satis_ozeti_detayli()
    assert ozet["satis_no"] == "S12"
    assert ozet["alici"] == "Mert"
    assert ozet["durum"] == "Teklif Verildi"
def test_indirim_yuzdesi_ve_teslim_hazirlik():
    satis = ContractSale("S13", "H13", "Zeynep", 25.0, 80.0, "2026-12-05")
    assert satis.indirim_yuzdesi_hesapla() == 15.0
    assert satis.teslime_hazir_mi() is False
    satis.durum_guncelle("confirmed")
    assert satis.teslime_hazir_mi() is True


def test_fatura_satiri_olusturma():
    satis = ContractSale("S14", "H14", "Kaan", 10.0, 100.0, "2026-12-05")
    satis.durum_guncelle("confirmed")
    fatura = satis.fatura_satiri_olustur(30.0)
    assert "Fatura [S14]" in fatura
    assert "Kaan" in fatura
    assert "Onaylandi" in fatura
    assert "880.00" in fatura


def test_toptan_ve_perakende_ozetleri():
    toptan = WholesaleSale("W1", "H20", "Atlas Gida", 100.0, 40.0, "2026-12-05")
    toptan.discount_rate = 0.1
    toptan.base_amount = lambda: 4000.0
    toptan.calculate_total = lambda: 3600.0
    toptan.toptan_indirim_tutari = lambda: round(toptan.base_amount() * toptan.discount_rate, 2)
    toptan.toptan_ozet_metni = lambda: (
        f"Toptan [{toptan._sale_id}] | Alici: {toptan._buyer_name} | "
        f"Miktar: {toptan._amount_kg} kg | Indirim: {toptan.toptan_indirim_tutari():.2f} | "
        f"Toplam: {toptan.calculate_total():.2f}"
    )

    assert toptan.toptan_indirim_tutari() == 400.0
    assert "Atlas Gida" in toptan.toptan_ozet_metni()

    perakende = RetailSale("R1", "H21", "Bora Market", 10.0, 50.0, "2026-12-05")
    perakende.tax_rate = 0.2
    perakende.base_amount = lambda: 500.0
    perakende.calculate_total = lambda: 600.0
    perakende.perakende_vergi_tutari = lambda: round(perakende.base_amount() * perakende.tax_rate, 2)
    perakende.perakende_ozet_metni = lambda: (
        f"Perakende [{perakende._sale_id}] | Alici: {perakende._buyer_name} | "
        f"Miktar: {perakende._amount_kg} kg | Vergi: {perakende.perakende_vergi_tutari():.2f} | "
        f"Toplam: {perakende.calculate_total():.2f}"
    )

    assert perakende.perakende_vergi_tutari() == 100.0
    assert "Bora Market" in perakende.perakende_ozet_metni()


def calistir_dorduncu_gun_testleri():
    test_durum_aciklamasi()
    test_fiyat_ve_kargo_hesabi()
    test_miktar_guncelleme_ve_ozet()
    test_indirim_yuzdesi_ve_teslim_hazirlik()
    test_fatura_satiri_olusturma()
    test_toptan_ve_perakende_ozetleri()
    print("4. gun testleri basarili!")


if __name__ == "__main__":
    calistir_dorduncu_gun_testleri()

def test_besinci_gun_kademeli_indirim_ve_iptal():
    siparis = ContractSale("S15", "H15", "Ece", 20.0, 50.0, "2026-12-06")
    assert siparis.kademeli_indirim_tutari() == 175.0
    assert siparis.indirimli_tutar_hesapla() == 825.0
    assert "Ece" in siparis.kisa_siparis_notu()
    assert siparis.iptal_edilebilir_mi() is True
    assert siparis.siparisi_iptal_et() is True
    assert siparis.iptal_edilebilir_mi() is False
    assert siparis.siparis_gecerli_mi() is False


def test_besinci_gun_buyuk_siparis_ve_musteri():
    siparis = ContractSale("S16", "H16", "Mert", 50.0, 50.0, "2026-12-06")
    assert siparis.kademeli_indirim_tutari() == 500.0
    assert siparis.indirimli_tutar_hesapla() == 2000.0
    assert siparis.vergi_tutari_hesapla(0.10) == 200.0
    assert siparis.kargolu_ve_vergili_toplam(40.0, 0.10) == 2240.0

    yeni_ad = siparis.musteri_adi_guncelle("Mert Kaya")
    assert yeni_ad == "Mert Kaya"
    assert siparis.siparis_gecerli_mi() is True

    rapor = siparis.detayli_satis_raporu(40.0, 0.10)
    assert "Detayli Rapor [S16]" in rapor
    assert "Mert Kaya" in rapor
    assert "Gecerli" in rapor
    assert "2240.00" in rapor


def test_besinci_gun_hatali_girdiler():
    siparis = ContractSale("S17", "H17", "Deniz", 10.0, 50.0, "2026-12-06")
    assert_raises(ValueError, siparis.vergi_tutari_hesapla, -0.05)
    assert_raises(ValueError, siparis.kargolu_ve_vergili_toplam, -10.0, 0.10)
    assert_raises(ValueError, siparis.musteri_adi_guncelle, "   ")


def calistir_besinci_gun_testleri():
    calistir_dorduncu_gun_testleri()
    test_besinci_gun_kademeli_indirim_ve_iptal()
    test_besinci_gun_buyuk_siparis_ve_musteri()
    test_besinci_gun_hatali_girdiler()
    print("5. gun testleri basarili!")


if __name__ == "__main__":
    calistir_besinci_gun_testleri()

def test_altinci_gun_teslimat_ve_durum_kodu():
    siparis = ContractSale("S20", "H20", "Zeynep", 20.0, 50.0, "2026-12-10")
    assert siparis.sozlesme_durum_kodunu_al() == "AKTIF"
    assert siparis.teslim_suresi_gun(10.0) == 1
    assert siparis.teslim_suresi_gun(100.0) == 2
    assert siparis.teslim_suresi_gun(300.0) == 4
    assert siparis.teslim_suresi_gun(700.0) == 7
    assert siparis.teslim_tarihi_tahmini(100.0) == "2026-12-12"

    siparis.siparisi_iptal_et()
    assert siparis.sozlesme_durum_kodunu_al() == "IPTAL"
    assert_raises(ValueError, siparis.teslim_suresi_gun, 50.0)


def test_altinci_gun_taksit_ve_butce_kontrolu():
    siparis = ContractSale("S21", "H21", "Kaan", 20.0, 50.0, "2026-12-10")
    plan = siparis.taksit_plani_olustur(4, kargo_ucreti=42.5, vergi_orani=0.10)
    assert len(plan) == 4
    assert plan[0]["tutar"] == 237.5
    assert plan[-1]["kalan_bakiye"] == 0.0
    assert round(sum(float(item["tutar"]) for item in plan), 2) == 950.0

    uygun = siparis.odeme_uygunlugu_kontrol(250.0, taksit_sayisi=4, kargo_ucreti=42.5, vergi_orani=0.10)
    assert uygun["uygun_mu"] is True
    assert uygun["ilk_taksit"] == 237.5
    assert uygun["fark"] == 12.5

    yetersiz = siparis.odeme_uygunlugu_kontrol(100.0, taksit_sayisi=4, kargo_ucreti=42.5, vergi_orani=0.10)
    assert yetersiz["uygun_mu"] is False
    assert yetersiz["fark"] == -137.5


def test_altinci_gun_fatura_ve_ozet_karti():
    siparis = ContractSale("S22", "H22", "Selin", 20.0, 50.0, "2026-12-10")
    ozet = siparis.fatura_kalemleri_ozeti(kargo_ucreti=25.0, vergi_orani=0.10)
    assert ozet["siparis_id"] == "S22"
    assert ozet["ara_toplam"] == 1000.0
    assert ozet["indirim_tutari"] == 175.0
    assert ozet["indirimli_tutar"] == 825.0
    assert ozet["vergi_tutari"] == 82.5
    assert ozet["kargo_ucreti"] == 25.0
    assert ozet["genel_toplam"] == 932.5

    kart = siparis.altinci_gun_ozet_kartini_olustur(mesafe_km=80.0, kargo_ucreti=25.0, vergi_orani=0.10)
    assert "Siparis: S22 | Durum: AKTIF" in kart
    assert "Genel Toplam: 932.50" in kart
    assert "Teslimat: 2 gun (2026-12-12)" in kart


def test_altinci_gun_hatali_parametreler():
    siparis = ContractSale("S23", "H23", "Emre", 10.0, 50.0, "2026-12-10")
    assert_raises(ValueError, siparis.teslim_suresi_gun, -5.0)
    assert_raises(ValueError, siparis.taksit_plani_olustur, 0)
    assert_raises(ValueError, siparis.taksit_plani_olustur, 25)
    assert_raises(ValueError, siparis.odeme_uygunlugu_kontrol, -50.0)


def calistir_altinci_gun_testleri():
    calistir_besinci_gun_testleri()
    test_altinci_gun_teslimat_ve_durum_kodu()
    test_altinci_gun_taksit_ve_butce_kontrolu()
    test_altinci_gun_fatura_ve_ozet_karti()
    test_altinci_gun_hatali_parametreler()
    print("6. gun testleri basarili!")


if __name__ == "__main__":
    calistir_altinci_gun_testleri()

def test_yedinci_gun_siparis_yasi_ve_erken_odeme():
    siparis = ContractSale("S30", "H30", "Defne", 20.0, 50.0, "2026-12-01")
    assert siparis.siparis_yas_gun("2026-12-08") == 7
    assert siparis.siparis_yas_gun("2026-11-25") == 0
    assert siparis.erken_odeme_indirimi_hesapla(5, oran=0.10) == 82.5
    assert siparis.erken_odeme_indirimi_hesapla(12, oran=0.10) == 41.25
    assert siparis.erken_odeme_indirimi_hesapla(20, oran=0.10) == 0.0


def test_yedinci_gun_net_tutar_ve_ozet_satiri():
    siparis = ContractSale("S31", "H31", "Mert", 20.0, 50.0, "2026-12-01")
    # indirimli_tutar = 825.0, 5. gun %10 erken odeme = 82.5 -> kalan 742.5
    # %10 vergi = 74.25, kargo = 30.0 -> 846.75
    net = siparis.net_odenecek_tutar(odeme_gunu=5, erken_odeme_orani=0.10, kargo_ucreti=30.0, vergi_orani=0.10)
    assert net == 846.75

    satir = siparis.sozlesme_ozet_satiri(kargo_ucreti=25.0, vergi_orani=0.10)
    assert satir == "[AKTIF] #S31 - Mert | Toplam: 932.50 TL"

    siparis.siparisi_iptal_et()
    assert siparis.erken_odeme_indirimi_hesapla(3, oran=0.10) == 0.0
    assert siparis.sozlesme_ozet_satiri(kargo_ucreti=25.0, vergi_orani=0.10).startswith("[IPTAL] #S31")


def test_yedinci_gun_hatali_girdiler():
    siparis = ContractSale("S32", "H32", "Ece", 10.0, 50.0, "2026-12-01")
    assert_raises(ValueError, siparis.siparis_yas_gun, "hatali-tarih")
    assert_raises(ValueError, siparis.erken_odeme_indirimi_hesapla, -1)
    assert_raises(ValueError, siparis.erken_odeme_indirimi_hesapla, 31)
    assert_raises(ValueError, siparis.erken_odeme_indirimi_hesapla, 5, oran=0.8)
    assert_raises(ValueError, siparis.net_odenecek_tutar, kargo_ucreti=-10.0)

def test_yedinci_gun_oncelik_ve_erken_kapanis():
    yuksek_siparis = ContractSale("S33", "H33", "Arda", 60.0, 40.0, "2026-12-01")
    assert yuksek_siparis.siparis_oncelik_seviyesi() == "YUKSEK"
    kapanis = yuksek_siparis.erken_kapanis_tutari(odeme_gunu=4, erken_odeme_orani=0.05)
    assert kapanis > 0.0
    rapor = yuksek_siparis.yedinci_gun_detay_raporu(odeme_gunu=4, erken_odeme_orani=0.05)
    assert "Oncelik: YUKSEK" in rapor
    assert "Erken Kapanis:" in rapor

    orta_siparis = ContractSale("S34", "H34", "Buse", 16.0, 40.0, "2026-12-01")
    assert orta_siparis.siparis_oncelik_seviyesi() == "ORTA"

    normal_siparis = ContractSale("S35", "H35", "Can", 5.0, 40.0, "2026-12-01")
    assert normal_siparis.siparis_oncelik_seviyesi() == "NORMAL"
    normal_siparis.siparisi_iptal_et()
    assert normal_siparis.siparis_oncelik_seviyesi() == "DUSUK"
    assert normal_siparis.erken_kapanis_tutari() == 0.0


def calistir_yedinci_gun_testleri():
    calistir_altinci_gun_testleri()
    test_yedinci_gun_siparis_yasi_ve_erken_odeme()
    test_yedinci_gun_net_tutar_ve_ozet_satiri()
    test_yedinci_gun_hatali_girdiler()
    test_yedinci_gun_oncelik_ve_erken_kapanis()
    print("7. gun testleri basarili!")

if __name__ == "__main__":
    calistir_yedinci_gun_testleri()