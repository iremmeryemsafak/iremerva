from datetime import date
from app.modules.module_4.repository import SatisDeposu


def demo_calistir() -> dict[str, object]:
    depo = SatisDeposu()
    depo.satis_teklifi_olustur(
        "toptan", "SAT-101", "HAS-01", "Anadolu Gida", 50.0, 40.0, date(2026, 12, 2), toplu_indirim_orani=0.10
    )
    depo.satis_teklifi_olustur(
        "perakende", "SAT-102", "HAS-02", "Erva Arinc", 12.0, 50.0, "2026-12-05", pazar_yeri="Merkez Pazar Yeri"
    )
    depo.satis_teklifi_olustur(
        "sozlesmeli", "SAT-103", "HAS-03", "Erva Arinc", 25.0, 60.0, "2026-12-08", sozlesme_fiyati=52.0
    )
    depo.satisi_onayla_ve_teslim_et("SAT-102")
    rapor = depo.donemsel_gelir_raporu_uret("2026-12-01", "2026-12-10")
    ozetler = [kayit.ozet_bilgi() for kayit in depo.tumunu_getir()]
    return {
        "kayit_sayisi": depo.kayit_sayisi(),
        "alici_toplam": depo.alici_bazinda_toplam_tutar("Erva Arinc"),
        "donem_raporu": rapor,
        "ozetler": ozetler,
    }


if __name__ == "__main__":
    cikti = demo_calistir()
    print("Kayit Sayisi:", cikti["kayit_sayisi"])
    print("Erva Arinc Toplam:", cikti["alici_toplam"])
    print("Donem Raporu:", cikti["donem_raporu"])
    for satir in cikti["ozetler"]:
        print("-", satir)