# app/modules/module_3/repository.py
from typing import List, Optional
from app.modules.module_3.base import BaseClass3


class HarvestRepository:
    def __init__(self) -> None:
        self.__kayitlar: List[BaseClass3] = []

    @property
    def kayitlar(self) -> List[BaseClass3]:
        return list(self.__kayitlar)

    def hasat_ekle(self, kayit: BaseClass3) -> None:
        if not isinstance(kayit, BaseClass3):
            raise TypeError("Sadece BaseClass3 turevi hasat nesneleri eklenebilir!")
        for mevcut in self.__kayitlar:
            if mevcut.hasat_id == kayit.hasat_id:
                raise ValueError(f"Bu hasat ID zaten kayitli: {kayit.hasat_id}")
        self.__kayitlar.append(kayit)

    def hasat_sil(self, hasat_id: int) -> bool:
        for index, kayit in enumerate(self.__kayitlar):
            if kayit.hasat_id == hasat_id:
                del self.__kayitlar[index]
                return True
        return False

    def id_ile_bul(self, hasat_id: int) -> Optional[BaseClass3]:
        for kayit in self.__kayitlar:
            if kayit.hasat_id == hasat_id:
                return kayit
        return None

    def urun_ismine_gore_ara(self, urun_adi: str) -> List[BaseClass3]:
        if not urun_adi or not urun_adi.strip():
            raise ValueError("Aranacak urun adi bos olamaz!")
        aranan = urun_adi.strip().lower()
        return [kayit for kayit in self.__kayitlar if aranan in kayit.urun_adi.lower()]

    def kaliteye_gore_filtrele(self, kalite: str) -> List[BaseClass3]:
        gecerli_kaliteler = ["A", "B", "C", "D"]
        if kalite not in gecerli_kaliteler:
            raise ValueError("Gecersiz kalite filtresi!")
        return [kayit for kayit in self.__kayitlar if kayit.kalite == kalite]

    def duruma_gore_filtrele(self, durum: str) -> List[BaseClass3]:
        gecerli_durumlar = ["recorded", "stored", "spoiled", "sold"]
        if durum not in gecerli_durumlar:
            raise ValueError("Gecersiz durum filtresi!")
        return [kayit for kayit in self.__kayitlar if kayit.durum == durum]

    def konuma_gore_filtrele(self, depo_konumu: str) -> List[BaseClass3]:
        if not depo_konumu or not depo_konumu.strip():
            raise ValueError("Depo konumu bos olamaz!")
        aranan_konum = depo_konumu.strip().lower()
        return [kayit for kayit in self.__kayitlar if aranan_konum in kayit.depo_konumu.lower()]

    def kaliteli_urunleri_getir(self) -> List[BaseClass3]:
        return [kayit for kayit in self.__kayitlar if kayit.kaliteli_mi()]

    def toplam_kayit_sayisi(self) -> int:
        return len(self.__kayitlar)

    def toplam_miktar_kg_hesapla(self) -> float:
        toplam = 0.0
        for kayit in self.__kayitlar:
            toplam += kayit.miktar_kg
        return toplam

    def toplam_depo_degeri_hesapla(self) -> float:
        toplam_deger = 0.0
        for kayit in self.__kayitlar:
            toplam_deger += kayit.depo_degeri_hesapla()
        return toplam_deger

    def miktar_guncelle_by_id(self, hasat_id: int, ekstra_kg: float) -> bool:
        kayit = self.id_ile_bul(hasat_id)
        if kayit is None:
            return False
        kayit.miktar_guncelle(ekstra_kg)
        return True

    def ozet_rapor_olustur(self) -> List[str]:
        rapor = []
        for kayit in self.__kayitlar:
            rapor.append(f"{kayit.ozet_getir()} | Deger: {kayit.depo_degeri_hesapla():.2f} TL")
        return rapor

    def tum_kayitlari_temizle(self) -> None:
        self.__kayitlar.clear()