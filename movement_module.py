# Module 3: Rise & Active (MovementModule)
from wellness_base import WellnessModule


class MovementModule(WellnessModule):
    def __init__(
        self,
        active_minutes: int = 20,
        sedentary_minutes: int = 45,
        step_count: int = 3500,
        vitality_points: int = 50,
    ):
        super().__init__("M3_Movement", "Rise & Active")
        self.__active_minutes: int = active_minutes
        self.__sedentary_minutes: int = sedentary_minutes
        self.__step_count: int = step_count
        self.__vitality_points: int = vitality_points
        self.__activity_logs: list[dict] = []
        self._daily_score: float = self.calculate_score()

    @property
    def active_minutes(self) -> int:
        return self.__active_minutes

    @property
    def sedentary_minutes(self) -> int:
        return self.__sedentary_minutes

    @property
    def step_count(self) -> int:
        return self.__step_count

    @property
    def vitality_points(self) -> int:
        return self.__vitality_points

    def log_entry(self, minutes: int, steps: int = 0, break_completed: bool = False) -> int:
        if minutes < 0 or steps < 0:
            raise ValueError("Active minutes and steps cannot be negative.")

        self.__active_minutes += minutes
        self.__step_count += steps
        earned = (minutes // 2) + (10 if break_completed else 0)
        self.__vitality_points += earned
        if break_completed:
            self.__sedentary_minutes = 0
        else:
            self.__sedentary_minutes = max(0, self.__sedentary_minutes - minutes)

        self.__activity_logs.append({
            "minutes": minutes,
            "steps": steps,
            "break_completed": break_completed,
            "points": earned,
        })

        self.calculate_score()
        self.save_to_json(extra_data={
            "active_minutes": self.__active_minutes,
            "sedentary_minutes": self.__sedentary_minutes,
            "step_count": self.__step_count,
            "vitality_points": self.__vitality_points,
        })
        return earned

    def modify_entry(self, index: int, new_minutes: int, new_steps: int | None = None):
        if index < 0 or index >= len(self.__activity_logs):
            raise IndexError("Activity log not found.")
        if new_minutes < 0 or (new_steps is not None and new_steps < 0):
            raise ValueError("Minutes and steps cannot be negative.")

        old_entry = self.__activity_logs[index]
        min_diff = new_minutes - old_entry["minutes"]
        old_entry["minutes"] = new_minutes
        self.__active_minutes = max(0, self.__active_minutes + min_diff)

        if new_steps is not None:
            step_diff = new_steps - old_entry["steps"]
            old_entry["steps"] = new_steps
            self.__step_count = max(0, self.__step_count + step_diff)

        self.calculate_score()
        self.save_to_json(extra_data={
            "active_minutes": self.__active_minutes,
            "sedentary_minutes": self.__sedentary_minutes,
            "step_count": self.__step_count,
            "vitality_points": self.__vitality_points,
        })

    def delete_entry(self, index: int):
        if index < 0 or index >= len(self.__activity_logs):
            raise IndexError("Activity log not found.")

        removed = self.__activity_logs.pop(index)
        self.__active_minutes = max(0, self.__active_minutes - removed["minutes"])
        self.__step_count = max(0, self.__step_count - removed["steps"])
        self.calculate_score()
        self.save_to_json(extra_data={
            "active_minutes": self.__active_minutes,
            "sedentary_minutes": self.__sedentary_minutes,
            "step_count": self.__step_count,
            "vitality_points": self.__vitality_points,
        })

    def calculate_score(self) -> float:
        min_score = min(60.0, (self.__active_minutes / 30.0) * 60.0)
        step_score = min(40.0, (self.__step_count / 8000.0) * 40.0)
        self._daily_score = round(min(100.0, min_score + step_score), 2)
        return self._daily_score

    def generate_sedentary_break(self) -> str:
        pts = self.log_entry(minutes=3, steps=150, break_completed=True)
        return f"Sedentary Buster: Completed 3-min Desk Shoulder Stretch & Walk! (+{pts} Vitality Pts)"

    def get_recommendation(self) -> str:
        shared = self.load_shared_json()
        sleep_q = shared.get("M2_Sleep", {}).get("sleep_quality", 3)
        food_s = shared.get("M1_Fuel", {}).get("nourishment_score", 60.0)

        if sleep_q <= 2 or food_s < 50.0:
            return f"Energy-Adaptive Plan (Low Sleep={sleep_q}/5, Food={food_s:.0f}): 15-minute gentle restorative walk."
        return f"Energy-Adaptive Plan (High Energy: Sleep={sleep_q}/5, Food={food_s:.0f}): 30-minute brisk cardio or strength circuit."

    def display_ui(self):
        while True:
            shared = self.load_shared_json()
            s_val = shared.get("M2_Sleep", {}).get("daily_score", 70.0)
            f_val = shared.get("M1_Fuel", {}).get("daily_score", 50.0)
            print("\n" + "=" * 50)
            print("      MODULE 3: RISE & ACTIVE (MOVEMENT)")
            print("=" * 50)
            print(f" Movement Score: {self._daily_score:.1f}/100 | Vitality Pts: {self.__vitality_points}")
            print(f" Cross-Module Status: Sleep={s_val:.0f} | Food={f_val:.0f}")
            print("-" * 50)
            print(" [1] Log Daily Active Minutes & Steps")
            print(" [2] Trigger 3-Min Sedentary Desk Break")
            print(" [3] Get Energy-Adaptive Workout Plan")
            print(" [4] Modify or Delete Previous Activity Log")
            print(" [0] Return to Main Dashboard")
            print("=" * 50)
            choice = input(" Select option [0-4]: ").strip()

            if choice == "1":
                try:
                    mins = int(input(" Active minutes: ").strip())
                    steps = int(input(" Steps walked: ").strip())
                    pts = self.log_entry(mins, steps)
                    print(f" >> Activity logged! Earned +{pts} Vitality Points. Score: {self._daily_score:.1f}")
                except ValueError as e:
                    print(f" [Error] {e}")
            elif choice == "2":
                print(" >> " + self.generate_sedentary_break())
            elif choice == "3":
                print(" >> " + self.get_recommendation())
            elif choice == "4":
                if not self.__activity_logs:
                    print(" No activity logs yet.")
                    continue
                for idx, a in enumerate(self.__activity_logs, start=1):
                    print(f"   [{idx}] {a['minutes']} mins | {a['steps']} steps")

                raw_idx = input(" Enter log number or [C]ancel: ").strip()
                if raw_idx.upper() == "C":
                    print(" >> Cancelled.")
                    continue

                try:
                    idx = int(raw_idx) - 1
                    if idx < 0 or idx >= len(self.__activity_logs):
                        raise IndexError("Activity log not found.")
                except (ValueError, IndexError) as e:
                    print(f" [Error] {e}")
                    continue

                act = input(" Enter [M]odify, [D]elete, or [C]ancel: ").strip().upper()
                if act == "C":
                    print(" >> Cancelled.")
                    continue

                try:
                    if act == "M":
                        nm = int(input(" New active minutes: ").strip())
                        self.modify_entry(idx, nm)
                        print(" >> Activity log updated.")
                    elif act == "D":
                        self.delete_entry(idx)
                        print(" >> Activity log deleted.")
                    else:
                        print(" [Error] Invalid action. Enter M, D, or C.")
                except (ValueError, IndexError) as e:
                    print(f" [Error] {e}")
            elif choice == "0":
                break
            else:
                print(" Invalid command.")