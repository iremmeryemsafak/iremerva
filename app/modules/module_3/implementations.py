# app/modules/module_3/implementations.py
from app.modules.module_3.base import BaseClass3

class SiloStorage(BaseClass3):
    def __init__(self, harvest_id: int, field_id: int, crop_name: str, amount_kg: float, quality: str, status: str, storage_location: str, silo_number: int, capacity_limit_kg: float):
        super().__init__(harvest_id, field_id, crop_name, amount_kg, quality, status, storage_location)
        self.__silo_number = silo_number
        self.__capacity_limit_kg = capacity_limit_kg

    @property
    def silo_number(self) -> int:
        return self.__silo_number

    @silo_number.setter
    def silo_number(self, value: int):
        if value <= 0:
            raise ValueError("Silo numarası pozitif olmalıdır!")
        self.__silo_number = value

    @property
    def capacity_limit_kg(self) -> float:
        return self.__capacity_limit_kg

    @capacity_limit_kg.setter
    def capacity_limit_kg(self, value: float):
        if value <= 0:
            raise ValueError("Kapasite limiti pozitif olmalıdır!")
        self.__capacity_limit_kg = value

    def calculate_storage_value(self) -> float:
        unit_price = 15.0
        if self.quality == "A":
            unit_price = 22.5
        elif self.quality == "B":
            unit_price = 18.0
        return self.amount_kg * unit_price

    def check_capacity(self) -> bool:
        return self.amount_kg <= self.__capacity_limit_kg


class ColdStorage(BaseClass3):
    def __init__(self, harvest_id: int, field_id: int, crop_name: str, amount_kg: float, quality: str, status: str, storage_location: str, temperature_c: float, cooling_cost_per_kg: float):
        super().__init__(harvest_id, field_id, crop_name, amount_kg, quality, status, storage_location)
        self.__temperature_c = temperature_c
        self.__cooling_cost_per_kg = cooling_cost_per_kg

    @property
    def temperature_c(self) -> float:
        return self.__temperature_c

    @temperature_c.setter
    def temperature_c(self, value: float):
        if value < -10 or value > 25:
            raise ValueError("Geçersiz soğuk hava depo sıcaklığı!")
        self.__temperature_c = value

    @property
    def cooling_cost_per_kg(self) -> float:
        return self.__cooling_cost_per_kg

    @cooling_cost_per_kg.setter
    def cooling_cost_per_kg(self, value: float):
        if value < 0:
            raise ValueError("Soğutma maliyeti negatif olamaz!")
        self.__cooling_cost_per_kg = value

    def calculate_storage_value(self) -> float:
        unit_price = 30.0
        if self.quality == "A":
            unit_price = 45.0
        elif self.quality == "B":
            unit_price = 35.0
        
        base_value = self.amount_kg * unit_price
        total_cooling_expense = self.amount_kg * self.__cooling_cost_per_kg
        return base_value - total_cooling_expense

    def is_optimal_temperature(self) -> bool:
        return 0.0 <= self.__temperature_c <= 6.0


class DryStorage(BaseClass3):
    def __init__(self, harvest_id: int, field_id: int, crop_name: str, amount_kg: float, quality: str, status: str, storage_location: str, ventilation_score: int, max_humidity: float):
        super().__init__(harvest_id, field_id, crop_name, amount_kg, quality, status, storage_location)
        self.__ventilation_score = ventilation_score
        self.__max_humidity = max_humidity

    @property
    def ventilation_score(self) -> int:
        return self.__ventilation_score

    @ventilation_score.setter
    def ventilation_score(self, value: int):
        if value < 1 or value > 10:
            raise ValueError("Havalandırma skoru 1 ile 10 arasında olmalıdır!")
        self.__ventilation_score = value

    @property
    def max_humidity(self) -> float:
        return self.__max_humidity

    @max_humidity.setter
    def max_humidity(self, value: float):
        if value < 0 or value > 100:
            raise ValueError("Nem oranı 0 ile 100 arasında olmalıdır!")
        self.__max_humidity = value

    def calculate_storage_value(self) -> float:
        unit_price = 12.0
        if self.quality == "A":
            unit_price = 16.0
        elif self.quality == "B":
            unit_price = 14.0
        return self.amount_kg * unit_price

    def is_dry_enough(self) -> bool:
        return self.__max_humidity <= 60.0