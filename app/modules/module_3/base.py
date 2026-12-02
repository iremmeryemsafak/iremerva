# app/modules/module_3/base.py
from abc import ABC, abstractmethod

class BaseClass3(ABC):
    def __init__(self, harvest_id: int, field_id: int, crop_name: str, amount_kg: float, quality: str, status: str, storage_location: str = "Ana Depo"):
        self.__harvest_id = harvest_id
        self.__field_id = field_id
        self.__crop_name = crop_name
        self.__amount_kg = amount_kg
        self.__quality = quality
        self.__status = status
        self.__storage_location = storage_location

    @property
    def harvest_id(self) -> int:
        return self.__harvest_id

    @property
    def field_id(self) -> int:
        return self.__field_id

    @field_id.setter
    def field_id(self, value: int):
        if value <= 0:
            raise ValueError("Parsel ID pozitif olmalıdır!")
        self.__field_id = value

    @property
    def crop_name(self) -> str:
        return self.__crop_name

    @crop_name.setter
    def crop_name(self, value: str):
        if not value:
            raise ValueError("Ürün adı boş olamaz!")
        self.__crop_name = value

    @property
    def amount_kg(self) -> float:
        return self.__amount_kg

    @amount_kg.setter
    def amount_kg(self, value: float):
        if value < 0:
            raise ValueError("Hasat miktarı negatif olamaz!")
        self.__amount_kg = value

    @property
    def quality(self) -> str:
        return self.__quality

    @quality.setter
    def quality(self, value: str):
        valid_qualities = ["A", "B", "C", "D"]
        if value not in valid_qualities:
            raise ValueError("Geçersiz kalite!")
        self.__quality = value

    @property
    def status(self) -> str:
        return self.__status

    @status.setter
    def status(self, value: str):
        valid_statuses = ["recorded", "stored", "spoiled", "sold"]
        if value not in valid_statuses:
            raise ValueError("Geçersiz durum!")
        self.__status = value

    @property
    def storage_location(self) -> str:
        return self.__storage_location

    @storage_location.setter
    def storage_location(self, value: str):
        if not value:
            raise ValueError("Depo konumu boş olamaz!")
        self.__storage_location = value

    def is_high_quality(self) -> bool:
        return self.__quality in ["A", "B"]

    def update_amount(self, extra_kg: float) -> None:
        if self.__amount_kg + extra_kg < 0:
            raise ValueError("Toplam miktar negatif olamaz!")
        self.__amount_kg += extra_kg

    def get_summary(self) -> str:
        return f"Hasat ID: {self.__harvest_id} - {self.__crop_name} ({self.__amount_kg} kg)"

    @abstractmethod
    def calculate_storage_value(self) -> float:
        pass