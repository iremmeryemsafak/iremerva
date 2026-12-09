# app/modules/module_3/base.py
from abc import ABC, abstractmethod


class BaseClass3(ABC):
    # tum depo siniflarinin ortak alacagi temel hasat ozelliklerini burda topladim
    def __init__(self, hasat_id: int, parsel_id: int, urun_adi: str, miktar_kg: float, kalite: str, durum: str, depo_konumu: str = "Ana Depo", gun_sayisi: int = 1, aciklama: str = "Standart Kayit"):
        # disaridan direkt ezilmesin diye ozel degisken yaptim
        self.__hasat_id = hasat_id
        self.__parsel_id = parsel_id
        self.__urun_adi = urun_adi
        self.__miktar_kg = miktar_kg
        self.__kalite = kalite
        self.__durum = durum
        self.__depo_konumu = depo_konumu
        self.__gun_sayisi = gun_sayisi
        self.__aciklama = aciklama

    # hasat id degismemesi icin sadece okuma yapiyorum
    @property
    def hasat_id(self) -> int:
        return self.__hasat_id

    @property
    def parsel_id(self) -> int:
        return self.__parsel_id

    @parsel_id.setter
    def parsel_id(self, value: int):
        # parsel numarasi 0 veya eksi olamaz
        if value <= 0:
            raise ValueError("Parsel ID pozitif bir tamsayi olmalidir!")
        self.__parsel_id = value

    @property
    def urun_adi(self) -> str:
        return self.__urun_adi

    @urun_adi.setter
    def urun_adi(self, value: str):
        # bosluktan ibaret urun adi girilmesin diye strip kontrolu
        if not value or len(value.strip()) == 0:
            raise ValueError("Urun adi bos birakilamaz!")
        self.__urun_adi = value.strip()

    @property
    def miktar_kg(self) -> float:
        return self.__miktar_kg

    @miktar_kg.setter
    def miktar_kg(self, value: float):
        # kilogram eksi cikmasin
        if value < 0:
            raise ValueError("Hasat miktari negatif olamaz!")
        self.__miktar_kg = float(value)

    @property
    def kalite(self) -> str:
        return self.__kalite

    @kalite.setter
    def kalite(self, value: str):
        # kalite sadece belirlenen harflerden biri olabilir
        gecerli_kaliteler = ["A", "B", "C", "D"]
        if value not in gecerli_kaliteler:
            raise ValueError("Gecersiz kalite secimi! Sadece A, B, C, D olabilir.")
        self.__kalite = value

    @property
    def durum(self) -> str:
        return self.__durum

    @durum.setter
    def durum(self, value: str):
        # hatali durum yazilmasini engellemek icin liste kontrolu
        gecerli_durumlar = ["recorded", "stored", "spoiled", "sold"]
        if value not in gecerli_durumlar:
            raise ValueError("Gecersiz durum bilgisi!")
        self.__durum = value

    @property
    def depo_konumu(self) -> str:
        return self.__depo_konumu

    @depo_konumu.setter
    def depo_konumu(self, value: str):
        if not value:
            raise ValueError("Depo konumu bos olamaz!")
        self.__depo_konumu = value

    @property
    def gun_sayisi(self) -> int:
        return self.__gun_sayisi

    @gun_sayisi.setter
    def gun_sayisi(self, value: int):
        # depoda gecen gun eksi olamaz
        if value < 0:
            raise ValueError("Gun sayisi negatif olamaz!")
        self.__gun_sayisi = value

    @property
    def aciklama(self) -> str:
        return self.__aciklama

    @aciklama.setter
    def aciklama(self, value: str):
        self.__aciklama = value

    # a ve b kaliteleri ust sinif sayiyorum
    def kaliteli_mi(self) -> bool:
        return self.__kalite in ["A", "B"]

    # urun bozulmus mu hizlica bakmak icin
    def bozulmus_mu(self) -> bool:
        return self.__durum == "spoiled"

    # satisa uygunluk icin miktar ve durum kontrolu
    def satisa_hazir_mi(self) -> bool:
        if self.__durum != "stored":
            return False
        if self.__miktar_kg <= 0:
            return False
        return True

    # urun cikisi veya eklemesi yaparken mevcut miktari guncelliyorum
    def miktar_guncelle(self, ekstra_kg: float) -> None:
        if self.__miktar_kg + ekstra_kg < 0:
            raise ValueError("Islem sonrasi toplam miktar negatif olamaz!")
        self.__miktar_kg += ekstra_kg

    # yeni durum atarken setter uzerinden geciriyorum ki kontrol calissin
    def durum_guncelle(self, yeni_durum: str) -> None:
        self.durum = yeni_durum

    # depoda gecen gun sayisini ileri aliyorum
    def gun_ilerlet(self, eklenecek_gun: int = 1) -> None:
        if eklenecek_gun < 0:
            raise ValueError("Eklenecek gun sayisi negatif olamaz!")
        self.__gun_sayisi += eklenecek_gun

    # kaydi kisa metin halinde donduruyorum
    def ozet_getir(self) -> str:
        return f"Hasat ID: {self.__hasat_id} - Urun: {self.__urun_adi} - Miktar: {self.__miktar_kg} kg - Konum: {self.__depo_konumu}"

    # rapor veya log islerinde isime yarar diye sozluk formati ekledim
    def bilgi_sozlugu_getir(self) -> dict:
        return {
            "hasat_id": self.__hasat_id,
            "parsel_id": self.__parsel_id,
            "urun_adi": self.__urun_adi,
            "miktar_kg": self.__miktar_kg,
            "kalite": self.__kalite,
            "durum": self.__durum,
            "depo_konumu": self.__depo_konumu,
            "gun_sayisi": self.__gun_sayisi,
            "aciklama": self.__aciklama,
        }

    # her depo tipinin kendi fiyat ve maliyet mantigina gore hesaplamasi lazim
    @abstractmethod
    def depo_degeri_hesapla(self) -> float:
        pass