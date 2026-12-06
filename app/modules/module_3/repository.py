# app/modules/module_3/repository.py
from typing import List, Optional
from app.modules.module_3.base import BaseClass3

class HarvestRepository:
    def __init__(self):
        self.__hasatlar: List[BaseClass3] = []

    @property
    def hasatlar(self) -> List[BaseClass3]:
        return self.__hasatlar

    def hasat_ekle(self, hasat: BaseClass3) -> None:
        if not isinstance(hasat, BaseClass3):
            raise TypeError("Sadece BaseClass3 türünden nesneler eklenebilir!")
        
        for h in self.__hasatlar:
            if h.hasat_id == hasat.hasat_id:
                raise ValueError(f"Bu ID ({hasat.hasat_id}) ile zaten bir hasat mevcut!")
        
        self.__hasatlar.append(hasat)

    def tum_hasatlari_getir(self) -> List[BaseClass3]:
        return self.__hasatlar

    def id_gore_hasat_getir(self, hasat_id: int) -> Optional[BaseClass3]:
        for hasat in self.__hasatlar:
            if hasat.hasat_id == hasat_id:
                return hasat
        return None

    def hasat_sil(self, hasat_id: int) -> bool:
        hasat = self.id_gore_hasat_getir(hasat_id)
        if hasat:
            self.__hasatlar.remove(hasat)
            return True
        return False

    def toplam_kayit_sayisi(self) -> int:
        return len(self.__hasatlar)

    def urun_ismine_gore_ara(self, urun_adi: str) -> List[BaseClass3]:
        bulunan_urunler = []
        for hasat in self.__hasatlar:
            if urun_adi.lower() in hasat.urun_adi.lower():
                bulunan_urunler.append(hasat)
        return bulunan_urunler

    def kaliteye_gore_filtrele(self, kalite: str) -> List[BaseClass3]:
        filtrelenenler = []
        for hasat in self.__hasatlar:
            if hasat.kalite.upper() == kalite.upper():
                filtrelenenler.append(hasat)
        return filtrelenenler

    def toplam_miktar_kg_hesapla(self) -> float:
        toplam_kg = 0.0
        for hasat in self.__hasatlar:
            toplam_kg += hasat.miktar_kg
        return toplam_kg

    def toplam_depo_degeri_hesapla(self) -> float:
        toplam_deger = 0.0
        for hasat in self.__hasatlar:
            toplam_deger += hasat.depo_degeri_hesapla()
        return toplam_deger