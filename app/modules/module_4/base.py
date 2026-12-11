from abc import ABC, abstractmethod
from datetime import date, datetime


class SatisTemeli(ABC):
    GECERLI_DURUMLAR = ("offered", "confirmed", "delivered", "cancelled")

    def __init__(
        self,
        satis_id: str,
        hasat_id: str,
        alici_adi: str,
        miktar_kg: float,
        birim_fiyat: float,
        satis_tarihi: date | datetime | str,
        durum: str = "offered",
    ) -> None:
        self._satis_id = ""
        self._hasat_id = ""
        self._alici_adi = ""
        self._miktar_kg = 0.0
        self._birim_fiyat = 0.0
        self._satis_tarihi = date.today()
        self._durum = "offered"
        self.satis_id = satis_id
        self.hasat_id = hasat_id
        self.alici_adi = alici_adi
        self.miktar_kg = miktar_kg
        self.birim_fiyat = birim_fiyat
        self.satis_tarihi = satis_tarihi
        self.durum = durum

    @staticmethod
    def tarih_cozumle(tarih_degeri: date | datetime | str) -> date:
        if isinstance(tarih_degeri, datetime):
            return tarih_degeri.date()
        if isinstance(tarih_degeri, date):
            return tarih_degeri
        if isinstance(tarih_degeri, str) and tarih_degeri.strip():
            return datetime.strptime(tarih_degeri.strip()[:10], "%Y-%m-%d").date()
        raise ValueError("Gecersiz satis tarihi.")

    @classmethod
    def gecerli_durumlari_getir(cls) -> tuple[str, ...]:
        return cls.GECERLI_DURUMLAR

    @staticmethod
    def esik_indirimi_uygula(tutar: float, esik_degeri: float = 2000.0, indirim_orani: float = 0.05) -> float:
        if isinstance(tutar, bool) or not isinstance(tutar, (int, float)) or tutar < 0:
            raise ValueError("Tutar negatif olamaz.")
        if isinstance(esik_degeri, bool) or not isinstance(esik_degeri, (int, float)) or esik_degeri <= 0:
            raise ValueError("Esik degeri sifirdan buyuk olmalidir.")
        if isinstance(indirim_orani, bool) or not isinstance(indirim_orani, (int, float)) or not (0.0 <= indirim_orani < 1.0):
            raise ValueError("Indirim orani 0 ile 1 arasinda olmalidir.")
        if tutar > esik_degeri:
            return round(tutar * (1.0 - indirim_orani), 2)
        return round(float(tutar), 2)

    @property
    def satis_id(self) -> str:
        return self._satis_id

    @satis_id.setter
    def satis_id(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Satis kimligi bos olamaz.")
        self._satis_id = deger.strip()

    @property
    def hasat_id(self) -> str:
        return self._hasat_id

    @hasat_id.setter
    def hasat_id(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Hasat kimligi bos olamaz.")
        self._hasat_id = deger.strip()

    @property
    def alici_adi(self) -> str:
        return self._alici_adi

    @alici_adi.setter
    def alici_adi(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Alici adi bos olamaz.")
        self._alici_adi = deger.strip()

    @property
    def miktar_kg(self) -> float:
        return self._miktar_kg

    @miktar_kg.setter
    def miktar_kg(self, deger: float) -> None:
        if isinstance(deger, bool) or not isinstance(deger, (int, float)) or deger <= 0:
            raise ValueError("Satis miktari sifirdan buyuk olmalidir.")
        self._miktar_kg = float(deger)

    @property
    def birim_fiyat(self) -> float:
        return self._birim_fiyat

    @birim_fiyat.setter
    def birim_fiyat(self, deger: float) -> None:
        if isinstance(deger, bool) or not isinstance(deger, (int, float)) or deger <= 0:
            raise ValueError("Birim fiyat sifirdan buyuk olmalidir.")
        self._birim_fiyat = float(deger)

    @property
    def satis_tarihi(self) -> date:
        return self._satis_tarihi

    @satis_tarihi.setter
    def satis_tarihi(self, deger: date | datetime | str) -> None:
        self._satis_tarihi = self.tarih_cozumle(deger)

    @property
    def durum(self) -> str:
        return self._durum

    @durum.setter
    def durum(self, deger: str) -> None:
        if deger not in self.GECERLI_DURUMLAR:
            raise ValueError(f"Gecersiz satis durumu: {deger}")
        self._durum = deger

    def ham_tutar_hesapla(self) -> float:
        return round(self._miktar_kg * self._birim_fiyat, 2)

    def satisi_onayla(self) -> None:
        if self._durum == "cancelled":
            raise ValueError("Iptal edilmis satis onaylanamaz.")
        if self._durum == "delivered":
            raise ValueError("Teslim edilmis satis tekrar onaylanamaz.")
        self._durum = "confirmed"

    def satisi_teslim_et(self) -> None:
        if self._durum == "cancelled":
            raise ValueError("Iptal edilmis satis teslim edilemez.")
        if self._durum == "delivered":
            raise ValueError("Satis zaten teslim edilmis.")
        self._durum = "delivered"

    def satisi_iptal_et(self) -> None:
        if self._durum == "delivered":
            raise ValueError("Teslim edilmis satis iptal edilemez.")
        self._durum = "cancelled"

    def teslim_edildi_mi(self) -> bool:
        return self._durum == "delivered"

    def iptal_edildi_mi(self) -> bool:
        return self._durum == "cancelled"

    def onaylandi_mi(self) -> bool:
        return self._durum == "confirmed"

    def teklif_mi(self) -> bool:
        return self._durum == "offered"

    def kilogram_basina_gelir(self) -> float:
        return round(self.toplam_tutar_hesapla() / self._miktar_kg, 2)

    def sozluge_cevir(self) -> dict[str, object]:
        return {
            "satis_id": self._satis_id,
            "hasat_id": self._hasat_id,
            "alici_adi": self._alici_adi,
            "miktar_kg": self._miktar_kg,
            "birim_fiyat": self._birim_fiyat,
            "satis_tarihi": self._satis_tarihi.isoformat(),
            "durum": self._durum,
            "ham_tutar": self.ham_tutar_hesapla(),
            "toplam_tutar": self.toplam_tutar_hesapla(),
        }

    @abstractmethod
    def toplam_tutar_hesapla(self) -> float:
        pass

    @abstractmethod
    def ozet_bilgi(self) -> str:
            pass
    
    def __str__(self) -> str:
            return f"[{self._satis_id}] {self._alici_adi} - {self._miktar_kg} kg ({self._durum})"