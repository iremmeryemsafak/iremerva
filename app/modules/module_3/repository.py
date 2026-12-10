# app/modules/module_3/repository.py
from typing import List, Optional
from app.modules.module_3.base import BaseClass3


class HarvestRepository:
    # hasat kayitlarini tek bir listede toplamak icin depo sinifi kurdum
    def __init__(self) -> None:
        # disaridan direkt liste degistirilmesin diye ozel tutuyorum
        self.__kayitlar: List[BaseClass3] = []

    # kopya liste donduruyorum ki disarida orijinal listeye mudahale olmasin
    @property
    def kayitlar(self) -> List[BaseClass3]:
        return list(self.__kayitlar)

    # yeni hasat eklerken tip ve ayni id kontrolu yapiyorum
    def hasat_ekle(self, kayit: BaseClass3) -> None:
        if not isinstance(kayit, BaseClass3):
            raise TypeError("Sadece BaseClass3 turevi hasat nesneleri eklenebilir!")
        for mevcut in self.__kayitlar:
            if mevcut.hasat_id == kayit.hasat_id:
                raise ValueError(f"Bu hasat ID zaten kayitli: {kayit.hasat_id}")
        self.__kayitlar.append(kayit)

    # verilen id ile kaydi listeden siler, bulursa True doner
    def hasat_sil(self, hasat_id: int) -> bool:
        for index, kayit in enumerate(self.__kayitlar):
            if kayit.hasat_id == hasat_id:
                del self.__kayitlar[index]
                return True
        return False

    # id ile kaydi bulmak icin yardimci arama metodu
    def id_ile_bul(self, hasat_id: int) -> Optional[BaseClass3]:
        for kayit in self.__kayitlar:
            if kayit.hasat_id == hasat_id:
                return kayit
        return None

    # urun isminin icinde gecenlere gore buyuk-kucuk harf duyarsiz arama
    def urun_ismine_gore_ara(self, urun_adi: str) -> List[BaseClass3]:
        if not urun_adi or not urun_adi.strip():
            raise ValueError("Aranacak urun adi bos olamaz!")
        aranan = urun_adi.strip().lower()
        return [kayit for kayit in self.__kayitlar if aranan in kayit.urun_adi.lower()]

    # belirli bir parsele ait tum hasatlari getirmek icin
    def parsel_id_ile_filtrele(self, parsel_id: int) -> List[BaseClass3]:
        if parsel_id <= 0:
            raise ValueError("Parsel ID pozitif olmalidir!")
        return [kayit for kayit in self.__kayitlar if kayit.parsel_id == parsel_id]

    # kalite harfine gore suzme yapiyorum
    def kaliteye_gore_filtrele(self, kalite: str) -> List[BaseClass3]:
        gecerli_kaliteler = ["A", "B", "C", "D"]
        if kalite not in gecerli_kaliteler:
            raise ValueError("Gecersiz kalite filtresi!")
        return [kayit for kayit in self.__kayitlar if kayit.kalite == kalite]

    # kayit durumuna gore filtreleme
    def duruma_gore_filtrele(self, durum: str) -> List[BaseClass3]:
        gecerli_durumlar = ["recorded", "stored", "spoiled", "sold"]
        if durum not in gecerli_durumlar:
            raise ValueError("Gecersiz durum filtresi!")
        return [kayit for kayit in self.__kayitlar if kayit.durum == durum]

    # depo konumuna gore arama yapiyorum
    def konuma_gore_filtrele(self, depo_konumu: str) -> List[BaseClass3]:
        if not depo_konumu or not depo_konumu.strip():
            raise ValueError("Depo konumu bos olamaz!")
        aranan_konum = depo_konumu.strip().lower()
        return [kayit for kayit in self.__kayitlar if aranan_konum in kayit.depo_konumu.lower()]

    # a ve b kalite urunleri tek seferde cekelim
    def kaliteli_urunleri_getir(self) -> List[BaseClass3]:
        return [kayit for kayit in self.__kayitlar if kayit.kaliteli_mi()]

    # bozulmus kayitlari ayri listelemek icin
    def bozulmus_kayitlari_getir(self) -> List[BaseClass3]:
        return [kayit for kayit in self.__kayitlar if kayit.bozulmus_mu()]

    # satisa uygun olanlari filtreliyorum
    def satisa_hazir_kayitlari_getir(self) -> List[BaseClass3]:
        return [kayit for kayit in self.__kayitlar if kayit.satisa_hazir_mi()]

    # depodaki toplam kayit adedi
    def toplam_kayit_sayisi(self) -> int:
        return len(self.__kayitlar)

    # tum kayitlarin toplam agirligini topluyorum
    def toplam_miktar_kg_hesapla(self) -> float:
        toplam = 0.0
        for kayit in self.__kayitlar:
            toplam += kayit.miktar_kg
        return toplam

    # her kaydin kendi depo_degeri_hesapla metodunu cagirip topluyorum
    def toplam_depo_degeri_hesapla(self) -> float:
        toplam_deger = 0.0
        for kayit in self.__kayitlar:
            toplam_deger += kayit.depo_degeri_hesapla()
        return toplam_deger

    # id vererek mevcut miktari artirip azaltmak icin
    def miktar_guncelle_by_id(self, hasat_id: int, ekstra_kg: float) -> bool:
        kayit = self.id_ile_bul(hasat_id)
        if kayit is None:
            return False
        kayit.miktar_guncelle(ekstra_kg)
        return True

    # id vererek kaydin durumunu guncelleme
    def durum_guncelle_by_id(self, hasat_id: int, yeni_durum: str) -> bool:
        kayit = self.id_ile_bul(hasat_id)
        if kayit is None:
            return False
        kayit.durum_guncelle(yeni_durum)
        return True

    # ekrana veya rapora basmak icin ozet satirlar uretiyorum
    def ozet_rapor_olustur(self) -> List[str]:
        rapor = []
        for kayit in self.__kayitlar:
            rapor.append(f"{kayit.ozet_getir()} | Deger: {kayit.depo_degeri_hesapla():.2f} TL")
        return rapor

    # tum kayitlari sifirlamak gerekirse
    def tum_kayitlari_temizle(self) -> None:
        self.__kayitlar.clear()