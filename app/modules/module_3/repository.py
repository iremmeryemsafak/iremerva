# app/modules/module_3/repository.py
from typing import List, Optional
from app.modules.module_3.base import BaseClass3

class HarvestRepository:
    def __init__(self):
        self.__harvests: List[BaseClass3] = []

    @property
    def harvests(self) -> List[BaseClass3]:
        return self.__harvests

    def add_harvest(self, harvest: BaseClass3) -> None:
        if not isinstance(harvest, BaseClass3):
            raise TypeError("Sadece BaseClass3 türünden nesneler eklenebilir!")
        
        # Aynı ID ile kayıt var mı kontrolü
        for h in self.__harvests:
            if h.harvest_id == harvest.harvest_id:
                raise ValueError(f"Bu ID ({harvest.harvest_id}) ile zaten bir hasat mevcut!")
        
        self.__harvests.append(harvest)

    def get_all_harvests(self) -> List[BaseClass3]:
        return self.__harvests

    def get_harvest_by_id(self, harvest_id: int) -> Optional[BaseClass3]:
        for harvest in self.__harvests:
            if harvest.harvest_id == harvest_id:
                return harvest
        return None

    def remove_harvest(self, harvest_id: int) -> bool:
        harvest = self.get_harvest_by_id(harvest_id)
        if harvest:
            self.__harvests.remove(harvest)
            return True
        return False

    def get_total_count(self) -> int:
        return len(self.__harvests)