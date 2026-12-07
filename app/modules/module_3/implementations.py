# app/modules/module_3/implementations.py
from app.modules.module_3.base import BaseClass3

class SiloStorage(BaseClass3):
    def __init__(self, hasat_id: int, parsel_id: int, urun_adi: str, miktar_kg: float, kalite: str, durum: str, depo_konumu: str, silo_numarasi: int, kapasite_limiti_kg: float, doluluk_orani: float = 0.0):
        super().__init__(hasat_id, parsel_id, urun_adi, miktar_kg, kalite, durum, depo_konumu)
        self.__silo_numarasi = silo_numarasi
        self.__kapasite_limiti_kg = kapasite_limiti_kg
        self.__doluluk_orani = doluluk_orani

    @property
    def silo_numarasi(self) -> int:
        return self.__silo_numarasi

    @silo_numarasi.setter
    def silo_numarasi(self, value: int):
        if value <= 0:
            raise ValueError("Silo numarasi pozitif olmalidir!")
        self.__silo_numarasi = value

    @property
    def kapasite_limiti_kg(self) -> float:
        return self.__kapasite_limiti_kg

    @kapasite_limiti_kg.setter
    def kapasite_limiti_kg(self, value: float):
        if value <= 0:
            raise ValueError("Kapasite limiti pozitif olmalidir!")
        self.__kapasite_limiti_kg = value

    @property
    def doluluk_orani(self) -> float:
        return self.__doluluk_orani

    @doluluk_orani.setter
    def doluluk_orani(self, value: float):
        if value < 0 or value > 100:
            raise ValueError("Doluluk orani yuzde 0 ile 100 arasinda olmalidir!")
        self.__doluluk_orani = value

    def depo_degeri_hesapla(self) -> float:
        birim_fiyat = 15.0
        if self.kalite == "A":
            birim_fiyat = 22.5
        elif self.kalite == "B":
            birim_fiyat = 18.0
        elif self.kalite == "C":
            birim_fiyat = 15.0
        else:
            birim_fiyat = 10.0
        return self.miktar_kg * birim_fiyat

    def kapasiteyi_kontrol_et(self) -> bool:
        return self.miktar_kg <= self.__kapasite_limiti_kg

    def doluluk_guncelle(self) -> None:
        if self.__kapasite_limiti_kg > 0:
            self.__doluluk_orani = (self.miktar_kg / self.__kapasite_limiti_kg) * 100.0


class ColdStorage(BaseClass3):
    def __init__(self, hasat_id: int, parsel_id: int, urun_adi: str, miktar_kg: float, kalite: str, durum: str, depo_konumu: str, sicaklik_c: float, kg_basina_sogutma_maliyeti: float, jenerator_aktif_mi: bool = True):
        super().__init__(hasat_id, parsel_id, urun_adi, miktar_kg, kalite, durum, depo_konumu)
        self.__sicaklik_c = sicaklik_c
        self.__kg_basina_sogutma_maliyeti = kg_basina_sogutma_maliyeti
        self.__jenerator_aktif_mi = jenerator_aktif_mi

    @property
    def sicaklik_c(self) -> float:
        return self.__sicaklik_c

    @sicaklik_c.setter
    def sicaklik_c(self, value: float):
        if value < -25.0 or value > 35.0:
            raise ValueError("Sicaklik degeri izin verilen sinirlar disinda!")
        self.__sicaklik_c = value

    @property
    def kg_basina_sogutma_maliyeti(self) -> float:
        return self.__kg_basina_sogutma_maliyeti

    @kg_basina_sogutma_maliyeti.setter
    def kg_basina_sogutma_maliyeti(self, value: float):
        if value < 0:
            raise ValueError("Sogutma maliyeti negatif olamaz!")
        self.__kg_basina_sogutma_maliyeti = value

    @property
    def jenerator_aktif_mi(self) -> bool:
        return self.__jenerator_aktif_mi

    @jenerator_aktif_mi.setter
    def jenerator_aktif_mi(self, value: bool):
        self.__jenerator_aktif_mi = bool(value)

    def depo_degeri_hesapla(self) -> float:
        birim_fiyat = 30.0
        if self.kalite == "A":
            birim_fiyat = 45.0
        elif self.kalite == "B":
            birim_fiyat = 35.0
        elif self.kalite == "C":
            birim_fiyat = 25.0
        else:
            birim_fiyat = 20.0
        
        taban_deger = self.miktar_kg * birim_fiyat
        toplam_sogutma_gideri = self.miktar_kg * self.__kg_basina_sogutma_maliyeti
        net_deger = taban_deger - toplam_sogutma_gideri
        return net_deger if net_deger > 0 else 0.0

    def sicaklik_uygun_mu(self) -> bool:
        return 0.0 <= self.__sicaklik_c <= 6.0


class DryStorage(BaseClass3):
    def __init__(self, hasat_id: int, parsel_id: int, urun_adi: str, miktar_kg: float, kalite: str, durum: str, depo_konumu: str, havalandirma_skoru: int, maksimum_nem: float, ilaclandi_mi: bool = False):
        super().__init__(hasat_id, parsel_id, urun_adi, miktar_kg, kalite, durum, depo_konumu)
        self.__havalandirma_skoru = havalandirma_skoru
        self.__maksimum_nem = maksimum_nem
        self.__ilaclandi_mi = ilaclandi_mi

    @property
    def havalandirma_skoru(self) -> int:
        return self.__havalandirma_skoru

    @havalandirma_skoru.setter
    def havalandirma_skoru(self, value: int):
        if value < 1 or value > 10:
            raise ValueError("Havalandirma skoru 1 ile 10 arasinda olmalidir!")
        self.__havalandirma_skoru = value

    @property
    def maksimum_nem(self) -> float:
        return self.__maksimum_nem

    @maksimum_nem.setter
    def maksimum_nem(self, value: float):
        if value < 0.0 or value > 100.0:
            raise ValueError("Nem orani 0 ile 100 arasinda olmalidir!")
        self.__maksimum_nem = value

    @property
    def ilaclandi_mi(self) -> bool:
        return self.__ilaclandi_mi

    @ilaclandi_mi.setter
    def ilaclandi_mi(self, value: bool):
        self.__ilaclandi_mi = bool(value)

    def depo_degeri_hesapla(self) -> float:
        birim_fiyat = 12.0
        if self.kalite == "A":
            birim_fiyat = 16.0
        elif self.kalite == "B":
            birim_fiyat = 14.0
        elif self.kalite == "C":
            birim_fiyat = 11.0
        else:
            birim_fiyat = 9.0
        return self.miktar_kg * birim_fiyat

    def kuru_mu(self) -> bool:
        return self.__maksimum_nem <= 60.0 and self.__havalandirma_skoru >= 5