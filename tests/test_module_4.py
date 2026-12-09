from datetime import date
from app.modules.module_4.base import SatisTemel
from app.modules.module_4.implementations import (
    PerakendeSatis,
    SatisServisi,
    SozlesmeliSatis,
    ToptanSatis,
)
from app.modules.module_4.repository import SatisDeposu


def hata_bekle(hata_tipi, fonk, *args, **kwargs):
    try:
        fonk(*args, **kwargs)
    except hata_tipi:
        return
    raise AssertionError(f"Beklenen {hata_tipi.__name__} hatasi olusmadi.")


def test_sozlesmeli_satis_gecerli_hesaplama():
    satis = SozlesmeliSatis("S1", "H1", "Ali", 10.0, 50.0, date(2026, 12, 3))
    assert satis.gecerli_sozlesme_mi() is True
    assert satis.degistirilebilir_mi() is True
    assert satis.toplam_tutar_hesapla() == 425.0
    assert satis.indirim_tutari() == 75.0


def test_sozlesmeli_satis_indirim_guncelleme():
    satis = SozlesmeliSatis("S2", "H2", "Ayse", 20.0, 40.0, date(2026, 12, 3))
    satis.indirim_orani_ayarla(0.25)
    assert satis.indirim_tutari() == 200.0
    assert satis.toplam_tutar_hesapla() == 600.0


def test_sozlesmeli_satis_hatali_indirim():
    satis = SozlesmeliSatis("S3", "H3", "Mehmet", 10.0, 30.0, date(2026, 12, 3))
    hata_bekle(ValueError, satis.indirim_orani_ayarla, 1.5)
    hata_bekle(ValueError, satis.indirim_orani_ayarla, -0.1)


def test_alici_ve_tarih_dogrulama():
    gecerli_satis = SozlesmeliSatis("S4", "H4", "Zeynep", 5.0, 20.0, date(2026, 12, 3))
    gecerli_satis.alici_adini_dogrula()
    hata_bekle(ValueError, SozlesmeliSatis, "S5", "H5", "   ", 5.0, 20.0, date(2026, 12, 3))
    hata_bekle(TypeError, SatisTemel, "B1", "H1", "Test", 10.0, 10.0, date(2026, 12, 3))


def test_durum_aciklamasi():
    satis = SozlesmeliSatis("S10", "H10", "Deniz", 10.0, 50.0, date(2026, 12, 5))
    assert satis.durum_aciklamasi() == "Teklif Verildi"
    satis.durum = "confirmed"
    assert satis.durum_aciklamasi() == "Onaylandi"


def test_fiyat_ve_kargo_hesabi():
    satis = SozlesmeliSatis("S11", "H11", "Ece", 10.0, 100.0, date(2026, 12, 5))
    assert satis.toplam_tutar_hesapla() == 850.0
    assert satis.birim_net_fiyat() == 85.0
    assert satis.kargo_dahil_toplam(50.0) == 900.0
    hata_bekle(ValueError, satis.kargo_dahil_toplam, -10.0)


def test_miktar_guncelleme_ve_ozet():
    satis = SozlesmeliSatis("S12", "H12", "Mert", 10.0, 40.0, date(2026, 12, 5))
    satis.miktar_guncelle(20.0)
    assert satis.miktar_kg == 20.0
    ozet = satis.satis_ozeti_detayli()
    assert ozet["satis_no"] == "S12"
    assert ozet["alici"] == "Mert"
    assert ozet["durum"] == "Teklif Verildi"


def test_indirim_yuzdesi_ve_teslim_hazirlik():
    satis = SozlesmeliSatis("S13", "H13", "Zeynep", 25.0, 80.0, date(2026, 12, 5))
    assert satis.indirim_yuzdesi_hesapla() == 15.0
    assert satis.teslime_hazir_mi() is False
    satis.durum_guncelle("confirmed")
    assert satis.teslime_hazir_mi() is True


def test_fatura_satiri_olusturma():
    satis = SozlesmeliSatis("S14", "H14", "Kaan", 10.0, 100.0, date(2026, 12, 5))
    satis.durum_guncelle("confirmed")
    fatura = satis.fatura_satiri_olustur(30.0)
    assert "Fatura [S14]" in fatura
    assert "Kaan" in fatura
    assert "Onaylandi" in fatura
    assert "880.00" in fatura


def test_toptan_ve_perakende_ozetleri():
    toptan = ToptanSatis("W1", "H20", "Atlas Gida", 100.0, 40.0, date(2026, 12, 5), indirim_orani=0.10)
    assert toptan.toptan_indirim_tutari() == 400.0
    assert toptan.toplam_tutar_hesapla() == 3600.0
    assert "Atlas Gida" in toptan.toptan_ozet_metni()

    perakende = PerakendeSatis("R1", "H21", "Bora Market", 10.0, 50.0, date(2026, 12, 5), vergi_orani=0.20)
    assert perakende.perakende_vergi_tutari() == 100.0
    assert perakende.toplam_tutar_hesapla() == 600.0
    assert "Bora Market" in perakende.perakende_ozet_metni()


def test_besinci_gun_kademeli_indirim_ve_iptal():
    siparis = SozlesmeliSatis("S15", "H15", "Ece", 20.0, 50.0, date(2026, 12, 6))
    assert siparis.kademeli_indirim_tutari() == 175.0
    assert siparis.indirimli_tutar_hesapla() == 825.0
    assert "Ece" in siparis.kisa_siparis_notu()
    assert siparis.iptal_edilebilir_mi() is True
    assert siparis.siparisi_iptal_et() is True
    assert siparis.iptal_edilebilir_mi() is False
    assert siparis.siparis_gecerli_mi() is False


def test_besinci_gun_buyuk_siparis_ve_musteri():
    siparis = SozlesmeliSatis("S16", "H16", "Mert", 50.0, 50.0, date(2026, 12, 6))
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
    siparis = SozlesmeliSatis("S17", "H17", "Deniz", 10.0, 50.0, date(2026, 12, 6))
    hata_bekle(ValueError, siparis.vergi_tutari_hesapla, -0.05)
    hata_bekle(ValueError, siparis.kargolu_ve_vergili_toplam, -10.0, 0.10)
    hata_bekle(ValueError, siparis.musteri_adi_guncelle, "   ")


def test_altinci_gun_teslimat_ve_durum_kodu():
    siparis = SozlesmeliSatis("S20", "H20", "Zeynep", 20.0, 50.0, date(2026, 12, 10))
    assert siparis.sozlesme_durum_kodunu_al() == "AKTIF"
    assert siparis.teslim_suresi_gun(10.0) == 1
    assert siparis.teslim_suresi_gun(100.0) == 2
    assert siparis.teslim_suresi_gun(300.0) == 4
    assert siparis.teslim_suresi_gun(700.0) == 7
    assert siparis.teslim_tarihi_tahmini(100.0) == "2026-12-12"
    siparis.siparisi_iptal_et()
    assert siparis.sozlesme_durum_kodunu_al() == "IPTAL"
    hata_bekle(ValueError, siparis.teslim_suresi_gun, 50.0)


def test_altinci_gun_taksit_ve_butce_kontrolu():
    siparis = SozlesmeliSatis("S21", "H21", "Kaan", 20.0, 50.0, date(2026, 12, 10))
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
    siparis = SozlesmeliSatis("S22", "H22", "Selin", 20.0, 50.0, date(2026, 12, 10))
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
    siparis = SozlesmeliSatis("S23", "H23", "Emre", 10.0, 50.0, date(2026, 12, 10))
    hata_bekle(ValueError, siparis.teslim_suresi_gun, -5.0)
    hata_bekle(ValueError, siparis.taksit_plani_olustur, 0)
    hata_bekle(ValueError, siparis.taksit_plani_olustur, 25)
    hata_bekle(ValueError, siparis.odeme_uygunlugu_kontrol, -50.0)


def test_yedinci_gun_siparis_yasi_ve_erken_odeme():
    siparis = SozlesmeliSatis("S30", "H30", "Defne", 20.0, 50.0, date(2026, 12, 1))
    assert siparis.siparis_yas_gun("2026-12-08") == 7
    assert siparis.siparis_yas_gun("2026-11-25") == 0
    assert siparis.erken_odeme_indirimi_hesapla(5, oran=0.10) == 82.5
    assert siparis.erken_odeme_indirimi_hesapla(12, oran=0.10) == 41.25
    assert siparis.erken_odeme_indirimi_hesapla(20, oran=0.10) == 0.0


def test_yedinci_gun_net_tutar_ve_ozet_satiri():
    siparis = SozlesmeliSatis("S31", "H31", "Mert", 20.0, 50.0, date(2026, 12, 1))
    net = siparis.net_odenecek_tutar(odeme_gunu=5, erken_odeme_orani=0.10, kargo_ucreti=30.0, vergi_orani=0.10)
    assert net == 846.75
    satir = siparis.sozlesme_ozet_satiri(kargo_ucreti=25.0, vergi_orani=0.10)
    assert satir == "[AKTIF] #S31 - Mert | Toplam: 932.50 TL"
    siparis.siparisi_iptal_et()
    assert siparis.erken_odeme_indirimi_hesapla(3, oran=0.10) == 0.0
    assert siparis.sozlesme_ozet_satiri(kargo_ucreti=25.0, vergi_orani=0.10).startswith("[IPTAL] #S31")


def test_yedinci_gun_hatali_girdiler():
    siparis = SozlesmeliSatis("S32", "H32", "Ece", 10.0, 50.0, date(2026, 12, 1))
    hata_bekle(ValueError, siparis.siparis_yas_gun, "hatali-tarih")
    hata_bekle(ValueError, siparis.erken_odeme_indirimi_hesapla, -1)
    hata_bekle(ValueError, siparis.erken_odeme_indirimi_hesapla, 31)
    hata_bekle(ValueError, siparis.erken_odeme_indirimi_hesapla, 5, oran=0.8)
    hata_bekle(ValueError, siparis.net_odenecek_tutar, kargo_ucreti=-10.0)


def test_yedinci_gun_oncelik_ve_erken_kapanis():
    yuksek_siparis = SozlesmeliSatis("S33", "H33", "Arda", 60.0, 40.0, date(2026, 12, 1))
    assert yuksek_siparis.siparis_oncelik_seviyesi() == "YUKSEK"
    kapanis = yuksek_siparis.erken_kapanis_tutari(odeme_gunu=4, erken_odeme_orani=0.05)
    assert kapanis > 0.0
    rapor = yuksek_siparis.yedinci_gun_detay_raporu(odeme_gunu=4, erken_odeme_orani=0.05)
    assert "Oncelik: YUKSEK" in rapor
    assert "Erken Kapanis:" in rapor

    orta_siparis = SozlesmeliSatis("S34", "H34", "Buse", 16.0, 40.0, date(2026, 12, 1))
    assert orta_siparis.siparis_oncelik_seviyesi() == "ORTA"

    normal_siparis = SozlesmeliSatis("S35", "H35", "Can", 5.0, 40.0, date(2026, 12, 1))
    assert normal_siparis.siparis_oncelik_seviyesi() == "NORMAL"
    normal_siparis.siparisi_iptal_et()
    assert normal_siparis.siparis_oncelik_seviyesi() == "DUSUK"
    assert normal_siparis.erken_kapanis_tutari() == 0.0


def test_depo_ve_servis_testleri():
    depo = SatisDeposu()
    servis = SatisServisi(depo)

    s1 = ToptanSatis("D1", "H1", "Yildiz Tarim", 100.0, 50.0, date(2026, 12, 2), indirim_orani=0.10)
    s2 = PerakendeSatis("D2", "H2", "Yildiz Tarim", 10.0, 40.0, date(2026, 12, 5), vergi_orani=0.20)
    s3 = SozlesmeliSatis("D3", "H3", "Gunes Gida", 20.0, 50.0, date(2026, 12, 10), indirim_orani=0.15)

    servis.teklif_olustur(s1)
    servis.teklif_olustur(s2)
    servis.teklif_olustur(s3)
    assert depo.id_ile_bul("D1") is s1

    servis.satisi_onayla_ve_teslim_et("D1")
    assert s1.durum == "delivered"
    hata_bekle(ValueError, servis.satisi_iptal_et, "D1")

    servis.satisi_iptal_et("D3")
    assert s3.durum == "cancelled"
    assert servis.alici_toplam_satis_tutari("Yildiz Tarim") == 4980.0
    assert servis.ture_gore_tutar_hesapla("D1", esik_tutar=4000.0) == 4275.0
    assert len(depo.tarih_araligina_gore_filtrele(date(2026, 12, 1), date(2026, 12, 6))) == 2

    rapor = servis.donemsel_gelir_raporu(date(2026, 12, 1), date(2026, 12, 15))
    assert rapor["satis_adedi"] == 2
    assert rapor["toplam_gelir"] == 4980.0
    assert depo.sil("D2") is True


def tum_testleri_calistir():
    test_sozlesmeli_satis_gecerli_hesaplama()
    test_sozlesmeli_satis_indirim_guncelleme()
    test_sozlesmeli_satis_hatali_indirim()
    test_alici_ve_tarih_dogrulama()
    test_durum_aciklamasi()
    test_fiyat_ve_kargo_hesabi()
    test_miktar_guncelleme_ve_ozet()
    test_indirim_yuzdesi_ve_teslim_hazirlik()
    test_fatura_satiri_olusturma()
    test_toptan_ve_perakende_ozetleri()
    test_besinci_gun_kademeli_indirim_ve_iptal()
    test_besinci_gun_buyuk_siparis_ve_musteri()
    test_besinci_gun_hatali_girdiler()
    test_altinci_gun_teslimat_ve_durum_kodu()
    test_altinci_gun_taksit_ve_butce_kontrolu()
    test_altinci_gun_fatura_ve_ozet_karti()
    test_altinci_gun_hatali_parametreler()
    test_yedinci_gun_siparis_yasi_ve_erken_odeme()
    test_yedinci_gun_net_tutar_ve_ozet_satiri()
    test_yedinci_gun_hatali_girdiler()
    test_yedinci_gun_oncelik_ve_erken_kapanis()
    test_depo_ve_servis_testleri()
    print("Tum testler basarili!")


if __name__ == "__main__":
    tum_testleri_calistir()