from datetime import date
from app.modules.module_4.base import SaleBase
from app.modules.module_4.implementations import ContractSale, RetailSale, WholesaleSale
from app.modules.module_4.repository import SaleRepository


def build_demo_sales() -> list[SaleBase]:
    toptan = WholesaleSale("SAT-01", "HAS-01", "Anadolu Gida", 60.0, 40.0, date(2026, 12, 2), discount_rate=0.10)
    toptan.update_status("confirmed")
    perakende = RetailSale("SAT-02", "HAS-02", "Erva Arinc", 10.0, 50.0, "2026-12-04", tax_rate=0.20)
    perakende.update_status("confirmed")
    perakende.mark_completed()
    sozlesmeli = ContractSale("SAT-03", "HAS-03", "Erva Arinc", 30.0, 60.0, "2026-12-06", discount_rate=0.15)
    return [toptan, perakende, sozlesmeli]


def run_demo() -> dict[str, object]:
    repo = SaleRepository(build_demo_sales())
    sozlesme = repo.find_by_id("SAT-03")
    ozet_kart = sozlesme.sixth_day_summary_card(distance_km=80.0) if isinstance(sozlesme, ContractSale) else ""
    kapanis_ozet = sozlesme.eighth_day_closing_summary(payment_day=4) if isinstance(sozlesme, ContractSale) else {}
    return {
        "kayit_sayisi": repo.count(),
        "toplam_gelir": repo.total_revenue(),
        "erva_toplam": repo.buyer_total_revenue("Erva Arinc"),
        "donem_raporu": repo.period_revenue_report("2026-12-01", "2026-12-10"),
        "ozet_kart": ozet_kart,
        "kapanis_ozet": kapanis_ozet,
    }


if __name__ == "__main__":
    sonuc = run_demo()
    print("Kayit Sayisi:", sonuc["kayit_sayisi"])
    print("Toplam Gelir:", sonuc["toplam_gelir"])
    print("Erva Arinc Toplam:", sonuc["erva_toplam"])
    print("Donem Raporu:", sonuc["donem_raporu"])
    print(sonuc["ozet_kart"])