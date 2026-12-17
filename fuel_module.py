# Module 1: Fuel & Nourish (FuelModule)
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path

from wellness_base import WellnessModule


@dataclass(frozen=True)
class MealEntry:
    food_name: str
    category: str
    eaten_at: datetime


class FuelModule(WellnessModule):
    MODULE_ID = "fuel"
    WHOLE_FOODS = "Whole Foods"
    ULTRA_PROCESSED = "Ultra-Processed"
    SUGARY_DRINKS = "Sugar/Energy Drinks"
    SIMPLE_CARBS = "Sugary Foods / Refined Carbs"
    CATEGORIES = (WHOLE_FOODS, ULTRA_PROCESSED, SUGARY_DRINKS, SIMPLE_CARBS)
    CRASH_ALERT_TAGS = (SUGARY_DRINKS, SIMPLE_CARBS)

    def __init__(self, filepath: str | Path = "vital_data.json"):
        super().__init__(self.MODULE_ID, "Fuel & Nourish")
        self._filepath = Path(filepath).resolve()
        self.__meal_logs: list[MealEntry] = []
        self._water_by_date: dict[str, int] = {}
        self._load_history()

    @property
    def daily_score(self) -> float:
        return self.calculate_score()

    @property
    def water_intake_ml(self) -> int:
        return self.__water_ml

    @property
    def __water_ml(self) -> int:
        return self._water_by_date.get(date.today().isoformat(), 0)

    @property
    def __sugar_count(self) -> int:
        return sum(meal.category in self.CRASH_ALERT_TAGS for meal in self.todays_meals)

    @property
    def __nourish_idx(self) -> float:
        meals = self.todays_meals
        wholesome_count = sum(meal.category == self.WHOLE_FOODS for meal in meals)
        return round(100 * wholesome_count / len(meals), 2) if meals else 0.0

    @property
    def todays_meals(self) -> tuple[MealEntry, ...]:
        today = date.today()
        return tuple(meal for meal in self.__meal_logs if meal.eaten_at.date() == today)

    def _load_history(self) -> None:
        data = self.load_shared_json(self._filepath)
        record = data.get(self.MODULE_ID, {}) if isinstance(data, dict) else {}
        if not isinstance(record, dict):
            return

        meals = record.get("meals", [])
        if isinstance(meals, list):
            for raw in meals:
                if not isinstance(raw, dict):
                    continue

                name = raw.get("food_name")
                category = raw.get("category")
                if not isinstance(name, str) or not name.strip() or category not in self.CATEGORIES:
                    continue

                try:
                    eaten_at = datetime.fromisoformat(raw.get("eaten_at"))
                except (TypeError, ValueError):
                    continue

                self.__meal_logs.append(MealEntry(name, category, eaten_at))

        water_by_date = record.get("water_by_date", {})
        if isinstance(water_by_date, dict):
            self._water_by_date = {
                day: amount for day, amount in water_by_date.items()
                if type(amount) is int and amount >= 0
            }

    def log_entry(
        self, food_name: str, category: str, eaten_at: datetime | None = None
    ) -> MealEntry:
        food_name = food_name.strip()
        if not food_name:
            raise ValueError("Enter a food or drink name.")
        if category not in self.CATEGORIES:
            raise ValueError("Choose a food category.")

        entry = MealEntry(food_name, category, eaten_at or datetime.now())
        self.__meal_logs.append(entry)
        try:
            self.save_to_json()
        except OSError:
            self.__meal_logs.pop()
            self.calculate_score()
            raise

        return entry

    def calculate_score(self) -> float:
        self._daily_score = self.__nourish_idx
        return self._daily_score

    def log_water(self, amount_ml: int) -> int:
        if type(amount_ml) is not int or amount_ml <= 0:
            raise ValueError("Enter a positive whole number of millilitres.")

        day = date.today().isoformat()
        previous = self.water_intake_ml
        self._water_by_date[day] = previous + amount_ml

        try:
            self.save_to_json()
        except OSError:
            self._water_by_date[day] = previous
            raise

        return self.water_intake_ml

    def get_recommendation(self, prep_minutes: int) -> str:
        return self.get_meal_rec(prep_minutes)

    def get_meal_rec(self, prep_minutes: int) -> str:
        if type(prep_minutes) is not int or prep_minutes <= 0:
            raise ValueError("Enter a positive number of minutes.")
        if prep_minutes < 5:
            return "Banana and plain yoghurt."
        if prep_minutes < 10:
            return "Wholemeal toast with peanut butter and banana."
        if prep_minutes < 20:
            return "Egg-and-vegetable noodles. Add an egg and cabbage to your noodles."
        return "Rice with tofu and mixed vegetables."

    def predict_energy_crash(self, meal: MealEntry | None = None) -> str:
        return self.predict_crash(meal)

    def predict_crash(self, meal: MealEntry | None = None) -> str:
        """Use a two-hour demo rule for meals tagged as sugary or refined carbs."""
        if meal is None:
            recent_matches = [
                entry for entry in self.todays_meals
                if entry.category in self.CRASH_ALERT_TAGS
            ]
            meal = max(recent_matches, key=lambda entry: entry.eaten_at, default=None)

        if meal is None or meal.category not in self.CRASH_ALERT_TAGS:
            return ""

        estimated_time = meal.eaten_at + timedelta(hours=2)
        time_label = estimated_time.strftime("%H:%M")
        if estimated_time.date() != meal.eaten_at.date():
            time_label += " the next day"

        return f"Sugary or refined-carb item logged. Possible energy dip around {time_label}."

    def save_to_json(
        self, filepath: str | Path | None = None, extra_data: dict | None = None
    ) -> bool:
        score = self.calculate_score()
        payload = dict(extra_data or {})
        payload.update({
            "date": date.today().isoformat(),
            "nourishment_score": score,
            "water_intake_ml": self.water_intake_ml,
            "sugar_count": self.__sugar_count,
            "meals": [
                {
                    "food_name": meal.food_name,
                    "category": meal.category,
                    "eaten_at": meal.eaten_at.isoformat(timespec="seconds"),
                }
                for meal in self.__meal_logs
            ],
            "water_by_date": self._water_by_date,
        })
        return super().save_to_json(self._filepath if filepath is None else filepath, payload)

    def display_ui(self) -> None:
        from fuel_ui import show_fuel_window

        show_fuel_window(self)