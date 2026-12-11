from app.modules.module_1.implementations import (
    Base1SubClass1, Base1SubClass2
)

from app.modules.module_2.implementations import (
    Base2SubClass1, Base2SubClass2
)

from app.modules.module_3.implementations import (
    Base3SubClass1, Base3SubClass2
)

from app.modules.module_4.implementations import (
    Base4SubClass1, Base4SubClass2
)

def run_demo():
    print("=== PROJECT MENU ===")

    # Ogrenci 1 (Modul 1)
    base_1 = [
        Base1SubClass1("parametre1"),
        Base1SubClass2("parametre2")
    ]
    for n in base_1:
        n.method1()

    # Ogrenci 2 (Modul 2)
    base_2 = [
        Base2SubClass1("parametre3"),
        Base2SubClass2("parametre4")
    ]
    for n in base_2:
        n.method2()

        
    # Ogrenci 3 (Modul 3)
    base_3 = [
        Base3SubClass1("parametre5"),
        Base3SubClass2("parametre6")
    ]
    for p in base_3:
        p.method3()

    # Ogrenci 4 (Modul 4)
    object1 = Base4SubClass1("parametre7")
    object2 = Base4SubClass2("parametre8")
    object1.method4()
    object2.method4()
import re
from datetime import date
from typing import Optional

from app.modules.module_3.base import BaseClass3
from app.modules.module_3.implementations import ColdStorage, DryStorage, SiloStorage
from app.modules.module_3.repository import HarvestRepository
from app.modules.module_4.implementations import PerakendeSatis, SozlesmeliSatis, ToptanSatis
from app.modules.module_4.repository import SatisDeposu


def hasat_id_int_yap(hasat_id: int | str) -> int:
    """Satis tarafindaki str hasat_id degerini (ornegin 'HAS-1' veya '1') depo icin int'e cevirir."""
    if isinstance(hasat_id, int):
        return hasat_id
    metin = str(hasat_id).strip()
    if metin.isdigit():
        return int(metin)
    eslesme = re.search(r"(\d+)$", metin)
    if eslesme:
        return int(eslesme.group(1))
    raise ValueError(f"Gecersiz hasat kimligi donusumu: {hasat_id}")


def hasat_id_str_yap(hasat_id: int | str) -> str:
    """Depodaki int hasat_id degerini satis modulunun bekledigi bos olmayan str formata cevirir."""
    if isinstance(hasat_id, int):
        return f"HAS-{hasat_id}"
    temiz = str(hasat_id).strip()
    if not temiz:
        raise ValueError("Hasat kimligi bos olamaz.")
    return temiz


def silo_doluluk_tazele(kayit: Optional[BaseClass3]) -> None:
    """Kayit SiloStorage ise doluluk oranini mevcut miktara gore gunceller."""
    if isinstance(kayit, SiloStorage):
        kayit.doluluk_guncelle()


def depo_ve_satis_bagla_ve_teslim_et(
    depo: HarvestRepository,
    satis_deposu: SatisDeposu,
    satis_turu: str,
    satis_id: str,
    hasat_id_no: int,
    alici_adi: str,
    miktar_kg: float,
    birim_fiyat: float,
    satis_tarihi: date | str,
    teslim_edilsin_mi: bool = True,
    **ek_parametreler,
):
    kayit = depo.id_ile_bul(hasat_id_no)
    if kayit is None:
        raise ValueError(f"Depoda hasat kaydi bulunamadi: {hasat_id_no}")
    if not kayit.satisa_hazir_mi():
        raise ValueError(f"Hasat kaydi satisa hazir degil (ID={hasat_id_no}, durum={kayit.durum}).")
    if miktar_kg <= 0 or kayit.miktar_kg < miktar_kg:
        raise ValueError(
            f"Depoda yeterli stok yok (ID={hasat_id_no}, mevcut={kayit.miktar_kg} kg, istenen={miktar_kg} kg)."
        )

    satis = satis_deposu.satis_teklifi_olustur(
        satis_turu=satis_turu,
        satis_id=satis_id,
        hasat_id=hasat_id_str_yap(hasat_id_no),
        alici_adi=alici_adi,
        miktar_kg=miktar_kg,
        birim_fiyat=birim_fiyat,
        satis_tarihi=satis_tarihi,
        **ek_parametreler,
    )

    if teslim_edilsin_mi:
        satis_deposu.satisi_onayla_ve_teslim_et(satis_id)
        depo_hasat_id = hasat_id_int_yap(satis.hasat_id)
        guncellendi = depo.miktar_guncelle_by_id(depo_hasat_id, -satis.miktar_kg)
        if not guncellendi:
            raise RuntimeError(f"Depo miktari guncellenemedi: {depo_hasat_id}")

        guncel_kayit = depo.id_ile_bul(depo_hasat_id)
        silo_doluluk_tazele(guncel_kayit)

        if guncel_kayit is not None and guncel_kayit.miktar_kg == 0.0:
            depo.durum_guncelle_by_id(depo_hasat_id, "sold")

    return satis


def run_demo() -> None:
    print("=== AKILLI TARIM YONETIM SISTEMI - DEPO & SATIS ENTEGRASYONU ===")

    depo = HarvestRepository()
    satis_deposu = SatisDeposu()

    # Modul 3 (Depo) kayitlari
    silo_kayit = SiloStorage(
        hasat_id=1,
        parsel_id=101,
        urun_adi="Bugday",
        miktar_kg=4500.0,
        kalite="A",
        durum="stored",
        depo_konumu="Kuzey Silo 1",
        silo_numarasi=1,
        kapasite_limiti_kg=8000.0,
    )
    silo_doluluk_tazele(silo_kayit)

    soguk_kayit = ColdStorage(
        hasat_id=2,
        parsel_id=102,
        urun_adi="Elma",
        miktar_kg=1800.0,
        kalite="B",
        durum="stored",
        depo_konumu="Soguk Hava Odasi 2",
        sicaklik_c=3.0,
        kg_basina_sogutma_maliyeti=1.25,
    )

    kuru_kayit = DryStorage(
        hasat_id=3,
        parsel_id=103,
        urun_adi="Kirmizi Mercimek",
        miktar_kg=3200.0,
        kalite="A",
        durum="stored",
        depo_konumu="Kuru Ambar A",
        havalandirma_skoru=8,
        maksimum_nem=48.0,
        ilaclandi_mi=True,
    )

    depo_kayitlari: list[BaseClass3] = [silo_kayit, soguk_kayit, kuru_kayit]
    for kayit in depo_kayitlari:
        depo.hasat_ekle(kayit)
        print("[DEPO]", kayit.ozet_getir(), "| Deger:", f"{kayit.depo_degeri_hesapla():.2f} TL")

    # Modul 4 (Satis) baglantisi ve teslimat akisi
    toptan_satis = depo_ve_satis_bagla_ve_teslim_et(
        depo=depo,
        satis_deposu=satis_deposu,
        satis_turu="toptan",
        satis_id="SAT-01",
        hasat_id_no=1,
        alici_adi="Anadolu Gida",
        miktar_kg=1500.0,
        birim_fiyat=24.0,
        satis_tarihi=date(2026, 12, 10),
        teslim_edilsin_mi=True,
        toplu_indirim_orani=0.10,
    )

    perakende_satis = depo_ve_satis_bagla_ve_teslim_et(
        depo=depo,
        satis_deposu=satis_deposu,
        satis_turu="perakende",
        satis_id="SAT-02",
        hasat_id_no=2,
        alici_adi="Erva Arinc",
        miktar_kg=300.0,
        birim_fiyat=48.0,
        satis_tarihi="2026-12-10",
        teslim_edilsin_mi=True,
        pazar_yeri="Merkez Pazar Yeri",
        tezgah_ucreti=20.0,
    )

    sozlesmeli_satis = depo_ve_satis_bagla_ve_teslim_et(
        depo=depo,
        satis_deposu=satis_deposu,
        satis_turu="sozlesmeli",
        satis_id="SAT-03",
        hasat_id_no=3,
        alici_adi="Ege Tarim",
        miktar_kg=500.0,
        birim_fiyat=35.0,
        satis_tarihi="2026-12-10",
        teslim_edilsin_mi=False,
        sozlesme_fiyati=32.0,
        sozlesme_kodu="SZL-2026-01",
    )

    print("\n--- SATIS KAYITLARI ---")
    for satis in [toptan_satis, perakende_satis, sozlesmeli_satis]:
        print("[SATIS]", satis.ozet_bilgi(), "| Durum:", satis.durum)

    print("\n--- TESLIMAT SONRASI DEPO DURUMU ---")
    for satir in depo.ozet_rapor_olustur():
        print("[DEPO-GUNCEL]", satir)

    guncel_silo = depo.id_ile_bul(1)
    if isinstance(guncel_silo, SiloStorage):
        print("[SILO]", guncel_silo.silo_bilgisi_getir())

    print("Toplam Satis Geliri:", f"{satis_deposu.toplam_gelir():.2f} TL")


if __name__ == "__main__":
    run_demo()
