#Module 1: Fuel & Nourish (FuelModule)
from wellness_base import WellnessModule


class FuelModule(WellnessModule):
    def __init__(self):
        super().__init__("M1_Fuel", "Fuel & Nourish")
        self.__meal_logs = []
        self.__sugar_intake_count = 0
        self.__water_intake_ml = 0
        self.__nourishment_score = 50.0
        self._daily_score = self.__nourishment_score

    def log_entry(self, tier: str, item_name: str, water_ml: int = 0):
        valid_tiers = ["Whole Foods", "Balanced", "Ultra-Processed", "Sugar/Energy Drink"]
        if tier not in valid_tiers:
            raise ValueError(f"Invalid tier selected. Choose from: {valid_tiers}")
        if water_ml < 0:
            raise ValueError("Water intake cannot be negative.")

        entry = {"tier": tier, "item": item_name, "water_ml": water_ml}
        self.__meal_logs.append(entry)
        self.__water_intake_ml += water_ml
        if tier == "Sugar/Energy Drink":
            self.__sugar_intake_count += 1

        self.calculate_score()
        self.save_to_json(extra_data={
            "nourishment_score": self.__nourishment_score,
            "water_intake_ml": self.__water_intake_ml,
            "sugar_count": self.__sugar_intake_count
        })
        return entry

    def modify_entry(self, index: int, new_tier: str, new_item: str):
        if index < 0 or index >= len(self.__meal_logs):
            raise IndexError("Meal log entry not found.")
        self.__meal_logs[index]["tier"] = new_tier
        self.__meal_logs[index]["item"] = new_item
        self.__sugar_intake_count = sum(1 for m in self.__meal_logs if m["tier"] == "Sugar/Energy Drink")
        self.calculate_score()
        self.save_to_json(extra_data={"nourishment_score": self.__nourishment_score})

    def delete_entry(self, index: int):
        if index < 0 or index >= len(self.__meal_logs):
            raise IndexError("Meal log entry not found.")
        self.__meal_logs.pop(index)
        self.__sugar_intake_count = sum(1 for m in self.__meal_logs if m["tier"] == "Sugar/Energy Drink")
        self.calculate_score()
        self.save_to_json(extra_data={"nourishment_score": self.__nourishment_score})

    def calculate_score(self) -> float:
        if not self.__meal_logs:
            self.__nourishment_score = 50.0
        else:
            whole = sum(1 for m in self.__meal_logs if m["tier"] in ["Whole Foods", "Balanced"])
            ratio = whole / len(self.__meal_logs)
            water_bonus = min(15.0, (self.__water_intake_ml / 2000.0) * 15.0)
            self.__nourishment_score = min(100.0, (ratio * 85.0) + water_bonus)
        self._daily_score = self.__nourishment_score
        return self._daily_score

    # Overloaded behavior via optional prep_time parameter
    def get_recommendation(self, prep_time: int = None) -> str:
        if prep_time is not None:
            if prep_time <= 5:
                return "Easy-Healthy (<5 min): Whole-grain Egg & Veggie Wrap or Greek Yogurt with Oats."
            elif prep_time <= 10:
                return "Easy-Healthy (10 min): Upgrade instant noodles by adding eggs, spinach, and reduced seasoning."
            else:
                return "Easy-Healthy (20 min): Pan-seared chicken breast with steamed broccoli and brown rice."
        return self.predict_energy_crash()

    def predict_energy_crash(self) -> str:
        if self.__sugar_intake_count >= 3:
            return "ALERT: High sugar detected (3+ items). Anticipating an energy crash around 3:00 PM!"
        return "Energy levels stable. Keep hydrating with plain water."

    def display_ui(self):
        while True:
            print("\n" + "=" * 50)
            print("      MODULE 1: FUEL & NOURISH (FOOD)")
            print("=" * 50)
            print(f" Nourishment Score: {self._daily_score:.1f}/100 | Water: {self.__water_intake_ml} ml")
            print("-" * 50)
            print(" [1] Log Meal & Water Intake")
            print(" [2] Easy-Healthy Meal Recommender (By Prep Time)")
            print(" [3] Check Energy Crash Prediction")
            print(" [4] Modify / Delete Meal Log")
            print(" [0] Return to Main Dashboard")
            print("=" * 50)
            choice = input(" Select option [0-4]: ").strip()

            if choice == "1":
                print(" Tiers: 1. Whole Foods | 2. Balanced | 3. Ultra-Processed | 4. Sugar/Energy Drink")
                t_map = {"1": "Whole Foods", "2": "Balanced", "3": "Ultra-Processed", "4": "Sugar/Energy Drink"}
                t_sel = input(" Choose tier [1-4]: ").strip()
                item = input(" Enter food/drink name: ").strip()
                try:
                    water = int(input(" Water intake (ml, e.g. 250): ").strip() or "0")
                    self.log_entry(t_map.get(t_sel, "Invalid"), item, water)
                    print(f" >> Logged '{item}'. Updated Score: {self._daily_score:.1f}")
                except ValueError as e:
                    print(f" [Error] {e}")
            elif choice == "2":
                try:
                    mins = int(input(" Available prep time in minutes (5, 10, 20): ").strip())
                    print(" >> " + self.get_recommendation(mins))
                except ValueError:
                    print(" [Error] Please enter a valid integer.")
            elif choice == "3":
                print(" >> " + self.get_recommendation())
            elif choice == "4":
                if not self.__meal_logs:
                    print(" No meal logs available.")
                    continue
                for idx, m in enumerate(self.__meal_logs):
                    print(f"   [{idx}] {m['item']} ({m['tier']})")
                act = input(" Enter [M]odify or [D]elete: ").strip().upper()
                try:
                    idx = int(input(" Enter log index: ").strip())
                    if act == "M":
                        nt = input(" New tier (Whole Foods/Balanced/Ultra-Processed/Sugar/Energy Drink): ").strip()
                        ni = input(" New item name: ").strip()
                        self.modify_entry(idx, nt, ni)
                        print(" >> Log updated.")
                    elif act == "D":
                        self.delete_entry(idx)
                        print(" >> Log deleted.")
                except (ValueError, IndexError) as e:
                    print(f" [Error] {e}")
            elif choice == "0":
                break
            else:
                print(" Invalid command.")
