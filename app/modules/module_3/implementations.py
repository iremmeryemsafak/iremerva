# app/modules/module_3/implementations.py
from app.modules.module_3.base import BaseClass3

class SiloStorage(BaseClass3):
    def __init__(self, hasat_id: int, parsel_id: int, urun_adi: str, miktar_kg: float, kalite: str, durum: str, depo_konumu: str, silo_numarasi: int, kapasite_limiti_kg: float):
        super().__init__(hasat_id, parsel_id, urun_adi, miktar_kg, kalite, durum, depo_konumu)
        self.__silo_numarasi = silo_numarasi
        self.__kapasite_limiti_kg = kapasite_limiti_kg

    @property
    def silo_numarasi(self) -> int:
        return self.__silo_numarasi

    @silo_numarasi.setter
    def silo_numarasi(self, value: int):
        if value <= 0:
            raise ValueError("Silo numarası pozitif olmalıdır!")
        self.__silo_numarasi = value

    @property
    def kapasite_limiti_kg(self) -> float:
        return self.__kapasite_limiti_kg

    @kapasite_limiti_kg.setter
    def kapasite_limiti_kg(self, value: float):
        if value <= 0:
            raise ValueError("Kapasite limiti pozitif olmalıdır!")
        self.__kapasite_limiti_kg = value

    def depo_degeri_hesapla(self) -> float:
        birim_fiyat = 15.0
        if self.kalite == "A":
            birim_fiyat = 22.5
        elif self.kalite == "B":
            birim_fiyat = 18.0
        return self.miktar_kg * birim_fiyat

    def kapasiteyi_kontrol_et(self) -> bool:
        return self.miktar_kg <= self.__kapasite_limiti_kg


class ColdStorage(BaseClass3):
    def __init__(self, hasat_id: int, parsel_id: int, urun_adi: str, miktar_kg: float, kalite: str, durum: str, depo_konumu: str, sicaklik_c: float, kg_basina_sogutma_maliyeti: float):
        super().__init__(hasat_id, parsel_id, urun_adi, miktar_kg, kalite, durum, depo_konumu)
        self.__sicaklik_c = sicaklik_c
        self.__kg_basina_sogutma_maliyeti = kg_basina_sogutma_maliyeti

    @property
    def sicaklik_c(self) -> float:
        return self.__sicaklik_c

    @sicaklik_c.setter
    def sicaklik_c(self, value: float):
        if value < -10 or value > 25:
            raise ValueError("Geçersiz soğuk hava depo sıcaklığı!")
        self.__sicaklik_c = value

    @property
    def kg_basina_sogutma_maliyeti(self) -> float:
        return self.__kg_basina_sogutma_maliyeti

    @kg_basina_sogutma_maliyeti.setter
    def kg_basina_sogutma_maliyeti(self, value: float):
        if value < 0:
            raise ValueError("Soğutma maliyeti negatif olamaz!")
        self.__kg_basina_sogutma_maliyeti = value

    def depo_degeri_hesapla(self) -> float:
        birim_fiyat = 30.0
        if self.kalite == "A":
            birim_fiyat = 45.0
        elif self.kalite == "B":
            birim_fiyat = 35.0
        
        taban_deger = self.miktar_kg * birim_fiyat
        toplam_sogutma_gideri = self.miktar_kg * self.__kg_basina_sogutma_maliyeti
        return taban_deger - toplam_sogutma_gideri

    def sicaklik_uygun_mu(self) -> bool:
        return 0.0 <= self.__sicaklik_c <= 6.0


class DryStorage(BaseClass3):
    def __init__(self, hasat_id: int, parsel_id: int, urun_adi: str, miktar_kg: float, kalite: str, durum: str, depo_konumu: str, havalandirma_skoru: int, maksimum_nem: float):
        super().__init__(hasat_id, parsel_id, urun_adi, miktar_kg, kalite, durum, depo_konumu)
        self.__havalandirma_skoru = havalandirma_skoru
        self.__maksimum_nem = maksimum_nem

    @property
    def havalandirma_skoru(self) -> int:
        return self.__havalandirma_skoru

    @havalandirma_skoru.setter
    def havalandirma_skoru(self, value: int):
        if value < 1 or value > 10:
            raise ValueError("Havalandırma skoru 1 ile 10 arasında olmalıdır!")
        self.__havalandirma_skoru = value

    @property
    def maksimum_nem(self) -> float:
        return self.__maksimum_nem

    @maksimum_nem.setter
    def maksimum_nem(self, value: float):
        if value < 0 or value > 100:
            raise ValueError("Nem oranı 0 ile 100 arasında olmalıdır!")
        self.__maksimum_nem = value

    def depo_degeri_hesapla(self) -> float:
        birim_fiyat = 12.0
        if self.kalite == "A":
            birim_fiyat = 16.0
        elif self.kalite == "B":
            birim_fiyat = 14.0
        return self.miktar_kg * birim_fiyat

    def kuru_mu(self) -> bool:
        return self.__maksimum_nem <= 60.0