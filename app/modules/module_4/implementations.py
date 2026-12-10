from app.modules.module_4.base import SatisTemeli


class ToptanSatis(SatisTemeli):
    def __init__(
        self,
        satis_id: str,
        hasat_id: str,
        alici_adi: str,
        miktar_kg: float,
        birim_fiyat: float,
        satis_tarihi,
        durum: str = "offered",
        toplu_indirim_orani: float = 0.10,
        esik_indirim_aktif: bool = False,
        esik_tutari: float = 2000.0,
    ) -> None:
        super().__init__(satis_id, hasat_id, alici_adi, miktar_kg, birim_fiyat, satis_tarihi, durum)
        self._toplu_indirim_orani = 0.10
        self._esik_indirim_aktif = False
        self._esik_tutari = 2000.0
        self.toplu_indirim_orani = toplu_indirim_orani
        self.esik_indirim_aktif = esik_indirim_aktif
        self.esik_tutari = esik_tutari

    @property
    def toplu_indirim_orani(self) -> float:
        return self._toplu_indirim_orani

    @toplu_indirim_orani.setter
    def toplu_indirim_orani(self, deger: float) -> None:
        if isinstance(deger, bool) or not isinstance(deger, (int, float)) or not (0.0 <= deger < 1.0):
            raise ValueError("Toplu alim indirim orani 0 ile 1 arasinda olmalidir.")
        self._toplu_indirim_orani = float(deger)

    @property
    def esik_indirim_aktif(self) -> bool:
        return self._esik_indirim_aktif

    @esik_indirim_aktif.setter
    def esik_indirim_aktif(self, deger: bool) -> None:
        if not isinstance(deger, bool):
            raise ValueError("Esik indirim aktifligi mantiksal (bool) olmalidir.")
        self._esik_indirim_aktif = deger

    @property
    def esik_tutari(self) -> float:
        return self._esik_tutari

    @esik_tutari.setter
    def esik_tutari(self, deger: float) -> None:
        if isinstance(deger, bool) or not isinstance(deger, (int, float)) or deger <= 0:
            raise ValueError("Esik tutari sifirdan buyuk olmalidir.")
        self._esik_tutari = float(deger)

    def indirim_tutari_hesapla(self) -> float:
        return round(self.ham_tutar_hesapla() * self._toplu_indirim_orani, 2)

    def toplam_tutar_hesapla(self) -> float:
        net = round(self.ham_tutar_hesapla() - self.indirim_tutari_hesapla(), 2)
        if self._esik_indirim_aktif:
            net = self.esik_indirimi_uygula(net, esik_degeri=self._esik_tutari, indirim_orani=0.05)
        return net

    def ozet_bilgi(self) -> str:
        return (
            f"Toptan Satis [{self._satis_id}] | Alici: {self._alici_adi} | "
            f"Miktar: {self._miktar_kg} kg | Toplu Indirim: %{self._toplu_indirim_orani * 100:.0f} | "
            f"Toplam: {self.toplam_tutar_hesapla():.2f}"
        )


class PerakendeSatis(SatisTemeli):
    def __init__(
        self,
        satis_id: str,
        hasat_id: str,
        alici_adi: str,
        miktar_kg: float,
        birim_fiyat: float,
        satis_tarihi,
        durum: str = "offered",
        pazar_yeri: str = "Merkez Pazar Yeri",
        tezgah_ucreti: float = 0.0,
    ) -> None:
        super().__init__(satis_id, hasat_id, alici_adi, miktar_kg, birim_fiyat, satis_tarihi, durum)
        self._pazar_yeri = ""
        self._tezgah_ucreti = 0.0
        self.pazar_yeri = pazar_yeri
        self.tezgah_ucreti = tezgah_ucreti

    @property
    def pazar_yeri(self) -> str:
        return self._pazar_yeri

    @pazar_yeri.setter
    def pazar_yeri(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Pazar yeri bos olamaz.")
        self._pazar_yeri = deger.strip()

    @property
    def tezgah_ucreti(self) -> float:
        return self._tezgah_ucreti

    @tezgah_ucreti.setter
    def tezgah_ucreti(self, deger: float) -> None:
        if isinstance(deger, bool) or not isinstance(deger, (int, float)) or deger < 0:
            raise ValueError("Tezgah ucreti negatif olamaz.")
        self._tezgah_ucreti = float(deger)

    def toplam_tutar_hesapla(self) -> float:
        return round(self.ham_tutar_hesapla() + self._tezgah_ucreti, 2)

    def ozet_bilgi(self) -> str:
        return (
            f"Perakende Satis [{self._satis_id}] | Pazar Yeri: {self._pazar_yeri} | "
            f"Alici: {self._alici_adi} | Miktar: {self._miktar_kg} kg | "
            f"Toplam: {self.toplam_tutar_hesapla():.2f}"
        )


class SozlesmeliSatis(SatisTemeli):
    def __init__(
        self,
        satis_id: str,
        hasat_id: str,
        alici_adi: str,
        miktar_kg: float,
        birim_fiyat: float,
        satis_tarihi,
        durum: str = "offered",
        sozlesme_fiyati: float | None = None,
        sozlesme_kodu: str = "SZL-GENEL",
    ) -> None:
        super().__init__(satis_id, hasat_id, alici_adi, miktar_kg, birim_fiyat, satis_tarihi, durum)
        self._sozlesme_fiyati = float(birim_fiyat)
        self._sozlesme_kodu = "SZL-GENEL"
        self.sozlesme_fiyati = float(birim_fiyat) if sozlesme_fiyati is None else sozlesme_fiyati
        self.sozlesme_kodu = sozlesme_kodu

    @property
    def sozlesme_fiyati(self) -> float:
        return self._sozlesme_fiyati

    @sozlesme_fiyati.setter
    def sozlesme_fiyati(self, deger: float) -> None:
        if isinstance(deger, bool) or not isinstance(deger, (int, float)) or deger <= 0:
            raise ValueError("Sozlesme fiyati sifirdan buyuk olmalidir.")
        self._sozlesme_fiyati = float(deger)

    @property
    def sozlesme_kodu(self) -> str:
        return self._sozlesme_kodu

    @sozlesme_kodu.setter
    def sozlesme_kodu(self, deger: str) -> None:
        if not isinstance(deger, str) or not deger.strip():
            raise ValueError("Sozlesme kodu bos olamaz.")
        self._sozlesme_kodu = deger.strip()

    def toplam_tutar_hesapla(self) -> float:
        return round(self._miktar_kg * self._sozlesme_fiyati, 2)

    def ozet_bilgi(self) -> str:
        return (
            f"Sozlesmeli Satis [{self._satis_id} - {self._sozlesme_kodu}] | Alici: {self._alici_adi} | "
            f"Miktar: {self._miktar_kg} kg | Sozlesme Fiyati: {self._sozlesme_fiyati:.2f} | "
            f"Toplam: {self.toplam_tutar_hesapla():.2f}"
        )