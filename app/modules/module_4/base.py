from abc import ABC, abstractmethod
from datetime import date, datetime, timedelta


class SaleBase(ABC):
    """Satis kayitlari icin soyut temel sinif."""

    VALID_STATUSES = ("offered", "confirmed", "delivered", "cancelled", "completed")

    def __init__(
        self,
        sale_id: str,
        harvest_id: str,
        buyer_name: str,
        amount_kg: float,
        unit_price: float,
        sale_date: date | datetime | str,
        status: str = "offered",
    ) -> None:
        self._sale_id = ""
        self._harvest_id = ""
        self._buyer_name = ""
        self._amount_kg = 0.0
        self._unit_price = 0.0
        self._sale_date = date.today()
        self._status = "offered"
        self.sale_id = sale_id
        self.harvest_id = harvest_id
        self.buyer_name = buyer_name
        self.amount_kg = amount_kg
        self.unit_price = unit_price
        self.sale_date = sale_date
        self.status = status

    @staticmethod
    def parse_sale_date(value: date | datetime | str) -> date:
        if isinstance(value, datetime):
            return value.date()
        if isinstance(value, date):
            return value
        if isinstance(value, str) and value.strip():
            return datetime.strptime(value.strip()[:10], "%Y-%m-%d").date()
        raise ValueError("Gecersiz satis tarihi.")

    @property
    def sale_id(self) -> str:
        return self._sale_id

    @sale_id.setter
    def sale_id(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Satis kimligi bos olamaz.")
        self._sale_id = value.strip()

    @property
    def harvest_id(self) -> str:
        return self._harvest_id

    @harvest_id.setter
    def harvest_id(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Hasat kimligi bos olamaz.")
        self._harvest_id = value.strip()

    @property
    def buyer_name(self) -> str:
        return self._buyer_name

    @buyer_name.setter
    def buyer_name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Alici adi bos olamaz.")
        self._buyer_name = value.strip()

    @property
    def amount_kg(self) -> float:
        return self._amount_kg

    @amount_kg.setter
    def amount_kg(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Satis miktari sifirdan buyuk olmalidir.")
        self._amount_kg = float(value)

    @property
    def unit_price(self) -> float:
        return self._unit_price

    @unit_price.setter
    def unit_price(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Birim fiyat sifirdan buyuk olmalidir.")
        self._unit_price = float(value)

    @property
    def sale_date(self) -> date:
        return self._sale_date

    @sale_date.setter
    def sale_date(self, value: date | datetime | str) -> None:
        self._sale_date = self.parse_sale_date(value)

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str) -> None:
        if value not in self.VALID_STATUSES:
            raise ValueError(f"Gecersiz satis durumu: {value}")
        self._status = value

    @abstractmethod
    def calculate_total(self) -> float:
        pass

    @abstractmethod
    def summary(self) -> str:
        pass

    def base_amount(self) -> float:
        return round(self._amount_kg * self._unit_price, 2)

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
        if not isinstance(self._sale_date, date):
            raise ValueError("Satis tarihi gecersiz.")

    def can_modify(self) -> bool:
        return not self.is_completed() and not self.is_cancelled()

    def update_amount(self, new_amount_kg: float) -> None:
        if not self.can_modify():
            raise ValueError("Tamamlanmis veya iptal edilmis satisin miktari degistirilemez.")
        self.amount_kg = new_amount_kg

    def update_buyer_name(self, new_name: str) -> str:
        if not self.can_modify():
            raise ValueError("Tamamlanmis veya iptal edilmis satisin alicisi degistirilemez.")
        self.buyer_name = new_name
        return self._buyer_name

    def status_label(self) -> str:
        labels = {
            "offered": "Teklif Verildi",
            "confirmed": "Onaylandi",
            "delivered": "Teslim Edildi",
            "cancelled": "Iptal Edildi",
            "completed": "Tamamlandi",
        }
        return labels.get(self._status, f"Bilinmeyen Durum ({self._status})")

    def is_ready_for_delivery(self) -> bool:
        return self._status == "confirmed" and self._amount_kg > 0 and self._unit_price > 0

    def update_status(self, new_status: str) -> None:
        if not self.can_modify():
            raise ValueError("Tamamlanmis veya iptal edilmis satisin durumu guncellenemez.")
        self.status = new_status

    def is_cancellable(self) -> bool:
        return self._status != "cancelled" and not self.is_ready_for_delivery()

    def cancel_order_if_possible(self) -> bool:
        if not self.is_cancellable():
            return False
        self._status = "cancelled"
        return True

    def is_order_valid(self) -> bool:
        if not self._buyer_name.strip():
            return False
        if self._amount_kg <= 0 or self._unit_price <= 0:
            return False
        return self._status != "cancelled"

    def order_age_days(self, reference_date: date | datetime | str | None = None) -> int:
        start = self._sale_date
        if reference_date is None:
            target = date.today()
        else:
            target = self.parse_sale_date(reference_date)
        return max(0, (target - start).days)

    def delivery_days_by_distance(self, distance_km: float) -> int:
        if distance_km < 0:
            raise ValueError("Mesafe negatif olamaz.")
        if not self.is_order_valid():
            raise ValueError("Gecersiz veya iptal edilmis siparis icin teslim suresi hesaplanamaz.")
        if distance_km <= 25:
            return 1
        if distance_km <= 150:
            return 2
        if distance_km <= 500:
            return 4
        return 7

    def estimated_delivery_date(self, distance_km: float) -> str:
        days = self.delivery_days_by_distance(distance_km)
        return (self._sale_date + timedelta(days=days)).strftime("%Y-%m-%d")

    def contract_status_code(self) -> str:
        if self.is_cancelled():
            return "IPTAL"
        if self.is_order_valid():
            return "AKTIF"
        return "HATALI"

    def priority_level(self, shipping_fee: float = 0.0, tax_rate: float = 0.0) -> str:
        if self.contract_status_code() != "AKTIF":
            return "DUSUK"
        total = self.calculate_total() + max(0.0, float(shipping_fee))
        if tax_rate > 0:
            total = round(total * (1.0 + tax_rate), 2)
        if total >= 1500.0 or self._amount_kg >= 50.0:
            return "YUKSEK"
        if total >= 500.0 or self._amount_kg >= 15.0:
            return "ORTA"
        return "NORMAL"