from app.modules.module_4.base import SaleBase


class WholesaleSale(SaleBase):
    """Toptan satis sinifi."""

    def __init__(
        self,
        sale_id: str,
        harvest_id: str,
        buyer_name: str,
        amount_kg: float,
        unit_price: float,
        sale_date,
        status: str = "offered",
        discount_rate: float = 0.10,
    ) -> None:
        super().__init__(sale_id, harvest_id, buyer_name, amount_kg, unit_price, sale_date, status)
        self._discount_rate = 0.10
        self.discount_rate = discount_rate

    @property
    def discount_rate(self) -> float:
        return self._discount_rate

    @discount_rate.setter
    def discount_rate(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not (0.0 <= value < 1.0):
            raise ValueError("Indirim orani 0 ile 1 arasinda olmalidir.")
        self._discount_rate = float(value)

    def discount_amount(self) -> float:
        return round(self.base_amount() * self._discount_rate, 2)

    def calculate_total(self) -> float:
        return round(self.base_amount() - self.discount_amount(), 2)

    def summary(self) -> str:
        return f"Toptan Satis: {self._amount_kg} kg, Toplam Tutar: {self.calculate_total():.2f}"


class RetailSale(SaleBase):
    """Perakende satis sinifi."""

    def __init__(
        self,
        sale_id: str,
        harvest_id: str,
        buyer_name: str,
        amount_kg: float,
        unit_price: float,
        sale_date,
        status: str = "offered",
        tax_rate: float = 0.20,
    ) -> None:
        super().__init__(sale_id, harvest_id, buyer_name, amount_kg, unit_price, sale_date, status)
        self._tax_rate = 0.20
        self.tax_rate = tax_rate

    @property
    def tax_rate(self) -> float:
        return self._tax_rate

    @tax_rate.setter
    def tax_rate(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Vergi orani negatif olamaz.")
        self._tax_rate = float(value)

    def tax_amount(self) -> float:
        return round(self.base_amount() * self._tax_rate, 2)

    def calculate_total(self) -> float:
        return round(self.base_amount() + self.tax_amount(), 2)

    def summary(self) -> str:
        return f"Perakende Satis: {self._amount_kg} kg, Toplam Tutar: {self.calculate_total():.2f}"


class ContractSale(SaleBase):
    """Sozlesmeli satis sinifi."""

    def __init__(
        self,
        sale_id: str,
        harvest_id: str,
        buyer_name: str,
        amount_kg: float,
        unit_price: float,
        sale_date,
        status: str = "offered",
        discount_rate: float = 0.15,
    ) -> None:
        super().__init__(sale_id, harvest_id, buyer_name, amount_kg, unit_price, sale_date, status)
        self._discount_rate = 0.15
        self.discount_rate = discount_rate

    @property
    def discount_rate(self) -> float:
        return self._discount_rate

    @discount_rate.setter
    def discount_rate(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not (0.0 <= value < 1.0):
            raise ValueError("Indirim orani 0 ile 1 arasinda olmalidir.")
        self._discount_rate = float(value)

    def set_discount_rate(self, new_rate: float) -> None:
        self.discount_rate = new_rate

    def discount_amount(self) -> float:
        return round(self.base_amount() * self._discount_rate, 2)

    def calculate_total(self) -> float:
        return round(self.base_amount() - self.discount_amount(), 2)

    def summary(self) -> str:
        return f"Sozlesmeli Satis: {self._amount_kg} kg, Toplam Tutar: {self.calculate_total():.2f}"

    def is_valid_contract(self) -> bool:
        return self._amount_kg > 0 and self._unit_price > 0 and not self.is_cancelled()

    def unit_net_price(self) -> float:
        return round(self.calculate_total() / self._amount_kg, 2)

    def discount_percentage(self) -> float:
        base = self.base_amount()
        if base <= 0:
            return 0.0
        return round((self.discount_amount() / base) * 100, 2)

    def tiered_discount_amount(self) -> float:
        base = self.base_amount()
        if base <= 0:
            return 0.0
        rate = self.discount_percentage()
        if base >= 2000.0:
            rate = min(35.0, rate + 5.0)
        elif base >= 1000.0:
            rate = min(30.0, rate + 2.5)
        return round(base * (rate / 100.0), 2)

    def discounted_amount(self) -> float:
        return round(max(0.0, self.base_amount() - self.tiered_discount_amount()), 2)

    def tax_amount(self, tax_rate: float = 0.10) -> float:
        if tax_rate < 0:
            raise ValueError("Vergi orani negatif olamaz.")
        return round(self.discounted_amount() * tax_rate, 2)

    def total_with_shipping_and_tax(self, shipping_fee: float = 0.0, tax_rate: float = 0.10) -> float:
        if shipping_fee < 0:
            raise ValueError("Kargo ucreti negatif olamaz.")
        return round(self.discounted_amount() + self.tax_amount(tax_rate) + float(shipping_fee), 2)

    def total_with_shipping(self, shipping_fee: float = 0.0) -> float:
        if shipping_fee < 0:
            raise ValueError("Kargo ucreti negatif olamaz.")
        return round(self.calculate_total() + float(shipping_fee), 2)

    def early_payment_discount(self, payment_day: int, rate: float = 0.05) -> float:
        if payment_day < 0 or payment_day > 30:
            raise ValueError("Odeme gunu 0 ile 30 arasinda olmalidir.")
        if rate < 0 or rate > 0.5:
            raise ValueError("Erken odeme orani 0.0 ile 0.5 arasinda olmalidir.")
        if self.is_cancelled() or not self.is_order_valid():
            return 0.0
        if payment_day <= 7:
            effective_rate = rate
        elif payment_day <= 15:
            effective_rate = round(rate * 0.5, 4)
        else:
            effective_rate = 0.0
        return round(self.discounted_amount() * effective_rate, 2)

    def net_payable_amount(
        self,
        payment_day: int = 0,
        early_rate: float = 0.05,
        shipping_fee: float = 0.0,
        tax_rate: float = 0.0,
    ) -> float:
        if shipping_fee < 0:
            raise ValueError("Kargo ucreti negatif olamaz.")
        if tax_rate < 0 or tax_rate > 1:
            raise ValueError("Vergi orani 0.0 ile 1.0 arasinda olmalidir.")
        early_disc = self.early_payment_discount(payment_day, early_rate)
        after_disc = max(0.0, round(self.discounted_amount() - early_disc, 2))
        tax = round(after_disc * tax_rate, 2)
        return round(after_disc + tax + float(shipping_fee), 2)

    def early_closing_amount(
        self,
        payment_day: int = 0,
        early_rate: float = 0.05,
        shipping_fee: float = 0.0,
        tax_rate: float = 0.0,
    ) -> float:
        net = self.net_payable_amount(payment_day, early_rate, shipping_fee, tax_rate)
        if self.is_cancelled():
            return 0.0
        extra = round(net * 0.02, 2) if payment_day <= 7 else 0.0
        return round(max(0.0, net - extra), 2)

    def return_deduction_amount(self, deduction_rate: float = 0.10) -> float:
        if deduction_rate < 0 or deduction_rate > 1:
            raise ValueError("Kesinti orani 0.0 ile 1.0 arasinda olmalidir.")
        if self.is_cancelled():
            return 0.0
        return round(self.discounted_amount() * deduction_rate, 2)

    def net_return_amount(self, deduction_rate: float = 0.10) -> float:
        if deduction_rate < 0 or deduction_rate > 1:
            raise ValueError("Kesinti orani 0.0 ile 1.0 arasinda olmalidir.")
        if self.is_cancelled():
            return 0.0
        return round(max(0.0, self.discounted_amount() - self.return_deduction_amount(deduction_rate)), 2)

    def installment_schedule(
        self,
        installment_count: int,
        shipping_fee: float = 0.0,
        tax_rate: float = 0.0,
    ) -> list[dict[str, float | int]]:
        if installment_count <= 0 or installment_count > 24:
            raise ValueError("Taksit sayisi 1 ile 24 arasinda olmalidir.")
        total = self.total_with_shipping_and_tax(shipping_fee, tax_rate)
        part = round(total / installment_count, 2)
        schedule: list[dict[str, float | int]] = []
        paid = 0.0
        for idx in range(1, installment_count + 1):
            if idx == installment_count:
                amount = round(total - paid, 2)
                remaining = 0.0
            else:
                amount = part
                paid = round(paid + amount, 2)
                remaining = round(max(0.0, total - paid), 2)
            schedule.append({"taksit_no": idx, "tutar": amount, "kalan_bakiye": remaining})
        return schedule

    def payment_eligibility_check(
        self,
        budget: float,
        installment_count: int = 1,
        shipping_fee: float = 0.0,
        tax_rate: float = 0.0,
    ) -> dict[str, float | bool]:
        if budget < 0:
            raise ValueError("Butce negatif olamaz.")
        schedule = self.installment_schedule(installment_count, shipping_fee, tax_rate)
        first_inst = float(schedule[0]["tutar"])
        total = self.total_with_shipping_and_tax(shipping_fee, tax_rate)
        return {
            "uygun_mu": budget >= first_inst,
            "ilk_taksit": first_inst,
            "genel_toplam": total,
            "butce": round(float(budget), 2),
            "fark": round(budget - first_inst, 2),
        }

    def unit_cost_summary(self, shipping_fee: float = 0.0, tax_rate: float = 0.0) -> dict[str, float]:
        if self._amount_kg <= 0:
            raise ValueError("Miktar sifirdan buyuk olmalidir.")
        total = self.total_with_shipping_and_tax(shipping_fee, tax_rate)
        return {
            "kg_basi_tutar": round(total / self._amount_kg, 2),
            "genel_toplam": total,
            "toplam_kg": round(float(self._amount_kg), 2),
        }

    def detailed_summary_dict(self) -> dict[str, object]:
        return {
            "satis_no": self._sale_id,
            "hasat_no": self._harvest_id,
            "alici": self._buyer_name,
            "miktar_kg": self._amount_kg,
            "indirim_tutari": self.discount_amount(),
            "net_tutar": self.calculate_total(),
            "durum": self.status_label(),
        }

    def invoice_line(self, shipping_fee: float = 0.0) -> str:
        net = self.total_with_shipping(shipping_fee)
        return (
            f"Fatura [{self._sale_id}] | Alici: {self._buyer_name} | "
            f"Miktar: {self._amount_kg} kg | Durum: {self.status_label()} | "
            f"Genel Toplam: {net:.2f}"
        )

    def short_order_note(self) -> str:
        return f"Siparis [{self._sale_id}] | Musteri: {self._buyer_name} | Indirimli Tutar: {self.discounted_amount():.2f}"

    def detailed_sale_report(self, shipping_fee: float = 0.0, tax_rate: float = 0.10) -> str:
        base = self.base_amount()
        disc = self.tiered_discount_amount()
        discounted = self.discounted_amount()
        tax = self.tax_amount(tax_rate)
        grand = self.total_with_shipping_and_tax(shipping_fee, tax_rate)
        valid_txt = "Gecerli" if self.is_order_valid() else "Gecersiz/Iptal"
        cancel_txt = "Iptal Edilebilir" if self.is_cancellable() else "Iptal Edilemez"
        return (
            f"Detayli Rapor [{self._sale_id}] | Musteri: {self._buyer_name} | "
            f"Gecerlilik: {valid_txt} | Iptal Durumu: {cancel_txt} | "
            f"Miktar: {self._amount_kg:.2f} kg | Birim Fiyat: {self._unit_price:.2f} | "
            f"Taban Tutar: {base:.2f} | Indirim: {disc:.2f} | "
            f"Indirimli Tutar: {discounted:.2f} | Vergi: {tax:.2f} | "
            f"Kargo: {shipping_fee:.2f} | Genel Toplam: {grand:.2f}"
        )

    def invoice_items_summary(self, shipping_fee: float = 0.0, tax_rate: float = 0.0) -> dict[str, float | str]:
        return {
            "siparis_id": self._sale_id,
            "musteri": self._buyer_name,
            "ara_toplam": self.base_amount(),
            "indirim_tutari": self.tiered_discount_amount(),
            "indirimli_tutar": self.discounted_amount(),
            "kargo_ucreti": round(float(shipping_fee), 2),
            "vergi_tutari": self.tax_amount(tax_rate),
            "genel_toplam": self.total_with_shipping_and_tax(shipping_fee, tax_rate),
        }

    def contract_summary_line(self, shipping_fee: float = 0.0, tax_rate: float = 0.0) -> str:
        code = self.contract_status_code()
        grand = self.total_with_shipping_and_tax(shipping_fee, tax_rate)
        return f"[{code}] #{self._sale_id} - {self._buyer_name} | Toplam: {grand:.2f} TL"

    def sixth_day_summary_card(
        self,
        distance_km: float = 50.0,
        shipping_fee: float = 0.0,
        tax_rate: float = 0.0,
    ) -> str:
        items = self.invoice_items_summary(shipping_fee, tax_rate)
        code = self.contract_status_code()
        if code == "AKTIF":
            days = self.delivery_days_by_distance(distance_km)
            est_date = self.estimated_delivery_date(distance_km)
        else:
            days = 0
            est_date = "-"
        return (
            f"Siparis: {items['siparis_id']} | Durum: {code}\n"
            f"Musteri: {items['musteri']}\n"
            f"Ara Toplam: {items['ara_toplam']:.2f} | Indirim: {items['indirim_tutari']:.2f}\n"
            f"Vergi: {items['vergi_tutari']:.2f} | Kargo: {items['kargo_ucreti']:.2f}\n"
            f"Genel Toplam: {items['genel_toplam']:.2f}\n"
            f"Teslimat: {days} gun ({est_date})"
        )

    def seventh_day_detail_report(
        self,
        payment_day: int = 0,
        early_rate: float = 0.05,
        shipping_fee: float = 0.0,
        tax_rate: float = 0.0,
    ) -> str:
        line = self.contract_summary_line(shipping_fee, tax_rate)
        prio = self.priority_level(shipping_fee, tax_rate)
        closing = self.early_closing_amount(payment_day, early_rate, shipping_fee, tax_rate)
        return f"{line} | Oncelik: {prio} | Erken Kapanis: {closing:.2f} TL"

    def eighth_day_closing_summary(
        self,
        payment_day: int = 0,
        early_rate: float = 0.05,
        shipping_fee: float = 0.0,
        tax_rate: float = 0.0,
        deduction_rate: float = 0.10,
    ) -> dict[str, object]:
        report = self.seventh_day_detail_report(payment_day, early_rate, shipping_fee, tax_rate)
        cost = self.unit_cost_summary(shipping_fee, tax_rate)
        net_ret = self.net_return_amount(deduction_rate)
        return {
            "rapor": report,
            "kg_basi_tutar": cost["kg_basi_tutar"],
            "net_iade_tutari": net_ret,
        }