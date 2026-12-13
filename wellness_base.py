"""
Superclass: WellnessModule
"""
from abc import ABC, abstractmethod
from datetime import datetime
import json
import os


class WellnessModule(ABC):
    def __init__(self, module_id: str, module_name: str):
        self._module_id = module_id
        self._module_name = module_name
        self._daily_score = 0.0
        self._last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @property
    def module_name(self) -> str:
        return self._module_name

    @property
    def daily_score(self) -> float:
        return self._daily_score

    @abstractmethod
    def log_entry(self, *args, **kwargs):
        pass

    @abstractmethod
    def calculate_score(self) -> float:
        pass

    @abstractmethod
    def get_recommendation(self, *args, **kwargs) -> str:
        pass

    def save_to_json(self, filepath: str = "vital_data.json", extra_data: dict = None) -> bool:
        self._last_updated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        data = {}
        if os.path.exists(filepath):
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)
            except (json.JSONDecodeError, IOError):
                data = {}

        payload = {
            "module_id": self._module_id,
            "module_name": self._module_name,
            "daily_score": round(self._daily_score, 2),
            "last_updated": self._last_updated,
        }
        if extra_data:
            payload.update(extra_data)

        data[self._module_id] = payload
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        return True

    @staticmethod
    def load_shared_json(filepath: str = "vital_data.json") -> dict:
        if os.path.exists(filepath):
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return {}
        return {}
