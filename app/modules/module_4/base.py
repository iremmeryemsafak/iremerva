from abc import ABC, abstractmethod
from datetime import date, datetime, timedelta

# Satis kayitlari icin soyut temel sinif
class SaleBase(ABC):
    VALID_STATUSES = ("offered", "confirmed", "delivered", "cancelled")

    # Temel satis ozelliklerini baslatir
    def __init__(self, sale_id: str, harvest_id: str, buyer_name: str, amount_kg: float, unit_price: float, sale_date: date, status: str = "offered") -> None:
        self._sale_id = ""
        self._harvest_id = ""
        self._buyer_name = ""
        self._amount_kg = 0.0
        self._unit_price = 0.0
        self._sale_date = sale_date
        self._status = "offered"
        self.sale_id = sale_id
        self.harvest_id = harvest_id
        self.buyer_name = buyer_name
        self.amount_kg = amount_kg
        self.unit_price = unit_price
        self.status = status

    # Satis kimligini dondurur
    @property
    def sale_id(self) -> str:
        return self._sale_id

    # Satis kimligini dogrulayarak atar
    @sale_id.setter
    def sale_id(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Satis kimligi bos olamaz.")
        self._sale_id = value.strip()

    # Hasat kimligini dondurur
    @property
    def harvest_id(self) -> str:
        return self._harvest_id

    # Hasat kimligini dogrulayarak atar
    @harvest_id.setter
    def harvest_id(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Hasat kimligi bos olamaz.")
        self._harvest_id = value.strip()

    # Alici adini dondurur
    @property
    def buyer_name(self) -> str:
        return self._buyer_name

    # Alici adini dogrulayarak atar
    @buyer_name.setter
    def buyer_name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Alici adi bos olamaz.")
        self._buyer_name = value.strip()

    # Satis miktarini kilogram olarak dondurur
    @property
    def amount_kg(self) -> float:
        return self._amount_kg

    # Satis miktarinin pozitif olmasini kontrol eder
    @amount_kg.setter
    def amount_kg(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Satis miktari sifirdan buyuk olmalidir.")
        self._amount_kg = float(value)

    # Birim fiyati dondurur
    @property
    def unit_price(self) -> float:
        return self._unit_price

    # Birim fiyatin pozitif olmasini kontrol eder
    @unit_price.setter
    def unit_price(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Birim fiyat sifirdan buyuk olmalidir.")
        self._unit_price = float(value)

    # Satis tarihini dondurur
    @property
    def sale_date(self) -> date:
        return self._sale_date

    # Satis tarihini dogrulayarak atar
    @sale_date.setter
    def sale_date(self, value: date) -> None:
        if not isinstance(value, date):
            raise TypeError("Satis tarihi date nesnesi olmalidir.")
        self._sale_date = value

    # Satis durumunu dondurur
    @property
    def status(self) -> str:
        return self._status

    # Gecerli durum degerlerini kontrol ederek atar
    @status.setter
    def status(self, value: str) -> None:
        if value not in self.VALID_STATUSES:
            raise ValueError(f"Gecersiz satis durumu: {value}")
        self._status = value

    # Satis turune gore toplam tutari hesaplar
    @abstractmethod
    def calculate_total(self) -> float:
        pass

    # Satis ozet bilgisini uretir
    @abstractmethod
    def summary(self) -> str:
        pass

    # Temel tutari kilogram ve birim fiyattan hesaplar
    def base_amount(self) -> float:
        return self._amount_kg * self._unit_price

    # Nesne bilgisini okunabilir metin olarak dondurur
    def __str__(self) -> str:
        return f"[{self._sale_id}] {self._buyer_name} - {self._amount_kg} kg ({self._status})"
    def validate_positive_values(self) -> None:
        if self._amount_kg <= 0:
            raise ValueError("Miktar (kg) sifirdan buyuk olmalidir.")
        if self._unit_price <= 0:
            raise ValueError("Birim fiyat sifirdan buyuk olmalidir.")

    def mark_completed(self) -> None:
        if self._status == "cancelled":
            raise ValueError("Iptal edilmis satis tamamlanamaz.")
        self._status = "completed"

    def cancel_sale(self) -> None:
        if self._status == "completed":
            raise ValueError("Tamamlanmis satis iptal edilemez.")
        self._status = "cancelled"

    def is_completed(self) -> bool:
        return self._status == "completed"

    def is_cancelled(self) -> bool:
        return self._status == "cancelled"
    def validate_buyer_name(self) -> None:
        if not self._buyer_name or not self._buyer_name.strip():
            raise ValueError("Alici adi bos olamaz.")

    def validate_sale_date(self) -> None:
        if not self._sale_date or not self._sale_date.strip():
            raise ValueError("Satis tarihi bos olamaz.")

    def can_modify(self) -> bool:
        return not self.is_completed() and not self.is_cancelled()
class WholesaleSale(SaleBase):
    """Toptan satis sinifi."""
    def __init__(self, sale_id: str, harvest_id: str, buyer_name: str, amount_kg: float, unit_price: float, sale_date, status: str = "offered", discount_rate: float = 0.10) -> None:
            super().__init__(sale_id, harvest_id, buyer_name, amount_kg, unit_price, sale_date, status)
            self.discount_rate = discount_rate

    def calculate_total(self) -> float:
             return self.base_amount() * (1 - self.discount_rate)

    def summary(self) -> str:
             return f"Toptan Satis: {self._amount_kg} kg, Toplam Tutar: {self.calculate_total():.2f}"  
class RetailSale(SaleBase):
    """Perakende satis sinifi."""

    def __init__(self, sale_id: str, harvest_id: str, buyer_name: str, amount_kg: float, unit_price: float, sale_date, status: str = "offered", tax_rate: float = 0.20) -> None:
        super().__init__(sale_id, harvest_id, buyer_name, amount_kg, unit_price, sale_date, status)
        self.tax_rate = tax_rate

    def calculate_total(self) -> float:
        return self.base_amount() * (1 + self.tax_rate)

    def summary(self) -> str:
        return f"Perakende Satis: {self._amount_kg} kg, Toplam Tutar: {self.calculate_total():.2f}"
class ContractSale(SaleBase):
    """Sozlesmeli satis sinifi."""

    def __init__(self, sale_id: str, harvest_id: str, buyer_name: str, amount_kg: float, unit_price: float, sale_date, status: str = "offered", discount_rate: float = 0.15) -> None:
        super().__init__(sale_id, harvest_id, buyer_name, amount_kg, unit_price, sale_date, status)
        self.discount_rate = discount_rate

    def calculate_total(self) -> float:
        return self.base_amount() * (1 - self.discount_rate)

    def summary(self) -> str:
        return f"Sozlesmeli Satis: {self._amount_kg} kg, Toplam Tutar: {self.calculate_total():.2f}"
    def set_discount_rate(self, new_rate: float) -> None:
        if not (0.0 <= new_rate < 1.0):
            raise ValueError("Indirim orani 0 ile 1 arasinda olmalidir.")
        self.discount_rate = new_rate

    def discount_amount(self) -> float:
        return self.base_amount() * self.discount_rate

    def is_valid_contract(self) -> bool:
        return self._amount_kg > 0 and self._unit_price > 0 and not self.is_cancelled()
    def miktar_guncelle(self, yeni_miktar_kg: float) -> None:
        if not self.can_modify():
            raise ValueError("Tamamlanmis veya iptal edilmis satisin miktari degistirilemez.")
        self.amount_kg = yeni_miktar_kg

    def durum_aciklamasi(self) -> str:
        durum_haritasi = {
            "offered": "Teklif Verildi",
            "confirmed": "Onaylandi",
            "delivered": "Teslim Edildi",
            "cancelled": "Iptal Edildi",
            "completed": "Tamamlandi",
        }
        return durum_haritasi.get(self._status, f"Bilinmeyen Durum ({self._status})")

    def birim_net_fiyat(self) -> float:
        return self.calculate_total() / self._amount_kg

    def kargo_dahil_toplam(self, kargo_ucreti: float = 0.0) -> float:
        if isinstance(kargo_ucreti, bool) or not isinstance(kargo_ucreti, (int, float)) or kargo_ucreti < 0:
            raise ValueError("Kargo ucreti negatif olamaz.")
        return self.calculate_total() + float(kargo_ucreti)

    def satis_ozeti_detayli(self) -> dict:
        return {
            "satis_no": self._sale_id,
            "hasat_no": self._harvest_id,
            "alici": self._buyer_name,
            "miktar_kg": self._amount_kg,
            "indirim_tutari": round(self.discount_amount(), 2),
            "net_tutar": round(self.calculate_total(), 2),
            "durum": self.durum_aciklamasi(),
        }
    def indirim_yuzdesi_hesapla(self) -> float:
        temel = self.base_amount()
        if temel <= 0:
            return 0.0
        return round((self.discount_amount() / temel) * 100, 2)

    def teslime_hazir_mi(self) -> bool:
        return self._status == "confirmed" and self._amount_kg > 0 and self._unit_price > 0

    def durum_guncelle(self, yeni_durum: str) -> None:
        if not self.can_modify():
            raise ValueError("Tamamlanmis veya iptal edilmis satisin durumu guncellenemez.")
        self.status = yeni_durum

    def fatura_satiri_olustur(self, kargo_ucreti: float = 0.0) -> str:
        net = self.kargo_dahil_toplam(kargo_ucreti)
        return (
            f"Fatura [{self._sale_id}] | Alici: {self._buyer_name} | "
            f"Miktar: {self._amount_kg} kg | Durum: {self.durum_aciklamasi()} | "
            f"Genel Toplam: {net:.2f}"
        )
    def kademeli_indirim_tutari(self) -> float:
        taban = round(self._amount_kg * self._unit_price, 2)
        if taban <= 0:
            return 0.0
        oran = self.indirim_yuzdesi_hesapla()
        if taban >= 2000.0:
            oran = min(35.0, oran + 5.0)
        elif taban >= 1000.0:
            oran = min(30.0, oran + 2.5)
        return round(taban * (oran / 100.0), 2)

    def indirimli_tutar_hesapla(self) -> float:
        taban = round(self._amount_kg * self._unit_price, 2)
        indirim = self.kademeli_indirim_tutari()
        return round(max(0.0, taban - indirim), 2)

    def vergi_tutari_hesapla(self, vergi_orani: float = 0.10) -> float:
        if vergi_orani < 0:
            raise ValueError("Vergi orani negatif olamaz.")
        return round(self.indirimli_tutar_hesapla() * vergi_orani, 2)

    def kargolu_ve_vergili_toplam(
        self, kargo_ucreti: float = 0.0, vergi_orani: float = 0.10
    ) -> float:
        if kargo_ucreti < 0:
            raise ValueError("Kargo ucreti negatif olamaz.")
        ara_toplam = self.indirimli_tutar_hesapla()
        vergi = self.vergi_tutari_hesapla(vergi_orani)
        return round(ara_toplam + vergi + kargo_ucreti, 2)

    def iptal_edilebilir_mi(self) -> bool:
        durum = getattr(self, "_status", "").lower()
        return durum != "cancelled" and not self.teslime_hazir_mi()

    def siparisi_iptal_et(self) -> bool:
        if not self.iptal_edilebilir_mi():
            return False
        self._status = "cancelled"
        return True

    def siparis_gecerli_mi(self) -> bool:
        if not str(self._buyer_name).strip():
            return False
        if self._amount_kg <= 0 or self._unit_price <= 0:
            return False
        return getattr(self, "_status", "").lower() != "cancelled"

    def musteri_adi_guncelle(self, yeni_ad: str) -> str:
        temiz_ad = str(yeni_ad).strip()
        if not temiz_ad:
            raise ValueError("Musteri adi bos olamaz.")
        self._buyer_name = temiz_ad
        return self._buyer_name

    def kisa_siparis_notu(self) -> str:
        return (
            f"Siparis [{self._sale_id}] | Musteri: {self._buyer_name} | "
            f"Indirimli Tutar: {self.indirimli_tutar_hesapla():.2f}"
        )

    def detayli_satis_raporu(
        self, kargo_ucreti: float = 0.0, vergi_orani: float = 0.10
    ) -> str:
        taban = round(self._amount_kg * self._unit_price, 2)
        indirim = self.kademeli_indirim_tutari()
        ara_toplam = self.indirimli_tutar_hesapla()
        vergi = self.vergi_tutari_hesapla(vergi_orani)
        genel_toplam = self.kargolu_ve_vergili_toplam(kargo_ucreti, vergi_orani)
        gecerli_mi = "Gecerli" if self.siparis_gecerli_mi() else "Gecersiz/Iptal"
        iptal_durumu = "Iptal Edilebilir" if self.iptal_edilebilir_mi() else "Iptal Edilemez"
        return (
            f"Detayli Rapor [{self._sale_id}] | Musteri: {self._buyer_name} | "
            f"Gecerlilik: {gecerli_mi} | Iptal Durumu: {iptal_durumu} | "
            f"Miktar: {self._amount_kg:.2f} kg | Birim Fiyat: {self._unit_price:.2f} | "
            f"Taban Tutar: {taban:.2f} | Indirim: {indirim:.2f} | "
            f"Indirimli Tutar: {ara_toplam:.2f} | Vergi: {vergi:.2f} | "
            f"Kargo: {kargo_ucreti:.2f} | Genel Toplam: {genel_toplam:.2f}"
        )
    def _iptal_edilmis_mi(self) -> bool:
        if hasattr(self, "_is_cancelled"):
            return bool(getattr(self, "_is_cancelled"))
        if hasattr(self, "_status"):
            return str(getattr(self, "_status", "")).lower() == "cancelled"
        if hasattr(self, "is_cancelled"):
            attr = getattr(self, "is_cancelled")
            return bool(attr() if callable(attr) else attr)
        return False

    def teslim_suresi_gun(self, mesafe_km: float) -> int:
        if mesafe_km < 0:
            raise ValueError("Mesafe negatif olamaz.")
        if not self.siparis_gecerli_mi():
            raise ValueError("Gecersiz veya iptal edilmis siparis icin teslim suresi hesaplanamaz.")
        if mesafe_km <= 25:
            return 1
        if mesafe_km <= 150:
            return 2
        if mesafe_km <= 500:
            return 4
        return 7

    def teslim_tarihi_tahmini(self, mesafe_km: float) -> str:
        gun_ekle = self.teslim_suresi_gun(mesafe_km)
        ham_tarih = getattr(self, "_sale_date", None)
        if ham_tarih is None:
            ham_tarih = getattr(self, "_date_str", None)
        if isinstance(ham_tarih, datetime):
            baslangic = ham_tarih.date()
        elif isinstance(ham_tarih, date):
            baslangic = ham_tarih
        elif isinstance(ham_tarih, str):
            baslangic = datetime.strptime(ham_tarih[:10], "%Y-%m-%d").date()
        else:
            raise ValueError("Gecerli bir satis tarihi bulunamadi.")
        hedef_tarih = baslangic + timedelta(days=gun_ekle)
        return hedef_tarih.strftime("%Y-%m-%d")

    def taksit_plani_olustur(
        self,
        taksit_sayisi: int,
        kargo_ucreti: float = 0.0,
        vergi_orani: float = 0.0,
    ) -> list[dict[str, float | int]]:
        if taksit_sayisi <= 0 or taksit_sayisi > 24:
            raise ValueError("Taksit sayisi 1 ile 24 arasinda olmalidir.")
        genel_toplam = self.kargolu_ve_vergili_toplam(kargo_ucreti, vergi_orani)
        taksit_tutari = round(genel_toplam / taksit_sayisi, 2)
        plan: list[dict[str, float | int]] = []
        biriken = 0.0
        for taksit_no in range(1, taksit_sayisi + 1):
            if taksit_no == taksit_sayisi:
                tutar = round(genel_toplam - biriken, 2)
                kalan_bakiye = 0.0
            else:
                tutar = taksit_tutari
                biriken = round(biriken + tutar, 2)
                kalan_bakiye = round(max(0.0, genel_toplam - biriken), 2)
            plan.append({
                "taksit_no": taksit_no,
                "tutar": tutar,
                "kalan_bakiye": kalan_bakiye,
            })
        return plan

    def odeme_uygunlugu_kontrol(
        self,
        butce: float,
        taksit_sayisi: int = 1,
        kargo_ucreti: float = 0.0,
        vergi_orani: float = 0.0,
    ) -> dict[str, float | bool]:
        if butce < 0:
            raise ValueError("Butce negatif olamaz.")
        plan = self.taksit_plani_olustur(taksit_sayisi, kargo_ucreti, vergi_orani)
        ilk_taksit = float(plan[0]["tutar"])
        genel_toplam = self.kargolu_ve_vergili_toplam(kargo_ucreti, vergi_orani)
        uygun_mu = butce >= ilk_taksit
        fark = round(butce - ilk_taksit, 2)
        return {
            "uygun_mu": uygun_mu,
            "ilk_taksit": ilk_taksit,
            "genel_toplam": genel_toplam,
            "butce": round(float(butce), 2),
            "fark": fark,
        }

    def fatura_kalemleri_ozeti(
        self,
        kargo_ucreti: float = 0.0,
        vergi_orani: float = 0.0,
    ) -> dict[str, float | str]:
        siparis_no = getattr(self, "_sale_id", getattr(self, "_order_id", ""))
        musteri_adi = getattr(self, "_buyer_name", getattr(self, "_customer_name", ""))
        ara_toplam = round(self._amount_kg * self._unit_price, 2)
        indirim = self.kademeli_indirim_tutari()
        indirimli = self.indirimli_tutar_hesapla()
        vergi = self.vergi_tutari_hesapla(vergi_orani)
        genel_toplam = self.kargolu_ve_vergili_toplam(kargo_ucreti, vergi_orani)
        return {
            "siparis_id": siparis_no,
            "musteri": musteri_adi,
            "ara_toplam": ara_toplam,
            "indirim_tutari": indirim,
            "indirimli_tutar": indirimli,
            "kargo_ucreti": round(float(kargo_ucreti), 2),
            "vergi_tutari": vergi,
            "genel_toplam": genel_toplam,
        }
    def sozlesme_durum_kodunu_al(self) -> str:
        if self._iptal_edilmis_mi():
            return "IPTAL"
        if self.siparis_gecerli_mi():
            return "AKTIF"
        return "HATALI"

    def altinci_gun_ozet_kartini_olustur(
        self,
        mesafe_km: float = 50.0,
        kargo_ucreti: float = 0.0,
        vergi_orani: float = 0.0,
    ) -> str:
        ozet = self.fatura_kalemleri_ozeti(kargo_ucreti, vergi_orani)
        durum_kodu = self.sozlesme_durum_kodunu_al()
        if durum_kodu == "AKTIF":
            teslim_gun = self.teslim_suresi_gun(mesafe_km)
            tahmini_tarih = self.teslim_tarihi_tahmini(mesafe_km)
        else:
            teslim_gun = 0
            tahmini_tarih = "-"
        return (
            f"Siparis: {ozet['siparis_id']} | Durum: {durum_kodu}\n"
            f"Musteri: {ozet['musteri']}\n"
            f"Ara Toplam: {ozet['ara_toplam']:.2f} | Indirim: {ozet['indirim_tutari']:.2f}\n"
            f"Vergi: {ozet['vergi_tutari']:.2f} | Kargo: {ozet['kargo_ucreti']:.2f}\n"
            f"Genel Toplam: {ozet['genel_toplam']:.2f}\n"
            f"Teslimat: {teslim_gun} gun ({tahmini_tarih})"
        )
    def siparis_yas_gun(self, referans_tarih: str | date | datetime | None = None) -> int:
        ham_tarih = getattr(self, "_sale_date", None)
        if isinstance(ham_tarih, datetime):
            baslangic = ham_tarih.date()
        elif isinstance(ham_tarih, date):
            baslangic = ham_tarih
        elif isinstance(ham_tarih, str) and ham_tarih.strip():
            try:
                baslangic = datetime.strptime(ham_tarih.strip()[:10], "%Y-%m-%d").date()
            except ValueError as exc:
                raise ValueError("Gecersiz siparis tarihi formati.") from exc
        else:
            raise ValueError("Gecerli bir siparis tarihi bulunamadi.")

        if referans_tarih is None:
            hedef = date.today()
        elif isinstance(referans_tarih, datetime):
            hedef = referans_tarih.date()
        elif isinstance(referans_tarih, date):
            hedef = referans_tarih
        elif isinstance(referans_tarih, str) and referans_tarih.strip():
            try:
                hedef = datetime.strptime(referans_tarih.strip()[:10], "%Y-%m-%d").date()
            except ValueError as exc:
                raise ValueError("Gecersiz referans tarih formati.") from exc
        else:
            raise ValueError("Gecersiz referans tarih.")

        return max(0, (hedef - baslangic).days)

    def erken_odeme_indirimi_hesapla(self, odeme_gunu: int, oran: float = 0.05) -> float:
        if odeme_gunu < 0 or odeme_gunu > 30:
            raise ValueError("Odeme gunu 0 ile 30 arasinda olmalidir.")
        if oran < 0 or oran > 0.5:
            raise ValueError("Erken odeme orani 0.0 ile 0.5 arasinda olmalidir.")
        if self._iptal_edilmis_mi() or not self.siparis_gecerli_mi():
            return 0.0
        if odeme_gunu <= 7:
            etkin_oran = oran
        elif odeme_gunu <= 15:
            etkin_oran = round(oran * 0.5, 4)
        else:
            etkin_oran = 0.0
        baz_tutar = self.indirimli_tutar_hesapla()
        return round(baz_tutar * etkin_oran, 2)

    def net_odenecek_tutar(
        self,
        odeme_gunu: int = 0,
        erken_odeme_orani: float = 0.05,
        kargo_ucreti: float = 0.0,
        vergi_orani: float = 0.0,
    ) -> float:
        if kargo_ucreti < 0:
            raise ValueError("Kargo ucreti negatif olamaz.")
        erken_indirim = self.erken_odeme_indirimi_hesapla(odeme_gunu, erken_odeme_orani)
        indirimli_sonrasi = max(0.0, round(self.indirimli_tutar_hesapla() - erken_indirim, 2))
        if vergi_orani < 0 or vergi_orani > 1:
            raise ValueError("Vergi orani 0.0 ile 1.0 arasinda olmalidir.")
        vergi = round(indirimli_sonrasi * vergi_orani, 2)
        return round(indirimli_sonrasi + vergi + float(kargo_ucreti), 2)

    def sozlesme_ozet_satiri(self, kargo_ucreti: float = 0.0, vergi_orani: float = 0.0) -> str:
        siparis_no = getattr(self, "_sale_id", getattr(self, "_order_id", ""))
        musteri_adi = getattr(self, "_buyer_name", getattr(self, "_customer_name", ""))
        durum_kodu = self.sozlesme_durum_kodunu_al()
        genel_toplam = self.kargolu_ve_vergili_toplam(kargo_ucreti, vergi_orani)
        return f"[{durum_kodu}] #{siparis_no} - {musteri_adi} | Toplam: {genel_toplam:.2f} TL"
    def erken_kapanis_tutari(
        self,
        odeme_gunu: int = 0,
        erken_odeme_orani: float = 0.05,
        kargo_ucreti: float = 0.0,
        vergi_orani: float = 0.0,
    ) -> float:
        net_tutar = self.net_odenecek_tutar(
            odeme_gunu=odeme_gunu,
            erken_odeme_orani=erken_odeme_orani,
            kargo_ucreti=kargo_ucreti,
            vergi_orani=vergi_orani,
        )
        if self._iptal_edilmis_mi():
            return 0.0
        if odeme_gunu <= 7:
            ek_indirim = round(net_tutar * 0.02, 2)
        else:
            ek_indirim = 0.0
        return round(max(0.0, net_tutar - ek_indirim), 2)

    def siparis_oncelik_seviyesi(self, kargo_ucreti: float = 0.0, vergi_orani: float = 0.0) -> str:
        durum_kodu = self.sozlesme_durum_kodunu_al()
        if durum_kodu != "AKTIF":
            return "DUSUK"
        genel_toplam = self.kargolu_ve_vergili_toplam(kargo_ucreti, vergi_orani)
        if genel_toplam >= 1500.0 or self._amount_kg >= 50.0:
            return "YUKSEK"
        if genel_toplam >= 500.0 or self._amount_kg >= 15.0:
            return "ORTA"
        return "NORMAL"

    def yedinci_gun_detay_raporu(
        self,
        odeme_gunu: int = 0,
        erken_odeme_orani: float = 0.05,
        kargo_ucreti: float = 0.0,
        vergi_orani: float = 0.0,
    ) -> str:
        ozet_satir = self.sozlesme_ozet_satiri(kargo_ucreti, vergi_orani)
        oncelik = self.siparis_oncelik_seviyesi(kargo_ucreti, vergi_orani)
        kapanis = self.erken_kapanis_tutari(
            odeme_gunu=odeme_gunu,
            erken_odeme_orani=erken_odeme_orani,
            kargo_ucreti=kargo_ucreti,
            vergi_orani=vergi_orani,
        )
        return f"{ozet_satir} | Oncelik: {oncelik} | Erken Kapanis: {kapanis:.2f} TL"