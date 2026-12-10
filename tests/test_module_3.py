# tests/test_module_3.py
import unittest
from app.modules.module_3.base import BaseClass3
from app.modules.module_3.implementations import SiloStorage, ColdStorage, DryStorage
from app.modules.module_3.repository import HarvestRepository


class TestBaseClass3Behaviors(unittest.TestCase):
    # soyut sinif dogrudan orneklenememeli, bunu kontrol edelim
    def test_base_sinif_dogrudan_uretilemez(self):
        with self.assertRaises(TypeError):
            BaseClass3(1, 1, "Bugday", 100.0, "A", "stored")

    # alt sinif uzerinden base ozelliklerini ve varsayilan degerleri test edelim
    def test_base_varsayilan_ve_ozel_alanlar(self):
        kayit = SiloStorage(101, 5, "Arpa", 1500.0, "A", "stored", "Silo A", 1, 5000.0)
        self.assertEqual(kayit.hasat_id, 101)
        self.assertEqual(kayit.parsel_id, 5)
        self.assertEqual(kayit.urun_adi, "Arpa")
        self.assertEqual(kayit.miktar_kg, 1500.0)
        self.assertEqual(kayit.kalite, "A")
        self.assertEqual(kayit.durum, "stored")
        self.assertEqual(kayit.depo_konumu, "Silo A")
        self.assertEqual(kayit.gun_sayisi, 1)
        self.assertEqual(kayit.aciklama, "Standart Kayit")

    # urun adi setter bosluk temizleme ve hatali deger kontrolu
    def test_urun_adi_setter_ve_bosluk_temizleme(self):
        kayit = SiloStorage(102, 5, "Misir", 1200.0, "B", "stored", "Silo B", 2, 4000.0)
        self.assertEqual(kayit.urun_adi, "Misir")
        kayit.urun_adi = "  Yulaf  "
        self.assertEqual(kayit.urun_adi, "Yulaf")
        with self.assertRaises(ValueError):
            kayit.urun_adi = ""
        with self.assertRaises(ValueError):
            kayit.urun_adi = "    "

    # parsel id setter sinir testleri
    def test_parsel_id_setter_hatalari(self):
        kayit = SiloStorage(103, 2, "Bugday", 500.0, "A", "stored", "Silo 1", 1, 3000.0)
        kayit.parsel_id = 8
        self.assertEqual(kayit.parsel_id, 8)
        with self.assertRaises(ValueError):
            kayit.parsel_id = 0
        with self.assertRaises(ValueError):
            kayit.parsel_id = -15

    # miktar setter ve miktar_guncelle metodunu deneyelim
    def test_miktar_setter_ve_guncelleme(self):
        kayit = SiloStorage(104, 3, "Bugday", 1000.0, "A", "stored", "Silo 1", 1, 5000.0)
        kayit.miktar_kg = 250.5
        self.assertEqual(kayit.miktar_kg, 250.5)
        kayit.miktar_guncelle(149.5)
        self.assertEqual(kayit.miktar_kg, 400.0)
        kayit.miktar_guncelle(-100.0)
        self.assertEqual(kayit.miktar_kg, 300.0)
        with self.assertRaises(ValueError):
            kayit.miktar_kg = -1.0
        with self.assertRaises(ValueError):
            kayit.miktar_guncelle(-500.0)

    # kalite degerleri ve kaliteli_mi kontrolu
    def test_kalite_setter_ve_kaliteli_mi(self):
        kayit = SiloStorage(105, 4, "Bugday", 800.0, "A", "stored", "Silo 2", 2, 4000.0)
        self.assertTrue(kayit.kaliteli_mi())
        kayit.kalite = "B"
        self.assertTrue(kayit.kaliteli_mi())
        kayit.kalite = "C"
        self.assertFalse(kayit.kaliteli_mi())
        kayit.kalite = "D"
        self.assertFalse(kayit.kaliteli_mi())
        with self.assertRaises(ValueError):
            kayit.kalite = "E"
        with self.assertRaises(ValueError):
            kayit.kalite = "a"

    # durum setter, durum_guncelle, bozulmus_mu ve satisa_hazir_mi
    def test_durum_ve_satis_uygunluk_metotlari(self):
        kayit = SiloStorage(106, 4, "Bugday", 800.0, "A", "stored", "Silo 2", 2, 4000.0)
        self.assertTrue(kayit.satisa_hazir_mi())
        self.assertFalse(kayit.bozulmus_mu())
        kayit.durum_guncelle("spoiled")
        self.assertEqual(kayit.durum, "spoiled")
        self.assertTrue(kayit.bozulmus_mu())
        self.assertFalse(kayit.satisa_hazir_mi())
        kayit.durum_guncelle("sold")
        self.assertEqual(kayit.durum, "sold")
        self.assertFalse(kayit.satisa_hazir_mi())
        kayit.durum_guncelle("recorded")
        self.assertEqual(kayit.durum, "recorded")
        with self.assertRaises(ValueError):
            kayit.durum = "unknown"

    # depo konumu, gun sayisi ve aciklama alanlari
    def test_konum_gun_ve_aciklama_metotlari(self):
        kayit = SiloStorage(107, 6, "Cavdar", 600.0, "B", "stored", "Ana Depo", 3, 2000.0, 0.0)
        kayit.aciklama = "Ilk parti"
        kayit.depo_konumu = "Yan Depo"
        self.assertEqual(kayit.depo_konumu, "Yan Depo")
        with self.assertRaises(ValueError):
            kayit.depo_konumu = ""
        kayit.gun_ilerlet(4)
        self.assertEqual(kayit.gun_sayisi, 5)
        with self.assertRaises(ValueError):
            kayit.gun_ilerlet(-2)
        with self.assertRaises(ValueError):
            kayit.gun_sayisi = -1
        kayit.aciklama = "Guncel not"
        self.assertEqual(kayit.aciklama, "Guncel not")

    # ozet_getir ve bilgi_sozlugu_getir cikti kontrolu
    def test_ozet_ve_bilgi_sozlugu(self):
        kayit = SiloStorage(108, 7, "Bugday", 500.0, "A", "stored", "Silo 3", 3, 3000.0, 0.0)
        kayit.aciklama = "Test notu"
        ozet = kayit.ozet_getir()
        self.assertIn("108", ozet)
        self.assertIn("Bugday", ozet)
        self.assertIn("500.0", ozet)
        self.assertIn("Silo 3", ozet)
        bilgi = kayit.bilgi_sozlugu_getir()
        self.assertEqual(bilgi["hasat_id"], 108)
        self.assertEqual(bilgi["parsel_id"], 7)
        self.assertEqual(bilgi["urun_adi"], "Bugday")
        self.assertEqual(bilgi["miktar_kg"], 500.0)
        self.assertEqual(bilgi["kalite"], "A")
        self.assertEqual(bilgi["durum"], "stored")
        self.assertEqual(bilgi["depo_konumu"], "Silo 3")
        self.assertEqual(bilgi["gun_sayisi"], 1)
        self.assertEqual(bilgi["aciklama"], "Test notu")


class TestSiloStorageDetayli(unittest.TestCase):
    # silo kalan kapasite ve doluluk guncelleme senaryolari
    def test_silo_kalan_kapasite_ve_doluluk(self):
        silo = SiloStorage(201, 10, "Bugday", 2000.0, "A", "stored", "Silo 1", 1, 8000.0)
        self.assertEqual(silo.kalan_kapasite_kg(), 6000.0)
        silo.doluluk_guncelle()
        self.assertEqual(silo.doluluk_orani, 25.0)
        silo.miktar_kg = 9000.0
        self.assertFalse(silo.kapasiteyi_kontrol_et())
        self.assertEqual(silo.kalan_kapasite_kg(), 0.0)
        silo.doluluk_guncelle()
        self.assertEqual(silo.doluluk_orani, 112.5)

    # silo_bilgisi_getir format dogrulama
    def test_silo_bilgisi_getir(self):
        silo = SiloStorage(202, 11, "Arpa", 1000.0, "B", "stored", "Silo 2", 2, 4000.0)
        silo.doluluk_guncelle()
        bilgi = silo.silo_bilgisi_getir()
        self.assertIn("Silo #2", bilgi)
        self.assertIn("3000.0", bilgi)
        self.assertIn("25.0", bilgi)

    # silo kalite fiyatlarinin farkli miktarlarla testi
    def test_silo_farkli_miktar_hesaplari(self):
        silo_a = SiloStorage(203, 12, "Bugday", 400.0, "A", "stored", "Silo 3", 3, 2000.0)
        silo_b = SiloStorage(204, 13, "Arpa", 250.0, "B", "stored", "Silo 4", 4, 2000.0)
        silo_c = SiloStorage(205, 14, "Misir", 300.0, "C", "stored", "Silo 5", 5, 2000.0)
        silo_d = SiloStorage(206, 15, "Cavdar", 150.0, "D", "stored", "Silo 6", 6, 2000.0)
        self.assertEqual(silo_a.depo_degeri_hesapla(), 9000.0)
        self.assertEqual(silo_b.depo_degeri_hesapla(), 4500.0)
        self.assertEqual(silo_c.depo_degeri_hesapla(), 4500.0)
        self.assertEqual(silo_d.depo_degeri_hesapla(), 1500.0)

    # silo setter sinir degerleri
    def test_silo_setter_sinirlari(self):
        silo = SiloStorage(207, 16, "Bugday", 500.0, "A", "stored", "Silo 7", 7, 2000.0)
        silo.silo_numarasi = 12
        silo.kapasite_limiti_kg = 10000.0
        silo.doluluk_orani = 0.0
        self.assertEqual(silo.silo_numarasi, 12)
        self.assertEqual(silo.kapasite_limiti_kg, 10000.0)
        self.assertEqual(silo.doluluk_orani, 0.0)
        silo.doluluk_orani = 100.0
        self.assertEqual(silo.doluluk_orani, 100.0)
        with self.assertRaises(ValueError):
            silo.silo_numarasi = -1
        with self.assertRaises(ValueError):
            silo.kapasite_limiti_kg = 0.0
        with self.assertRaises(ValueError):
            silo.doluluk_orani = -0.1
        with self.assertRaises(ValueError):
            silo.doluluk_orani = 100.1

    # tam dolu silo ve sifir miktar senaryolari
    def test_silo_tam_dolu_ve_bos_senaryolar(self):
        silo = SiloStorage(208, 17, "Bugday", 5000.0, "A", "stored", "Silo 8", 8, 5000.0)
        self.assertTrue(silo.kapasiteyi_kontrol_et())
        self.assertEqual(silo.kalan_kapasite_kg(), 0.0)
        silo.doluluk_guncelle()
        self.assertEqual(silo.doluluk_orani, 100.0)
        silo.miktar_kg = 0.0
        silo.doluluk_guncelle()
        self.assertEqual(silo.doluluk_orani, 0.0)
        self.assertEqual(silo.depo_degeri_hesapla(), 0.0)
        self.assertFalse(silo.satisa_hazir_mi())


class TestColdStorageDetayli(unittest.TestCase):
    # sogutma maliyeti hesaplama ve jenerator durumu
    def test_cold_sogutma_maliyeti_ve_guvenlik(self):
        cold = ColdStorage(301, 20, "Elma", 500.0, "A", "stored", "Soguk 1", 3.5, 2.5, True)
        self.assertEqual(cold.sogutma_maliyeti_hesapla(), 1250.0)
        self.assertTrue(cold.sicaklik_uygun_mu())
        self.assertTrue(cold.guvenli_calisiyor_mu())
        cold.jenerator_aktif_mi = False
        self.assertFalse(cold.jenerator_aktif_mi)
        self.assertFalse(cold.guvenli_calisiyor_mu())

    # sicaklik uygunluk sinir degerleri (0.0 ve 6.0 dahil)
    def test_cold_sicaklik_sinirlari(self):
        cold = ColdStorage(302, 21, "Uzum", 400.0, "A", "stored", "Soguk 2", 0.0, 1.0, True)
        self.assertTrue(cold.sicaklik_uygun_mu())
        cold.sicaklik_c = 6.0
        self.assertTrue(cold.sicaklik_uygun_mu())
        cold.sicaklik_c = -0.5
        self.assertFalse(cold.sicaklik_uygun_mu())
        cold.sicaklik_c = 6.5
        self.assertFalse(cold.sicaklik_uygun_mu())

    # kaliteye gore net deger hesaplari
    def test_cold_kalite_net_degerleri(self):
        c_a = ColdStorage(303, 22, "Kiraz", 100.0, "A", "stored", "Soguk 3", 2.0, 5.0)
        c_b = ColdStorage(304, 23, "Armut", 100.0, "B", "stored", "Soguk 3", 2.0, 5.0)
        c_c = ColdStorage(305, 24, "Erik", 100.0, "C", "stored", "Soguk 3", 2.0, 5.0)
        c_d = ColdStorage(306, 25, "Seftali", 100.0, "D", "stored", "Soguk 3", 2.0, 5.0)
        self.assertEqual(c_a.depo_degeri_hesapla(), 4000.0)
        self.assertEqual(c_b.depo_degeri_hesapla(), 3000.0)
        self.assertEqual(c_c.depo_degeri_hesapla(), 2000.0)
        self.assertEqual(c_d.depo_degeri_hesapla(), 1500.0)

    # cold setter hatali deger testleri
    def test_cold_hatali_degerler(self):
        cold = ColdStorage(307, 26, "Incir", 250.0, "B", "stored", "Soguk 4", 4.0, 1.0)
        cold.sicaklik_c = -25.0
        self.assertEqual(cold.sicaklik_c, -25.0)
        cold.sicaklik_c = 35.0
        self.assertEqual(cold.sicaklik_c, 35.0)
        cold.kg_basina_sogutma_maliyeti = 0.0
        self.assertEqual(cold.kg_basina_sogutma_maliyeti, 0.0)
        with self.assertRaises(ValueError):
            cold.sicaklik_c = -25.1
        with self.assertRaises(ValueError):
            cold.sicaklik_c = 35.1
        with self.assertRaises(ValueError):
            cold.kg_basina_sogutma_maliyeti = -0.01

    # sogutma gideri yuksek oldugunda sifir donme ve jenerator degisimi
    def test_cold_yuksek_maliyet_ve_jenerator(self):
        cold = ColdStorage(308, 27, "Visne", 150.0, "C", "stored", "Soguk 5", 1.5, 30.0, True)
        self.assertEqual(cold.sogutma_maliyeti_hesapla(), 4500.0)
        self.assertEqual(cold.depo_degeri_hesapla(), 0.0)
        cold.jenerator_aktif_mi = 0
        self.assertFalse(cold.jenerator_aktif_mi)
        cold.jenerator_aktif_mi = 1
        self.assertTrue(cold.jenerator_aktif_mi)


class TestDryStorageDetayli(unittest.TestCase):
    # nem ve havalandirma alt metotlarinin ayri ayri testi
    def test_dry_nem_ve_havalandirma_kontrolleri(self):
        dry = DryStorage(401, 30, "Mercimek", 1000.0, "A", "stored", "Kuru 1", 5, 60.0, True)
        self.assertTrue(dry.nem_uygun_mu())
        self.assertTrue(dry.havalandirma_yeterli_mi())
        self.assertTrue(dry.kuru_mu())
        self.assertTrue(dry.ilaclandi_mi)
        dry.maksimum_nem = 60.1
        self.assertFalse(dry.nem_uygun_mu())
        self.assertFalse(dry.kuru_mu())
        dry.maksimum_nem = 55.0
        dry.havalandirma_skoru = 4
        self.assertFalse(dry.havalandirma_yeterli_mi())
        self.assertFalse(dry.kuru_mu())

    # dry kalite fiyatlandirma testleri
    def test_dry_fiyat_hesaplamalari(self):
        d_a = DryStorage(402, 31, "Nohut", 500.0, "A", "stored", "Kuru 2", 7, 45.0)
        d_b = DryStorage(403, 32, "Fasulye", 500.0, "B", "stored", "Kuru 2", 7, 45.0)
        d_c = DryStorage(404, 33, "Bezelye", 500.0, "C", "stored", "Kuru 2", 7, 45.0)
        d_d = DryStorage(405, 34, "Bakla", 500.0, "D", "stored", "Kuru 2", 7, 45.0)
        self.assertEqual(d_a.depo_degeri_hesapla(), 8000.0)
        self.assertEqual(d_b.depo_degeri_hesapla(), 7000.0)
        self.assertEqual(d_c.depo_degeri_hesapla(), 5500.0)
        self.assertEqual(d_d.depo_degeri_hesapla(), 4500.0)

    # dry setter sinirlari ve ilaclandi_mi guncelleme
    def test_dry_setter_sinirlari(self):
        dry = DryStorage(406, 35, "Pirinc", 600.0, "A", "stored", "Kuru 3", 8, 50.0, False)
        dry.havalandirma_skoru = 1
        self.assertEqual(dry.havalandirma_skoru, 1)
        dry.havalandirma_skoru = 10
        self.assertEqual(dry.havalandirma_skoru, 10)
        dry.maksimum_nem = 0.0
        self.assertEqual(dry.maksimum_nem, 0.0)
        dry.maksimum_nem = 100.0
        self.assertEqual(dry.maksimum_nem, 100.0)
        dry.ilaclandi_mi = True
        self.assertTrue(dry.ilaclandi_mi)
        with self.assertRaises(ValueError):
            dry.havalandirma_skoru = 0
        with self.assertRaises(ValueError):
            dry.havalandirma_skoru = 11
        with self.assertRaises(ValueError):
            dry.maksimum_nem = -0.1
        with self.assertRaises(ValueError):
            dry.maksimum_nem = 100.1

    # havalandirma 5 ve nem 60 sinir degerleri
    def test_dry_esik_degerler(self):
        dry = DryStorage(407, 36, "Dane Misir", 750.0, "B", "stored", "Kuru 4", 5, 60.0, False)
        self.assertTrue(dry.nem_uygun_mu())
        self.assertTrue(dry.havalandirma_yeterli_mi())
        self.assertTrue(dry.kuru_mu())
        dry.havalandirma_skoru = 9
        dry.maksimum_nem = 35.5
        self.assertTrue(dry.kuru_mu())
        self.assertEqual(dry.depo_degeri_hesapla(), 10500.0)


class TestHarvestRepositoryDetayli(unittest.TestCase):
    # her testten once temiz bir repository olusturalim
    def setUp(self):
        self.repo = HarvestRepository()
        self.silo = SiloStorage(1, 10, "Bugday", 1000.0, "A", "stored", "Silo 1", 1, 5000.0)
        self.cold = ColdStorage(2, 20, "Elma", 500.0, "B", "stored", "Soguk 1", 3.0, 2.0)
        self.dry = DryStorage(3, 30, "Kirmizi Mercimek", 800.0, "C", "spoiled", "Kuru 1", 6, 52.0)
        self.repo.hasat_ekle(self.silo)
        self.repo.hasat_ekle(self.cold)
        self.repo.hasat_ekle(self.dry)

    # ekleme, kopya liste ve hatali ekleme kontrolleri
    def test_ekleme_ve_kopya_liste(self):
        self.assertEqual(self.repo.toplam_kayit_sayisi(), 3)
        liste = self.repo.kayitlar
        self.assertEqual(len(liste), 3)
        liste.clear()
        self.assertEqual(self.repo.toplam_kayit_sayisi(), 3)
        with self.assertRaises(TypeError):
            self.repo.hasat_ekle("gecersiz_kayit")
        with self.assertRaises(ValueError):
            ayni_id = SiloStorage(1, 11, "Arpa", 200.0, "A", "stored", "Silo 2", 2, 3000.0)
            self.repo.hasat_ekle(ayni_id)

    # id ile bulma ve silme senaryolari
    def test_id_ile_bul_ve_sil(self):
        bulunan = self.repo.id_ile_bul(2)
        self.assertIsNotNone(bulunan)
        self.assertEqual(bulunan.urun_adi, "Elma")
        self.assertIsNone(self.repo.id_ile_bul(999))
        self.assertTrue(self.repo.hasat_sil(2))
        self.assertFalse(self.repo.hasat_sil(2))
        self.assertEqual(self.repo.toplam_kayit_sayisi(), 2)

    # arama ve filtreleme metotlarinin testi
    def test_arama_ve_filtreleme_metotlari(self):
        mercimek_sonuc = self.repo.urun_ismine_gore_ara("MERCIMEK")
        self.assertEqual(len(mercimek_sonuc), 1)
        self.assertEqual(mercimek_sonuc[0].hasat_id, 3)
        with self.assertRaises(ValueError):
            self.repo.urun_ismine_gore_ara("   ")

        parsel_sonuc = self.repo.parsel_id_ile_filtrele(20)
        self.assertEqual(len(parsel_sonuc), 1)
        self.assertEqual(parsel_sonuc[0].urun_adi, "Elma")
        with self.assertRaises(ValueError):
            self.repo.parsel_id_ile_filtrele(0)

        a_kalite = self.repo.kaliteye_gore_filtrele("A")
        self.assertEqual(len(a_kalite), 1)
        self.assertEqual(a_kalite[0].hasat_id, 1)
        with self.assertRaises(ValueError):
            self.repo.kaliteye_gore_filtrele("Z")

        spoiled_list = self.repo.duruma_gore_filtrele("spoiled")
        self.assertEqual(len(spoiled_list), 1)
        self.assertEqual(spoiled_list[0].hasat_id, 3)
        with self.assertRaises(ValueError):
            self.repo.duruma_gore_filtrele("hatali_durum")

        konum_sonuc = self.repo.konuma_gore_filtrele("soguk")
        self.assertEqual(len(konum_sonuc), 1)
        self.assertEqual(konum_sonuc[0].hasat_id, 2)
        with self.assertRaises(ValueError):
            self.repo.konuma_gore_filtrele("")

    # kaliteli, bozuk ve satisa hazir kayit sorgulari
    def test_ozel_liste_sorgulari(self):
        kaliteliler = self.repo.kaliteli_urunleri_getir()
        self.assertEqual(len(kaliteliler), 2)
        bozuklar = self.repo.bozulmus_kayitlari_getir()
        self.assertEqual(len(bozuklar), 1)
        self.assertEqual(bozuklar[0].hasat_id, 3)
        satisa_hazir = self.repo.satisa_hazir_kayitlari_getir()
        self.assertEqual(len(satisa_hazir), 2)

    # toplam miktar, toplam deger, guncelleme ve rapor testleri
    def test_toplamlar_guncelleme_ve_rapor(self):
        self.assertEqual(self.repo.toplam_miktar_kg_hesapla(), 2300.0)
        self.assertEqual(self.repo.toplam_depo_degeri_hesapla(), 47800.0)

        self.assertTrue(self.repo.miktar_guncelle_by_id(1, 500.0))
        self.assertEqual(self.silo.miktar_kg, 1500.0)
        self.assertFalse(self.repo.miktar_guncelle_by_id(999, 100.0))

        self.assertTrue(self.repo.durum_guncelle_by_id(2, "sold"))
        self.assertEqual(self.cold.durum, "sold")
        self.assertFalse(self.repo.durum_guncelle_by_id(999, "sold"))

        rapor = self.repo.ozet_rapor_olustur()
        self.assertEqual(len(rapor), 3)
        self.assertIn("TL", rapor[0])

        self.repo.tum_kayitlari_temizle()
        self.assertEqual(self.repo.toplam_kayit_sayisi(), 0)
        self.assertEqual(self.repo.toplam_miktar_kg_hesapla(), 0.0)
        self.assertEqual(self.repo.toplam_depo_degeri_hesapla(), 0.0)


class TestEntegrasyonSenaryolari(unittest.TestCase):
    # ayni parselde birden fazla urun oldugunda filtreleme sonucu
    def test_ayni_parselde_coklu_kayit(self):
        repo = HarvestRepository()
        k1 = SiloStorage(501, 77, "Bugday", 1200.0, "A", "stored", "Silo A", 1, 5000.0)
        k2 = DryStorage(502, 77, "Arpa", 800.0, "B", "stored", "Kuru A", 7, 45.0)
        k3 = ColdStorage(503, 88, "Elma", 400.0, "A", "stored", "Soguk A", 2.0, 1.5)
        repo.hasat_ekle(k1)
        repo.hasat_ekle(k2)
        repo.hasat_ekle(k3)
        parsel_77 = repo.parsel_id_ile_filtrele(77)
        self.assertEqual(len(parsel_77), 2)
        self.assertEqual(repo.toplam_miktar_kg_hesapla(), 2400.0)

    # kayit silindikten sonra toplam deger ve kayit sayisinin guncellenmesi
    def test_silme_sonrasi_toplam_tutarlilik(self):
        repo = HarvestRepository()
        s1 = SiloStorage(601, 90, "Bugday", 200.0, "A", "stored", "Silo 1", 1, 2000.0)
        s2 = DryStorage(602, 91, "Mercimek", 200.0, "A", "stored", "Kuru 1", 6, 50.0)
        repo.hasat_ekle(s1)
        repo.hasat_ekle(s2)
        self.assertEqual(repo.toplam_depo_degeri_hesapla(), 7700.0)
        self.assertTrue(repo.hasat_sil(601))
        self.assertEqual(repo.toplam_kayit_sayisi(), 1)
        self.assertEqual(repo.toplam_depo_degeri_hesapla(), 3200.0)

    # bos repository uzerinde sorgu ve hesaplama davranislari
    def test_bos_depo_islemleri(self):
        repo = HarvestRepository()
        self.assertEqual(repo.toplam_kayit_sayisi(), 0)
        self.assertEqual(repo.toplam_miktar_kg_hesapla(), 0.0)
        self.assertEqual(repo.toplam_depo_degeri_hesapla(), 0.0)
        self.assertEqual(repo.kaliteli_urunleri_getir(), [])
        self.assertEqual(repo.bozulmus_kayitlari_getir(), [])
        self.assertEqual(repo.satisa_hazir_kayitlari_getir(), [])
        self.assertEqual(repo.ozet_rapor_olustur(), [])
        self.assertFalse(repo.hasat_sil(1))
        self.assertIsNone(repo.id_ile_bul(1))


class TestEkSenaryolarVeRaporlama(unittest.TestCase):
    # birden fazla kalite harfini sirayla sorgulama ve toplama
    def test_coklu_kalite_filtreleme_ve_agirlik(self):
        repo = HarvestRepository()
        s1 = SiloStorage(701, 110, "Bugday", 1200.0, "A", "stored", "Silo 1", 1, 5000.0)
        s2 = SiloStorage(702, 111, "Arpa", 800.0, "B", "stored", "Silo 2", 2, 5000.0)
        c1 = ColdStorage(703, 112, "Elma", 600.0, "A", "stored", "Soguk 1", 2.5, 1.5)
        d1 = DryStorage(704, 113, "Nohut", 900.0, "D", "stored", "Kuru 1", 7, 45.0)
        repo.hasat_ekle(s1)
        repo.hasat_ekle(s2)
        repo.hasat_ekle(c1)
        repo.hasat_ekle(d1)
        a_kayitlari = repo.kaliteye_gore_filtrele("A")
        b_kayitlari = repo.kaliteye_gore_filtrele("B")
        d_kayitlari = repo.kaliteye_gore_filtrele("D")
        self.assertEqual(len(a_kayitlari), 2)
        self.assertEqual(len(b_kayitlari), 1)
        self.assertEqual(len(d_kayitlari), 1)
        self.assertEqual(repo.toplam_miktar_kg_hesapla(), 3500.0)

    # durum filtrelerinin tum gecerli seceneklerle kontrolu
    def test_tum_durum_filtreleri(self):
        repo = HarvestRepository()
        k_rec = SiloStorage(710, 120, "Bugday", 300.0, "A", "recorded", "Silo 1", 1, 2000.0)
        k_sto = ColdStorage(711, 121, "Armut", 400.0, "B", "stored", "Soguk 1", 3.0, 1.0)
        k_spo = DryStorage(712, 122, "Mercimek", 500.0, "C", "spoiled", "Kuru 1", 4, 70.0)
        k_sld = SiloStorage(713, 123, "Misir", 600.0, "A", "sold", "Silo 2", 2, 3000.0)
        repo.hasat_ekle(k_rec)
        repo.hasat_ekle(k_sto)
        repo.hasat_ekle(k_spo)
        repo.hasat_ekle(k_sld)
        self.assertEqual(len(repo.duruma_gore_filtrele("recorded")), 1)
        self.assertEqual(len(repo.duruma_gore_filtrele("stored")), 1)
        self.assertEqual(len(repo.duruma_gore_filtrele("spoiled")), 1)
        self.assertEqual(len(repo.duruma_gore_filtrele("sold")), 1)
        self.assertEqual(len(repo.satisa_hazir_kayitlari_getir()), 1)
        self.assertEqual(len(repo.bozulmus_kayitlari_getir()), 1)

    # ardisik miktar ekleme ve cikarma islemlerinde deger degisimi
    def test_ardisik_miktar_islemleri_ve_deger(self):
        silo = SiloStorage(720, 130, "Bugday", 500.0, "A", "stored", "Silo 3", 3, 4000.0)
        self.assertEqual(silo.depo_degeri_hesapla(), 11250.0)
        silo.miktar_guncelle(500.0)
        self.assertEqual(silo.miktar_kg, 1000.0)
        self.assertEqual(silo.depo_degeri_hesapla(), 22500.0)
        silo.miktar_guncelle(-250.0)
        self.assertEqual(silo.miktar_kg, 750.0)
        self.assertEqual(silo.depo_degeri_hesapla(), 16875.0)
        silo.doluluk_guncelle()
        self.assertEqual(silo.doluluk_orani, 18.75)

    # soguk depoda farkli sogutma maliyetleri ile net deger testi
    def test_cold_farkli_maliyet_senaryolari(self):
        c1 = ColdStorage(730, 140, "Elma", 1000.0, "A", "stored", "Soguk 2", 2.0, 10.0)
        self.assertEqual(c1.depo_degeri_hesapla(), 35000.0)
        c1.kg_basina_sogutma_maliyeti = 45.0
        self.assertEqual(c1.depo_degeri_hesapla(), 0.0)
        c1.kg_basina_sogutma_maliyeti = 60.0
        self.assertEqual(c1.depo_degeri_hesapla(), 0.0)

    # dry storage ilacli ve ilacsiz kayitlarin rapor ve konum kontrolu
    def test_dry_ilac_ve_konum_filtreleme(self):
        repo = HarvestRepository()
        d1 = DryStorage(740, 150, "Nohut", 400.0, "A", "stored", "Dogu Kuru Ambar", 8, 40.0, True)
        d2 = DryStorage(741, 151, "Fasulye", 300.0, "B", "stored", "Bati Kuru Ambar", 6, 50.0, False)
        repo.hasat_ekle(d1)
        repo.hasat_ekle(d2)
        self.assertTrue(d1.ilaclandi_mi)
        self.assertFalse(d2.ilaclandi_mi)
        dogu_kayit = repo.konuma_gore_filtrele("Dogu")
        bati_kayit = repo.konuma_gore_filtrele("bati")
        self.assertEqual(len(dogu_kayit), 1)
        self.assertEqual(len(bati_kayit), 1)
        self.assertEqual(dogu_kayit[0].hasat_id, 740)
        self.assertEqual(bati_kayit[0].hasat_id, 741)

    # repository uzerinden guncelleme ve silme sonrasi ozet rapor tutarliligi
    def test_guncelleme_silme_ve_ozet_rapor_akisi(self):
        repo = HarvestRepository()
        s1 = SiloStorage(750, 160, "Bugday", 600.0, "A", "stored", "Silo 1", 1, 3000.0)
        c1 = ColdStorage(751, 161, "Kiraz", 200.0, "A", "stored", "Soguk 1", 1.0, 2.0)
        repo.hasat_ekle(s1)
        repo.hasat_ekle(c1)
        self.assertTrue(repo.miktar_guncelle_by_id(750, 400.0))
        self.assertEqual(s1.miktar_kg, 1000.0)
        self.assertTrue(repo.durum_guncelle_by_id(751, "spoiled"))
        self.assertEqual(c1.durum, "spoiled")
        rapor_once = repo.ozet_rapor_olustur()
        self.assertEqual(len(rapor_once), 2)
        self.assertTrue(repo.hasat_sil(750))
        rapor_sonra = repo.ozet_rapor_olustur()
        self.assertEqual(len(rapor_sonra), 1)
        self.assertIn("751", rapor_sonra[0])

    # hatali id ve tip durumlarinda repository guvenligi
    def test_repository_hatali_girdi_kontrolleri(self):
        repo = HarvestRepository()
        with self.assertRaises(TypeError):
            repo.hasat_ekle(12345)
        with self.assertRaises(TypeError):
            repo.hasat_ekle(None)
        with self.assertRaises(ValueError):
            repo.parsel_id_ile_filtrele(-5)
        with self.assertRaises(ValueError):
            repo.urun_ismine_gore_ara("")
        with self.assertRaises(ValueError):
            repo.konuma_gore_filtrele("   ")
        with self.assertRaises(ValueError):
            repo.kaliteye_gore_filtrele("X")
        with self.assertRaises(ValueError):
            repo.duruma_gore_filtrele("invalid")
        self.assertFalse(repo.miktar_guncelle_by_id(888, 50.0))
        self.assertFalse(repo.durum_guncelle_by_id(888, "stored"))
        self.assertFalse(repo.hasat_sil(888))

    # tum depo tiplerinin ortak kalitim ve ozellik erisimi
    def test_polimorfizm_ve_base_sinif_kalitimi(self):
        kayitlar = [
            SiloStorage(760, 170, "Bugday", 500.0, "A", "stored", "Silo 1", 1, 2500.0),
            ColdStorage(761, 171, "Elma", 300.0, "B", "stored", "Soguk 1", 4.0, 2.0),
            DryStorage(762, 172, "Mercimek", 400.0, "C", "stored", "Kuru 1", 6, 50.0),
        ]
        for kayit in kayitlar:
            self.assertIsInstance(kayit, BaseClass3)
            self.assertGreaterEqual(kayit.depo_degeri_hesapla(), 0.0)
            self.assertIsInstance(kayit.ozet_getir(), str)
            self.assertIsInstance(kayit.bilgi_sozlugu_getir(), dict)


class TestSinirVeKombinasyonSenaryolari(unittest.TestCase):
    # birden fazla silonun kapasite ve doluluk oranlarini karsilastirma
    def test_coklu_silo_doluluk_karsilastirma(self):
        s1 = SiloStorage(801, 201, "Bugday", 1500.0, "A", "stored", "Silo 1", 1, 6000.0)
        s2 = SiloStorage(802, 202, "Arpa", 3000.0, "B", "stored", "Silo 2", 2, 6000.0)
        s3 = SiloStorage(803, 203, "Misir", 6000.0, "C", "stored", "Silo 3", 3, 6000.0)
        s1.doluluk_guncelle()
        s2.doluluk_guncelle()
        s3.doluluk_guncelle()
        self.assertEqual(s1.doluluk_orani, 25.0)
        self.assertEqual(s2.doluluk_orani, 50.0)
        self.assertEqual(s3.doluluk_orani, 100.0)
        self.assertEqual(s1.kalan_kapasite_kg(), 4500.0)
        self.assertEqual(s2.kalan_kapasite_kg(), 3000.0)
        self.assertEqual(s3.kalan_kapasite_kg(), 0.0)

    # farkli soguk depolarda guvenli calisma ve maliyet toplamlari
    def test_coklu_soguk_depo_maliyet_ve_guvenlik(self):
        c1 = ColdStorage(810, 210, "Elma", 400.0, "A", "stored", "Soguk A", 2.0, 3.0, True)
        c2 = ColdStorage(811, 211, "Armut", 300.0, "B", "stored", "Soguk B", 8.0, 2.0, True)
        c3 = ColdStorage(812, 212, "Kiraz", 200.0, "A", "stored", "Soguk C", 4.0, 4.0, False)
        self.assertTrue(c1.guvenli_calisiyor_mu())
        self.assertFalse(c2.guvenli_calisiyor_mu())
        self.assertFalse(c3.guvenli_calisiyor_mu())
        self.assertEqual(c1.sogutma_maliyeti_hesapla(), 1200.0)
        self.assertEqual(c2.sogutma_maliyeti_hesapla(), 600.0)
        self.assertEqual(c3.sogutma_maliyeti_hesapla(), 800.0)

    # kuru depoda nem ve havalandirma kombinasyonlari
    def test_kuru_depo_kombinasyon_matrisi(self):
        d_uygun = DryStorage(820, 220, "Mercimek", 500.0, "A", "stored", "Kuru 1", 7, 45.0, True)
        d_nem_yuksek = DryStorage(821, 221, "Nohut", 500.0, "A", "stored", "Kuru 2", 7, 65.0, True)
        d_hava_dusuk = DryStorage(822, 222, "Fasulye", 500.0, "A", "stored", "Kuru 3", 3, 45.0, True)
        d_ikisi_kotu = DryStorage(823, 223, "Pirinc", 500.0, "A", "stored", "Kuru 4", 2, 75.0, False)
        self.assertTrue(d_uygun.kuru_mu())
        self.assertFalse(d_nem_yuksek.kuru_mu())
        self.assertFalse(d_hava_dusuk.kuru_mu())
        self.assertFalse(d_ikisi_kotu.kuru_mu())

    # urun isminde kismi eslesme ve birden fazla sonuc donmesi
    def test_kismi_urun_adi_arama(self):
        repo = HarvestRepository()
        u1 = SiloStorage(830, 230, "Kirmizi Bugday", 700.0, "A", "stored", "Silo 1", 1, 3000.0)
        u2 = SiloStorage(831, 231, "Beyaz Bugday", 800.0, "B", "stored", "Silo 2", 2, 3000.0)
        u3 = DryStorage(832, 232, "Yesil Mercimek", 600.0, "A", "stored", "Kuru 1", 6, 50.0)
        repo.hasat_ekle(u1)
        repo.hasat_ekle(u2)
        repo.hasat_ekle(u3)
        bugdaylar = repo.urun_ismine_gore_ara("bugday")
        self.assertEqual(len(bugdaylar), 2)
        mercimekler = repo.urun_ismine_gore_ara("mercimek")
        self.assertEqual(len(mercimekler), 1)
        yoklar = repo.urun_ismine_gore_ara("findik")
        self.assertEqual(len(yoklar), 0)

    # durum guncelleme sonrasi satisa hazir ve bozulmus listelerinin degismesi
    def test_durum_degisimi_sonrasi_liste_guncelleme(self):
        repo = HarvestRepository()
        k1 = SiloStorage(840, 240, "Bugday", 900.0, "A", "stored", "Silo 1", 1, 3000.0)
        k2 = ColdStorage(841, 241, "Elma", 450.0, "A", "stored", "Soguk 1", 2.0, 1.5)
        repo.hasat_ekle(k1)
        repo.hasat_ekle(k2)
        self.assertEqual(len(repo.satisa_hazir_kayitlari_getir()), 2)
        self.assertEqual(len(repo.bozulmus_kayitlari_getir()), 0)
        repo.durum_guncelle_by_id(841, "spoiled")
        self.assertEqual(len(repo.satisa_hazir_kayitlari_getir()), 1)
        self.assertEqual(len(repo.bozulmus_kayitlari_getir()), 1)
        repo.durum_guncelle_by_id(840, "sold")
        self.assertEqual(len(repo.satisa_hazir_kayitlari_getir()), 0)

    # gun ilerletme ve bilgi sozlugunde guncel degerlerin gorunmesi
    def test_gun_ilerletme_ve_sozluk_senkronu(self):
        kayit = DryStorage(850, 250, "Nohut", 1200.0, "B", "stored", "Kuru 1", 7, 48.0, True)
        self.assertEqual(kayit.gun_sayisi, 1)
        kayit.gun_ilerlet(5)
        self.assertEqual(kayit.gun_sayisi, 6)
        kayit.gun_ilerlet(10)
        self.assertEqual(kayit.gun_sayisi, 16)
        sozluk = kayit.bilgi_sozlugu_getir()
        self.assertEqual(sozluk["gun_sayisi"], 16)
        self.assertEqual(sozluk["miktar_kg"], 1200.0)
        self.assertEqual(sozluk["kalite"], "B")

    # repository temizlendikten sonra yeni kayit ekleme akisi
    def test_temizleme_sonrasi_yeniden_kayit(self):
        repo = HarvestRepository()
        k1 = SiloStorage(860, 260, "Arpa", 500.0, "A", "stored", "Silo 1", 1, 2000.0)
        repo.hasat_ekle(k1)
        self.assertEqual(repo.toplam_kayit_sayisi(), 1)
        repo.tum_kayitlari_temizle()
        self.assertEqual(repo.toplam_kayit_sayisi(), 0)
        k2 = SiloStorage(860, 261, "Bugday", 750.0, "A", "stored", "Silo 2", 2, 2500.0)
        repo.hasat_ekle(k2)
        self.assertEqual(repo.toplam_kayit_sayisi(), 1)
        self.assertEqual(repo.id_ile_bul(860).urun_adi, "Bugday")

    # ozet rapor iceriginde urun adi, miktar ve deger bilgisinin yer almasi
    def test_ozet_rapor_icerik_dogrulama(self):
        repo = HarvestRepository()
        s1 = SiloStorage(870, 270, "Misir", 1000.0, "A", "stored", "Silo 1", 1, 4000.0)
        d1 = DryStorage(871, 271, "Bakla", 500.0, "B", "stored", "Kuru 1", 6, 50.0)
        repo.hasat_ekle(s1)
        repo.hasat_ekle(d1)
        rapor = repo.ozet_rapor_olustur()
        self.assertEqual(len(rapor), 2)
        self.assertIn("Misir", rapor[0])
        self.assertIn("22500.00 TL", rapor[0])
        self.assertIn("Bakla", rapor[1])
        self.assertIn("7000.00 TL", rapor[1])

    # hatali miktar azaltma durumunda mevcut miktarin bozulmamasi
    def test_hatali_miktar_azaltmada_state_korunumu(self):
        silo = SiloStorage(880, 280, "Bugday", 300.0, "A", "stored", "Silo 1", 1, 2000.0)
        with self.assertRaises(ValueError):
            silo.miktar_guncelle(-350.0)
        self.assertEqual(silo.miktar_kg, 300.0)
        self.assertEqual(silo.depo_degeri_hesapla(), 6750.0)


if __name__ == "__main__":
    unittest.main()