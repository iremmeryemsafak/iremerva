from datetime import date
import unittest

from app.modules.module_4 import (
    PerakendeSatis,
    SatisDeposu,
    SatisTemeli,
    SozlesmeliSatis,
    ToptanSatis,
    demo_calistir,
)


class SatisOlusturmaTesti(unittest.TestCase):
    def test_toptan_satis_ozellik_ve_indirim(self) -> None:
        kayit = ToptanSatis("T-10", "H-10", "Anadolu Gida", 60.0, 30.0, date(2026, 12, 2), toplu_indirim_orani=0.15)
        self.assertEqual(kayit.satis_id, "T-10")
        self.assertEqual(kayit.hasat_id, "H-10")
        self.assertEqual(kayit.alici_adi, "Anadolu Gida")
        self.assertEqual(kayit.miktar_kg, 60.0)
        self.assertEqual(kayit.birim_fiyat, 30.0)
        self.assertEqual(kayit.durum, "offered")
        self.assertTrue(kayit.teklif_mi())
        self.assertEqual(kayit.toplu_indirim_orani, 0.15)

    def test_perakende_satis_pazar_yeri_ve_tezgah(self) -> None:
        kayit = PerakendeSatis("P-10", "H-11", "Erva Arinc", 15.0, 40.0, "2026-12-04", pazar_yeri="Cankaya Pazari", tezgah_ucreti=25.0)
        self.assertEqual(kayit.pazar_yeri, "Cankaya Pazari")
        self.assertEqual(kayit.tezgah_ucreti, 25.0)
        self.assertEqual(kayit.satis_tarihi, date(2026, 12, 4))

    def test_sozlesmeli_satis_fiyat_ve_kod(self) -> None:
        kayit = SozlesmeliSatis("S-10", "H-12", "Ege Tarim", 50.0, 45.0, "2026-12-05", sozlesme_fiyati=42.0, sozlesme_kodu="SZL-2026-01")
        self.assertEqual(kayit.sozlesme_fiyati, 42.0)
        self.assertEqual(kayit.sozlesme_kodu, "SZL-2026-01")
        self.assertIn("SZL-2026-01", kayit.ozet_bilgi())

    def test_gecersiz_satis_id_ve_hasat_id(self) -> None:
        with self.assertRaises(ValueError):
            PerakendeSatis("", "H-1", "Alici", 5.0, 10.0, "2026-12-01")
        with self.assertRaises(ValueError):
            PerakendeSatis("S-1", "", "Alici", 5.0, 10.0, "2026-12-01")
        with self.assertRaises(ValueError):
            PerakendeSatis("S-1", "H-1", "   ", 5.0, 10.0, "2026-12-01")

    def test_gecersiz_miktar_ve_birim_fiyat(self) -> None:
        with self.assertRaises(ValueError):
            PerakendeSatis("S-1", "H-1", "Alici", 0.0, 10.0, "2026-12-01")
        with self.assertRaises(ValueError):
            PerakendeSatis("S-1", "H-1", "Alici", -4.0, 10.0, "2026-12-01")
        with self.assertRaises(ValueError):
            PerakendeSatis("S-1", "H-1", "Alici", 5.0, 0.0, "2026-12-01")
        with self.assertRaises(ValueError):
            PerakendeSatis("S-1", "H-1", "Alici", 5.0, -12.0, "2026-12-01")

    def test_gecersiz_durum_ve_parametre_sinirlari(self) -> None:
        with self.assertRaises(ValueError):
            PerakendeSatis("S-1", "H-1", "Alici", 5.0, 10.0, "2026-12-01", durum="hatali")
        with self.assertRaises(ValueError):
            ToptanSatis("T-1", "H-1", "Alici", 5.0, 10.0, "2026-12-01", toplu_indirim_orani=1.0)
        with self.assertRaises(ValueError):
            ToptanSatis("T-1", "H-1", "Alici", 5.0, 10.0, "2026-12-01", toplu_indirim_orani=-0.1)
        with self.assertRaises(ValueError):
            SozlesmeliSatis("C-1", "H-1", "Alici", 5.0, 10.0, "2026-12-01", sozlesme_fiyati=-5.0)
        with self.assertRaises(ValueError):
            PerakendeSatis("P-1", "H-1", "Alici", 5.0, 10.0, "2026-12-01", pazar_yeri="")


class DurumGecisiTesti(unittest.TestCase):
    def test_onay_ve_teslim_akisi(self) -> None:
        kayit = PerakendeSatis("D-1", "H-1", "Erva Arinc", 10.0, 25.0, "2026-12-03")
        kayit.satisi_onayla()
        self.assertEqual(kayit.durum, "confirmed")
        self.assertTrue(kayit.onaylandi_mi())
        kayit.satisi_teslim_et()
        self.assertEqual(kayit.durum, "delivered")
        self.assertTrue(kayit.teslim_edildi_mi())

    def test_teslim_edilmis_satis_iptal_edilemez(self) -> None:
        depo = SatisDeposu()
        depo.satis_teklifi_olustur("retail", "D-2", "H-2", "Erva Arinc", 8.0, 30.0, "2026-12-04")
        depo.satisi_onayla_ve_teslim_et("D-2")
        with self.assertRaises(ValueError):
            depo.satisi_iptal_et("D-2")

    def test_iptal_edilmis_satis_onaylanamaz_ve_teslim_edilemez(self) -> None:
        kayit = ToptanSatis("D-3", "H-3", "Firma X", 20.0, 40.0, "2026-12-05")
        kayit.satisi_iptal_et()
        self.assertTrue(kayit.iptal_edildi_mi())
        with self.assertRaises(ValueError):
            kayit.satisi_onayla()
        with self.assertRaises(ValueError):
            kayit.satisi_teslim_et()

    def test_teslim_edilmis_satis_tekrar_teslim_edilemez(self) -> None:
        kayit = SozlesmeliSatis("D-4", "H-4", "Firma Y", 12.0, 50.0, "2026-12-06")
        kayit.satisi_teslim_et()
        with self.assertRaises(ValueError):
            kayit.satisi_teslim_et()
        with self.assertRaises(ValueError):
            kayit.satisi_onayla()

    def test_gecerli_durum_listesi_sinif_metodu(self) -> None:
        durumlar = SatisTemeli.gecerli_durumlari_getir()
        self.assertIn("offered", durumlar)
        self.assertIn("confirmed", durumlar)
        self.assertIn("delivered", durumlar)
        self.assertIn("cancelled", durumlar)


class TutarHesapTesti(unittest.TestCase):
    def test_toptan_perakende_sozlesmeli_tutarlar(self) -> None:
        t = ToptanSatis("T-1", "H-1", "A1", 100.0, 20.0, "2026-12-02", toplu_indirim_orani=0.10)
        p = PerakendeSatis("P-1", "H-2", "A2", 10.0, 30.0, "2026-12-03", pazar_yeri="Merkez", tezgah_ucreti=15.0)
        s = SozlesmeliSatis("S-1", "H-3", "A3", 20.0, 50.0, "2026-12-04", sozlesme_fiyati=35.0)
        self.assertEqual(t.ham_tutar_hesapla(), 2000.0)
        self.assertEqual(t.indirim_tutari_hesapla(), 200.0)
        self.assertEqual(t.toplam_tutar_hesapla(), 1800.0)
        self.assertEqual(p.toplam_tutar_hesapla(), 315.0)
        self.assertEqual(s.toplam_tutar_hesapla(), 700.0)

    def test_esik_degeri_asan_tutarda_yuzde_bes_indirim(self) -> None:
        t = ToptanSatis("T-2", "H-4", "Buyuk Alici", 100.0, 30.0, "2026-12-05", toplu_indirim_orani=0.0, esik_indirim_aktif=True, esik_tutari=2000.0)
        self.assertEqual(t.toplam_tutar_hesapla(), 2850.0)
        t_alt = ToptanSatis("T-3", "H-5", "Kucuk Alici", 50.0, 30.0, "2026-12-05", toplu_indirim_orani=0.0, esik_indirim_aktif=True, esik_tutari=2000.0)
        self.assertEqual(t_alt.toplam_tutar_hesapla(), 1500.0)

    def test_cok_bicimli_ozet_ve_sozluk_donusumu(self) -> None:
        nesneler: list[SatisTemeli] = [
            ToptanSatis("M-1", "H-1", "Alici 1", 10.0, 20.0, "2026-12-01"),
            PerakendeSatis("M-2", "H-2", "Alici 2", 5.0, 40.0, "2026-12-02"),
            SozlesmeliSatis("M-3", "H-3", "Alici 3", 8.0, 30.0, "2026-12-03", sozlesme_fiyati=25.0),
        ]
        ozet_listesi = [n.ozet_bilgi() for n in nesneler]
        self.assertEqual(len(ozet_listesi), 3)
        self.assertEqual(nesneler[2].sozluge_cevir()["toplam_tutar"], 200.0)
        self.assertEqual(nesneler[2].kilogram_basina_gelir(), 25.0)


class RepositoryTesti(unittest.TestCase):
    def setUp(self) -> None:
        self.depo = SatisDeposu()
        self.depo.satis_teklifi_olustur("toptan", "K-1", "H-100", "Erva Arinc", 40.0, 25.0, "2026-12-02", toplu_indirim_orani=0.10)
        self.depo.satis_teklifi_olustur("perakende", "K-2", "H-101", "Erva Arinc", 10.0, 50.0, "2026-12-05", pazar_yeri="Merkez")
        self.depo.satis_teklifi_olustur("sozlesmeli", "K-3", "H-102", "Anadolu Gida", 20.0, 60.0, "2026-12-08", sozlesme_fiyati=55.0)
        self.depo.satisi_iptal_et("K-2")

    def test_kayit_ekleme_ve_tekrar_engeli(self) -> None:
        self.assertEqual(self.depo.kayit_sayisi(), 3)
        mevcut = self.depo.id_ile_bul("K-1")
        self.assertIsNotNone(mevcut)
        with self.assertRaises(ValueError):
            self.depo.ekle(mevcut)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            self.depo.ekle("gecersiz")  # type: ignore[arg-type]

    def test_alici_ve_hasat_filtreleme(self) -> None:
        erva_satis = self.depo.aliciya_gore_satis_listele("erva")
        self.assertEqual(len(erva_satis), 2)
        self.assertEqual(self.depo.alici_bazinda_toplam_tutar("Erva Arinc"), 900.0)
        self.assertEqual(self.depo.alici_bazinda_toplam_tutar("Erva Arinc", iptalleri_haric_tut=False), 1400.0)
        hasat_kayit = self.depo.hasat_id_ile_filtrele("H-102")
        self.assertEqual(len(hasat_kayit), 1)
        toptan_kayit = self.depo.sinif_turune_gore_filtrele(ToptanSatis)
        self.assertEqual(len(toptan_kayit), 1)

    def test_tarih_araligi_ve_gelir_raporu(self) -> None:
        aralik = self.depo.tarih_araligina_gore_filtrele("2026-12-01", "2026-12-06")
        self.assertEqual(len(aralik), 2)
        with self.assertRaises(ValueError):
            self.depo.tarih_araligina_gore_filtrele("2026-12-09", "2026-12-01")
        rapor = self.depo.donemsel_gelir_raporu_uret("2026-12-01", "2026-12-10")
        self.assertEqual(rapor["satis_sayisi"], 2)
        self.assertEqual(rapor["toplam_gelir"], 2000.0)
        ozet = self.depo.alici_ozet_raporu("Anadolu Gida")
        self.assertEqual(ozet["toplam_tutar"], 1100.0)

    def test_silme_ve_demo_senaryosu(self) -> None:
        self.assertTrue(self.depo.sil("K-3"))
        self.assertFalse(self.depo.sil("K-3"))
        self.assertEqual(self.depo.kayit_sayisi(), 2)
        demo_sonuc = demo_calistir()
        self.assertEqual(demo_sonuc["kayit_sayisi"], 3)


class EkSenaryoTestleri(unittest.TestCase):
    def test_ek_dogrulama_1(self) -> None:
        s = ToptanSatis('VT-1', 'VH-1', 'Alici-1', 6.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((6 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_2(self) -> None:
        s = PerakendeSatis('VP-2', 'VH-2', 'Alici-2', 5.0, 15.0, '2026-12-04', pazar_yeri='Pazar-2', tezgah_ucreti=5.0)
        beklenen = round((5 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_3(self) -> None:
        s = SozlesmeliSatis('VS-3', 'VH-3', 'Alici-3', 7.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((7 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_4(self) -> None:
        s = ToptanSatis('VT-4', 'VH-4', 'Alici-4', 9.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((9 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_5(self) -> None:
        s = PerakendeSatis('VP-5', 'VH-5', 'Alici-5', 8.0, 15.0, '2026-12-04', pazar_yeri='Pazar-5', tezgah_ucreti=5.0)
        beklenen = round((8 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_6(self) -> None:
        s = SozlesmeliSatis('VS-6', 'VH-6', 'Alici-6', 10.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((10 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_7(self) -> None:
        s = ToptanSatis('VT-7', 'VH-7', 'Alici-7', 12.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((12 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_8(self) -> None:
        s = PerakendeSatis('VP-8', 'VH-8', 'Alici-8', 11.0, 15.0, '2026-12-04', pazar_yeri='Pazar-8', tezgah_ucreti=5.0)
        beklenen = round((11 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_9(self) -> None:
        s = SozlesmeliSatis('VS-9', 'VH-9', 'Alici-9', 13.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((13 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_10(self) -> None:
        s = ToptanSatis('VT-10', 'VH-10', 'Alici-10', 15.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((15 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_11(self) -> None:
        s = PerakendeSatis('VP-11', 'VH-11', 'Alici-11', 14.0, 15.0, '2026-12-04', pazar_yeri='Pazar-11', tezgah_ucreti=5.0)
        beklenen = round((14 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_12(self) -> None:
        s = SozlesmeliSatis('VS-12', 'VH-12', 'Alici-12', 16.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((16 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_13(self) -> None:
        s = ToptanSatis('VT-13', 'VH-13', 'Alici-13', 18.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((18 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_14(self) -> None:
        s = PerakendeSatis('VP-14', 'VH-14', 'Alici-14', 17.0, 15.0, '2026-12-04', pazar_yeri='Pazar-14', tezgah_ucreti=5.0)
        beklenen = round((17 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_15(self) -> None:
        s = SozlesmeliSatis('VS-15', 'VH-15', 'Alici-15', 19.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((19 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_16(self) -> None:
        s = ToptanSatis('VT-16', 'VH-16', 'Alici-16', 21.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((21 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_17(self) -> None:
        s = PerakendeSatis('VP-17', 'VH-17', 'Alici-17', 20.0, 15.0, '2026-12-04', pazar_yeri='Pazar-17', tezgah_ucreti=5.0)
        beklenen = round((20 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_18(self) -> None:
        s = SozlesmeliSatis('VS-18', 'VH-18', 'Alici-18', 22.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((22 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_19(self) -> None:
        s = ToptanSatis('VT-19', 'VH-19', 'Alici-19', 24.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((24 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_20(self) -> None:
        s = PerakendeSatis('VP-20', 'VH-20', 'Alici-20', 23.0, 15.0, '2026-12-04', pazar_yeri='Pazar-20', tezgah_ucreti=5.0)
        beklenen = round((23 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_21(self) -> None:
        s = SozlesmeliSatis('VS-21', 'VH-21', 'Alici-21', 25.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((25 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_22(self) -> None:
        s = ToptanSatis('VT-22', 'VH-22', 'Alici-22', 27.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((27 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_23(self) -> None:
        s = PerakendeSatis('VP-23', 'VH-23', 'Alici-23', 26.0, 15.0, '2026-12-04', pazar_yeri='Pazar-23', tezgah_ucreti=5.0)
        beklenen = round((26 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_24(self) -> None:
        s = SozlesmeliSatis('VS-24', 'VH-24', 'Alici-24', 28.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((28 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_25(self) -> None:
        s = ToptanSatis('VT-25', 'VH-25', 'Alici-25', 30.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((30 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_26(self) -> None:
        s = PerakendeSatis('VP-26', 'VH-26', 'Alici-26', 29.0, 15.0, '2026-12-04', pazar_yeri='Pazar-26', tezgah_ucreti=5.0)
        beklenen = round((29 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_27(self) -> None:
        s = SozlesmeliSatis('VS-27', 'VH-27', 'Alici-27', 31.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((31 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_28(self) -> None:
        s = ToptanSatis('VT-28', 'VH-28', 'Alici-28', 33.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((33 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_29(self) -> None:
        s = PerakendeSatis('VP-29', 'VH-29', 'Alici-29', 32.0, 15.0, '2026-12-04', pazar_yeri='Pazar-29', tezgah_ucreti=5.0)
        beklenen = round((32 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_30(self) -> None:
        s = SozlesmeliSatis('VS-30', 'VH-30', 'Alici-30', 34.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((34 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_31(self) -> None:
        s = ToptanSatis('VT-31', 'VH-31', 'Alici-31', 36.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((36 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_32(self) -> None:
        s = PerakendeSatis('VP-32', 'VH-32', 'Alici-32', 35.0, 15.0, '2026-12-04', pazar_yeri='Pazar-32', tezgah_ucreti=5.0)
        beklenen = round((35 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_33(self) -> None:
        s = SozlesmeliSatis('VS-33', 'VH-33', 'Alici-33', 37.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((37 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_34(self) -> None:
        s = ToptanSatis('VT-34', 'VH-34', 'Alici-34', 39.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((39 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_35(self) -> None:
        s = PerakendeSatis('VP-35', 'VH-35', 'Alici-35', 38.0, 15.0, '2026-12-04', pazar_yeri='Pazar-35', tezgah_ucreti=5.0)
        beklenen = round((38 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_36(self) -> None:
        s = SozlesmeliSatis('VS-36', 'VH-36', 'Alici-36', 40.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((40 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_37(self) -> None:
        s = ToptanSatis('VT-37', 'VH-37', 'Alici-37', 42.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((42 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_38(self) -> None:
        s = PerakendeSatis('VP-38', 'VH-38', 'Alici-38', 41.0, 15.0, '2026-12-04', pazar_yeri='Pazar-38', tezgah_ucreti=5.0)
        beklenen = round((41 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_39(self) -> None:
        s = SozlesmeliSatis('VS-39', 'VH-39', 'Alici-39', 43.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((43 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_40(self) -> None:
        s = ToptanSatis('VT-40', 'VH-40', 'Alici-40', 45.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((45 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_41(self) -> None:
        s = PerakendeSatis('VP-41', 'VH-41', 'Alici-41', 44.0, 15.0, '2026-12-04', pazar_yeri='Pazar-41', tezgah_ucreti=5.0)
        beklenen = round((44 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_42(self) -> None:
        s = SozlesmeliSatis('VS-42', 'VH-42', 'Alici-42', 46.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((46 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_43(self) -> None:
        s = ToptanSatis('VT-43', 'VH-43', 'Alici-43', 48.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((48 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_44(self) -> None:
        s = PerakendeSatis('VP-44', 'VH-44', 'Alici-44', 47.0, 15.0, '2026-12-04', pazar_yeri='Pazar-44', tezgah_ucreti=5.0)
        beklenen = round((47 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_45(self) -> None:
        s = SozlesmeliSatis('VS-45', 'VH-45', 'Alici-45', 49.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((49 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_46(self) -> None:
        s = ToptanSatis('VT-46', 'VH-46', 'Alici-46', 51.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((51 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_47(self) -> None:
        s = PerakendeSatis('VP-47', 'VH-47', 'Alici-47', 50.0, 15.0, '2026-12-04', pazar_yeri='Pazar-47', tezgah_ucreti=5.0)
        beklenen = round((50 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_48(self) -> None:
        s = SozlesmeliSatis('VS-48', 'VH-48', 'Alici-48', 52.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((52 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_49(self) -> None:
        s = ToptanSatis('VT-49', 'VH-49', 'Alici-49', 54.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((54 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_50(self) -> None:
        s = PerakendeSatis('VP-50', 'VH-50', 'Alici-50', 53.0, 15.0, '2026-12-04', pazar_yeri='Pazar-50', tezgah_ucreti=5.0)
        beklenen = round((53 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_51(self) -> None:
        s = SozlesmeliSatis('VS-51', 'VH-51', 'Alici-51', 55.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((55 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_52(self) -> None:
        s = ToptanSatis('VT-52', 'VH-52', 'Alici-52', 57.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((57 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_53(self) -> None:
        s = PerakendeSatis('VP-53', 'VH-53', 'Alici-53', 56.0, 15.0, '2026-12-04', pazar_yeri='Pazar-53', tezgah_ucreti=5.0)
        beklenen = round((56 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_54(self) -> None:
        s = SozlesmeliSatis('VS-54', 'VH-54', 'Alici-54', 58.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((58 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_55(self) -> None:
        s = ToptanSatis('VT-55', 'VH-55', 'Alici-55', 60.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((60 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_56(self) -> None:
        s = PerakendeSatis('VP-56', 'VH-56', 'Alici-56', 59.0, 15.0, '2026-12-04', pazar_yeri='Pazar-56', tezgah_ucreti=5.0)
        beklenen = round((59 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_57(self) -> None:
        s = SozlesmeliSatis('VS-57', 'VH-57', 'Alici-57', 61.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((61 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_58(self) -> None:
        s = ToptanSatis('VT-58', 'VH-58', 'Alici-58', 63.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((63 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_59(self) -> None:
        s = PerakendeSatis('VP-59', 'VH-59', 'Alici-59', 62.0, 15.0, '2026-12-04', pazar_yeri='Pazar-59', tezgah_ucreti=5.0)
        beklenen = round((62 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_60(self) -> None:
        s = SozlesmeliSatis('VS-60', 'VH-60', 'Alici-60', 64.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((64 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_61(self) -> None:
        s = ToptanSatis('VT-61', 'VH-61', 'Alici-61', 66.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((66 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_62(self) -> None:
        s = PerakendeSatis('VP-62', 'VH-62', 'Alici-62', 65.0, 15.0, '2026-12-04', pazar_yeri='Pazar-62', tezgah_ucreti=5.0)
        beklenen = round((65 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_63(self) -> None:
        s = SozlesmeliSatis('VS-63', 'VH-63', 'Alici-63', 67.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((67 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_64(self) -> None:
        s = ToptanSatis('VT-64', 'VH-64', 'Alici-64', 69.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((69 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_65(self) -> None:
        s = PerakendeSatis('VP-65', 'VH-65', 'Alici-65', 68.0, 15.0, '2026-12-04', pazar_yeri='Pazar-65', tezgah_ucreti=5.0)
        beklenen = round((68 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_66(self) -> None:
        s = SozlesmeliSatis('VS-66', 'VH-66', 'Alici-66', 70.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((70 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_67(self) -> None:
        s = ToptanSatis('VT-67', 'VH-67', 'Alici-67', 72.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((72 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_68(self) -> None:
        s = PerakendeSatis('VP-68', 'VH-68', 'Alici-68', 71.0, 15.0, '2026-12-04', pazar_yeri='Pazar-68', tezgah_ucreti=5.0)
        beklenen = round((71 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_69(self) -> None:
        s = SozlesmeliSatis('VS-69', 'VH-69', 'Alici-69', 73.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((73 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_70(self) -> None:
        s = ToptanSatis('VT-70', 'VH-70', 'Alici-70', 75.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((75 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_71(self) -> None:
        s = PerakendeSatis('VP-71', 'VH-71', 'Alici-71', 74.0, 15.0, '2026-12-04', pazar_yeri='Pazar-71', tezgah_ucreti=5.0)
        beklenen = round((74 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_72(self) -> None:
        s = SozlesmeliSatis('VS-72', 'VH-72', 'Alici-72', 76.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((76 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_73(self) -> None:
        s = ToptanSatis('VT-73', 'VH-73', 'Alici-73', 78.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((78 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_74(self) -> None:
        s = PerakendeSatis('VP-74', 'VH-74', 'Alici-74', 77.0, 15.0, '2026-12-04', pazar_yeri='Pazar-74', tezgah_ucreti=5.0)
        beklenen = round((77 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_75(self) -> None:
        s = SozlesmeliSatis('VS-75', 'VH-75', 'Alici-75', 79.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((79 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_76(self) -> None:
        s = ToptanSatis('VT-76', 'VH-76', 'Alici-76', 81.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((81 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_77(self) -> None:
        s = PerakendeSatis('VP-77', 'VH-77', 'Alici-77', 80.0, 15.0, '2026-12-04', pazar_yeri='Pazar-77', tezgah_ucreti=5.0)
        beklenen = round((80 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_78(self) -> None:
        s = SozlesmeliSatis('VS-78', 'VH-78', 'Alici-78', 82.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((82 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_79(self) -> None:
        s = ToptanSatis('VT-79', 'VH-79', 'Alici-79', 84.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((84 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_80(self) -> None:
        s = PerakendeSatis('VP-80', 'VH-80', 'Alici-80', 83.0, 15.0, '2026-12-04', pazar_yeri='Pazar-80', tezgah_ucreti=5.0)
        beklenen = round((83 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_81(self) -> None:
        s = SozlesmeliSatis('VS-81', 'VH-81', 'Alici-81', 85.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((85 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_82(self) -> None:
        s = ToptanSatis('VT-82', 'VH-82', 'Alici-82', 87.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((87 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_83(self) -> None:
        s = PerakendeSatis('VP-83', 'VH-83', 'Alici-83', 86.0, 15.0, '2026-12-04', pazar_yeri='Pazar-83', tezgah_ucreti=5.0)
        beklenen = round((86 * 15.0) + 5.0, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_84(self) -> None:
        s = SozlesmeliSatis('VS-84', 'VH-84', 'Alici-84', 88.0, 30.0, '2026-12-05', sozlesme_fiyati=25.0)
        beklenen = round((88 * 25.0), 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_85(self) -> None:
        s = ToptanSatis('VT-85', 'VH-85', 'Alici-85', 90.0, 20.0, '2026-12-03', toplu_indirim_orani=0.10)
        beklenen = round((90 * 20.0) * 0.90, 2)
        self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    def test_ek_dogrulama_86(self) -> None:
            s = PerakendeSatis('VP-86', 'VH-86', 'Alici-86', 89.0, 15.0, '2026-12-04', pazar_yeri='Pazar-86', tezgah_ucreti=5.0)
            beklenen = round((89 * 15.0) + 5.0, 2)
            self.assertEqual(s.toplam_tutar_hesapla(), beklenen)
    
    
    if __name__ == '__main__':
        unittest.main()