from datetime import date, datetime
from app.modules.module_4.base import SatisTemeli
from app.modules.module_4.implementations import PerakendeSatis, SozlesmeliSatis, ToptanSatis


class SatisDeposu:
    def __init__(self, kayitlar: list[SatisTemeli] | None = None) -> None:
        self._kayitlar: list[SatisTemeli] = []
        if kayitlar:
            for kayit in kayitlar:
                self.ekle(kayit)

    def ekle(self, satis: SatisTemeli) -> None:
        if not isinstance(satis, SatisTemeli):
            raise TypeError("Kayit SatisTemeli turunde olmalidir.")
        if any(mevcut.satis_id == satis.satis_id for mevcut in self._kayitlar):
            raise ValueError(f"Bu satis kimligi zaten kayitli: {satis.satis_id}")
        self._kayitlar.append(satis)

    def sil(self, satis_id: str) -> bool:
        for indeks, kayit in enumerate(self._kayitlar):
            if kayit.satis_id == satis_id:
                del self._kayitlar[indeks]
                return True
        return False

    def id_ile_bul(self, satis_id: str) -> SatisTemeli | None:
        for kayit in self._kayitlar:
            if kayit.satis_id == satis_id:
                return kayit
        return None

    def hasat_id_ile_filtrele(self, hasat_id: str) -> list[SatisTemeli]:
        if not isinstance(hasat_id, str) or not hasat_id.strip():
            raise ValueError("Hasat kimligi bos olamaz.")
        aranan = hasat_id.strip().lower()
        return [kayit for kayit in self._kayitlar if kayit.hasat_id.lower() == aranan]

    def sinif_turune_gore_filtrele(self, satis_sinifi: type[SatisTemeli]) -> list[SatisTemeli]:
        if not isinstance(satis_sinifi, type) or not issubclass(satis_sinifi, SatisTemeli):
            raise TypeError("Gecerli bir SatisTemeli alt sinifi verilmelidir.")
        return [kayit for kayit in self._kayitlar if isinstance(kayit, satis_sinifi)]

    def tumunu_getir(self) -> list[SatisTemeli]:
        return list(self._kayitlar)

    def kayit_sayisi(self) -> int:
        return len(self._kayitlar)

    def aliciya_gore_filtrele(self, alici_adi: str) -> list[SatisTemeli]:
        arama = alici_adi.strip().lower()
        if not arama:
            return []
        return [kayit for kayit in self._kayitlar if arama in kayit.alici_adi.lower()]

    def duruma_gore_filtrele(self, durum: str) -> list[SatisTemeli]:
        arama = durum.strip().lower()
        return [kayit for kayit in self._kayitlar if kayit.durum.lower() == arama]

    def tarih_araligina_gore_filtrele(
        self, baslangic_tarihi: date | datetime | str, bitis_tarihi: date | datetime | str
    ) -> list[SatisTemeli]:
        baslangic = SatisTemeli.tarih_cozumle(baslangic_tarihi)
        bitis = SatisTemeli.tarih_cozumle(bitis_tarihi)
        if bitis < baslangic:
            raise ValueError("Bitis tarihi baslangic tarihinden once olamaz.")
        return [kayit for kayit in self._kayitlar if baslangic <= kayit.satis_tarihi <= bitis]

    def satis_teklifi_olustur(
        self,
        satis_turu: str,
        satis_id: str,
        hasat_id: str,
        alici_adi: str,
        miktar_kg: float,
        birim_fiyat: float,
        satis_tarihi: date | datetime | str,
        **ek_parametreler,
    ) -> SatisTemeli:
        tur = satis_turu.strip().lower()
        if tur in ("wholesale", "toptan"):
            satis: SatisTemeli = ToptanSatis(
                satis_id=satis_id,
                hasat_id=hasat_id,
                alici_adi=alici_adi,
                miktar_kg=miktar_kg,
                birim_fiyat=birim_fiyat,
                satis_tarihi=satis_tarihi,
                durum="offered",
                **ek_parametreler,
            )
        elif tur in ("retail", "perakende"):
            satis = PerakendeSatis(
                satis_id=satis_id,
                hasat_id=hasat_id,
                alici_adi=alici_adi,
                miktar_kg=miktar_kg,
                birim_fiyat=birim_fiyat,
                satis_tarihi=satis_tarihi,
                durum="offered",
                **ek_parametreler,
            )
        elif tur in ("contract", "sozlesmeli"):
            satis = SozlesmeliSatis(
                satis_id=satis_id,
                hasat_id=hasat_id,
                alici_adi=alici_adi,
                miktar_kg=miktar_kg,
                birim_fiyat=birim_fiyat,
                satis_tarihi=satis_tarihi,
                durum="offered",
                **ek_parametreler,
            )
        else:
            raise ValueError(f"Gecersiz satis turu: {satis_turu}")
        self.ekle(satis)
        return satis

    def satisi_onayla_ve_teslim_et(self, satis_id: str) -> SatisTemeli:
        satis = self._kayit_getir(satis_id)
        satis.satisi_onayla()
        satis.satisi_teslim_et()
        return satis

    def satisi_iptal_et(self, satis_id: str) -> SatisTemeli:
        satis = self._kayit_getir(satis_id)
        if satis.teslim_edildi_mi():
            raise ValueError("Teslim edilmis satis iptal edilemez.")
        satis.satisi_iptal_et()
        return satis

    def ture_gore_tutar_hesapla(self, satis_id: str) -> float:
        satis = self._kayit_getir(satis_id)
        return satis.toplam_tutar_hesapla()

    def aliciya_gore_satis_listele(self, alici_adi: str) -> list[SatisTemeli]:
        return self.aliciya_gore_filtrele(alici_adi)

    def alici_bazinda_toplam_tutar(self, alici_adi: str, iptalleri_haric_tut: bool = True) -> float:
        satislar = self.aliciya_gore_filtrele(alici_adi)
        toplam = 0.0
        for kayit in satislar:
            if iptalleri_haric_tut and kayit.iptal_edildi_mi():
                continue
            toplam += kayit.toplam_tutar_hesapla()
        return round(toplam, 2)

    def alici_ozet_raporu(self, alici_adi: str, iptalleri_haric_tut: bool = True) -> dict[str, object]:
        kayitlar = [
            k
            for k in self.aliciya_gore_filtrele(alici_adi)
            if not (iptalleri_haric_tut and k.iptal_edildi_mi())
        ]
        return {
            "alici_adi": alici_adi.strip(),
            "satis_sayisi": len(kayitlar),
            "toplam_miktar_kg": round(sum(k.miktar_kg for k in kayitlar), 2),
            "toplam_tutar": round(sum(k.toplam_tutar_hesapla() for k in kayitlar), 2),
        }

    def donemsel_gelir_raporu_uret(
        self,
        baslangic_tarihi: date | datetime | str,
        bitis_tarihi: date | datetime | str,
        iptalleri_haric_tut: bool = True,
    ) -> dict[str, object]:
        baslangic = SatisTemeli.tarih_cozumle(baslangic_tarihi)
        bitis = SatisTemeli.tarih_cozumle(bitis_tarihi)
        kayitlar = self.tarih_araligina_gore_filtrele(baslangic, bitis)
        aktif_kayitlar = [k for k in kayitlar if not (iptalleri_haric_tut and k.iptal_edildi_mi())]
        ture_gore = {"toptan": 0.0, "perakende": 0.0, "sozlesmeli": 0.0}
        for kayit in aktif_kayitlar:
            tutar = kayit.toplam_tutar_hesapla()
            if isinstance(kayit, ToptanSatis):
                ture_gore["toptan"] = round(ture_gore["toptan"] + tutar, 2)
            elif isinstance(kayit, PerakendeSatis):
                ture_gore["perakende"] = round(ture_gore["perakende"] + tutar, 2)
            elif isinstance(kayit, SozlesmeliSatis):
                ture_gore["sozlesmeli"] = round(ture_gore["sozlesmeli"] + tutar, 2)
        return {
            "baslangic_tarihi": baslangic.isoformat(),
            "bitis_tarihi": bitis.isoformat(),
            "satis_sayisi": len(aktif_kayitlar),
            "toplam_miktar_kg": round(sum(k.miktar_kg for k in aktif_kayitlar), 2),
            "toplam_gelir": round(sum(k.toplam_tutar_hesapla() for k in aktif_kayitlar), 2),
            "ture_gore_gelir": ture_gore,
        }

    def toplam_gelir(self, iptalleri_haric_tut: bool = True) -> float:
        toplam = 0.0
        for kayit in self._kayitlar:
            if iptalleri_haric_tut and kayit.iptal_edildi_mi():
                continue
            toplam += kayit.toplam_tutar_hesapla()
        return round(toplam, 2)

    def _kayit_getir(self, satis_id: str) -> SatisTemeli:
        satis = self.id_ile_bul(satis_id)
        if satis is None:
            raise KeyError(f"Satis kaydi bulunamadi: {satis_id}")
        return satis