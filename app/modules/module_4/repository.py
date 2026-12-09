from datetime import date, datetime
from app.modules.module_4.base import SaleBase


class SaleRepository:
    """Satis kayitlarini yonetmek ve raporlamak icin depo sinifi."""

    def __init__(self, records: list[SaleBase] | None = None) -> None:
        self._records: list[SaleBase] = []
        if records:
            for item in records:
                self.add_sale(item)

    def add_sale(self, sale: SaleBase) -> None:
        if not isinstance(sale, SaleBase):
            raise TypeError("Kayit SaleBase turunde olmalidir.")
        if any(existing.sale_id == sale.sale_id for existing in self._records):
            raise ValueError(f"Bu satis kimligi zaten kayitli: {sale.sale_id}")
        self._records.append(sale)

    def remove_sale(self, sale_id: str) -> bool:
        for idx, item in enumerate(self._records):
            if item.sale_id == sale_id:
                del self._records[idx]
                return True
        return False

    def find_by_id(self, sale_id: str) -> SaleBase | None:
        for item in self._records:
            if item.sale_id == sale_id:
                return item
        return None

    def all_sales(self) -> list[SaleBase]:
        return list(self._records)

    def count(self) -> int:
        return len(self._records)

    def filter_by_buyer(self, buyer_name: str) -> list[SaleBase]:
        query = buyer_name.strip().lower()
        if not query:
            return []
        return [item for item in self._records if query in item.buyer_name.lower()]

    def filter_by_status(self, status_code: str) -> list[SaleBase]:
        query = status_code.strip().lower()
        return [item for item in self._records if item.status.lower() == query]

    def filter_by_harvest(self, harvest_id: str) -> list[SaleBase]:
        query = harvest_id.strip()
        if not query:
            return []
        return [item for item in self._records if item.harvest_id == query]

    def filter_by_date_range(
        self, start_date: date | datetime | str, end_date: date | datetime | str
    ) -> list[SaleBase]:
        start_d = SaleBase.parse_sale_date(start_date)
        end_d = SaleBase.parse_sale_date(end_date)
        if end_d < start_d:
            raise ValueError("Bitis tarihi baslangic tarihinden once olamaz.")
        return [item for item in self._records if start_d <= item.sale_date <= end_d]

    def active_sales(self) -> list[SaleBase]:
        return [item for item in self._records if not item.is_cancelled()]

    def total_revenue(self, exclude_cancelled: bool = True) -> float:
        total = 0.0
        for item in self._records:
            if exclude_cancelled and item.is_cancelled():
                continue
            total += item.calculate_total()
        return round(total, 2)

    def total_amount_kg(self, exclude_cancelled: bool = True) -> float:
        total = 0.0
        for item in self._records:
            if exclude_cancelled and item.is_cancelled():
                continue
            total += item.amount_kg
        return round(total, 2)

    def buyer_total_revenue(self, buyer_name: str, exclude_cancelled: bool = True) -> float:
        sales = self.filter_by_buyer(buyer_name)
        total = 0.0
        for item in sales:
            if exclude_cancelled and item.is_cancelled():
                continue
            total += item.calculate_total()
        return round(total, 2)

    def period_revenue_report(
        self,
        start_date: date | datetime | str,
        end_date: date | datetime | str,
        exclude_cancelled: bool = True,
    ) -> dict[str, object]:
        in_range = self.filter_by_date_range(start_date, end_date)
        valid_items = [k for k in in_range if not (exclude_cancelled and k.is_cancelled())]
        return {
            "baslangic": SaleBase.parse_sale_date(start_date).isoformat(),
            "bitis": SaleBase.parse_sale_date(end_date).isoformat(),
            "gecerli_satis_sayisi": len(valid_items),
            "toplam_kg": round(sum(k.amount_kg for k in valid_items), 2),
            "toplam_gelir": round(sum(k.calculate_total() for k in valid_items), 2),
        }