from abc import ABC, abstractmethod
from datetime import date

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