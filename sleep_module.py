#Module 2: Rest & Reset (SleepModule)
from wellness_base import WellnessModule


class SleepModule(WellnessModule):
    def __init__(self):
        super().__init__("M2_Sleep", "Rest & Reset")
        self.__target_bedtime = "23:00"
        self.__screen_buffer_mins = 45
        self.__actual_sleep_hrs = 7.0
        self.__sleep_quality = 3
        self.__cumulative_sleep_debt = 1.0
        self.__sleep_logs = []
        self._daily_score = 70.0

    def log_entry(self, sleep_hrs: float, quality: int, screen_free_mins: int = 30):
        if sleep_hrs < 0 or sleep_hrs > 24:
            raise ValueError("Hours slept must be between 0 and 24.")
        if quality < 1 or quality > 5:
            raise ValueError("Sleep quality must be between 1 and 5.")
        if screen_free_mins < 0:
            raise ValueError("Screen-free minutes cannot be negative.")

        self.__actual_sleep_hrs = sleep_hrs
        self.__sleep_quality = quality
        self.__screen_buffer_mins = screen_free_mins
        debt = max(0.0, 8.0 - sleep_hrs)
        self.__cumulative_sleep_debt = round(self.__cumulative_sleep_debt + debt, 2)
        self.__sleep_logs.append({
            "hours": sleep_hrs,
            "quality": quality,
            "screen_free_mins": screen_free_mins,
            "debt": debt
        })

        self.calculate_score()
        self.save_to_json(extra_data={
            "sleep_quality": self.__sleep_quality,
            "hours_slept": self.__actual_sleep_hrs,
            "sleep_debt": self.__cumulative_sleep_debt
        })

    def modify_entry(self, index: int, new_hrs: float, new_quality: int):
        if index < 0 or index >= len(self.__sleep_logs):
            raise IndexError("Sleep log not found.")
        if new_hrs < 0 or new_hrs > 24:
            raise ValueError("Hours slept must be between 0 and 24.")
        if new_quality < 1 or new_quality > 5:
            raise ValueError("Sleep quality must be between 1 and 5.")
        self.__sleep_logs[index]["hours"] = new_hrs
        self.__sleep_logs[index]["quality"] = new_quality
        self.__actual_sleep_hrs = new_hrs
        self.__sleep_quality = new_quality
        self.calculate_score()
        self.save_to_json(extra_data={"sleep_quality": self.__sleep_quality, "hours_slept": self.__actual_sleep_hrs})

    def delete_entry(self, index: int):
        if index < 0 or index >= len(self.__sleep_logs):
            raise IndexError("Sleep log not found.")
        self.__sleep_logs.pop(index)
        self.calculate_score()

    def calculate_score(self) -> float:
        dur_score = min(60.0, (self.__actual_sleep_hrs / 8.0) * 60.0)
        qual_score = (self.__sleep_quality / 5.0) * 25.0
        curfew_bonus = 15.0 if self.__screen_buffer_mins >= 30 else 5.0
        self._daily_score = min(100.0, dur_score + qual_score + curfew_bonus)
        return self._daily_score

    def get_recommendation(self, offline_activity: bool = True) -> str:
        if offline_activity:
            return "Wind-Down Coach (5-min Offline): Try 4-7-8 breathing exercises and light journaling before bed."
        return f"Target Bedtime: {self.__target_bedtime}. Avoid blue light at least 30 mins prior."

    def check_curfew_compliance(self) -> str:
        if self.__screen_buffer_mins >= 30:
            return f"Compliant ({self.__screen_buffer_mins}m screen-free buffer before bed)."
        return f"Non-Compliant ({self.__screen_buffer_mins}m buffer). Risk of revenge bedtime procrastination!"

    def display_ui(self):
        while True:
            print("\n" + "=" * 50)
            print("      MODULE 2: REST & RESET (SLEEP)")
            print("=" * 50)
            print(f" Sleep Score: {self._daily_score:.1f}/100 | Cumulative Debt: {self.__cumulative_sleep_debt} hrs")
            print("-" * 50)
            print(" [1] Log Sleep Hours & Quality")
            print(" [2] Check Screen-Free Curfew Compliance")
            print(" [3] Generate 5-Min Wind-Down Routine")
            print(" [4] Modify / Delete Sleep Record")
            print(" [0] Return to Main Dashboard")
            print("=" * 50)
            choice = input(" Select option [0-4]: ").strip()

            if choice == "1":
                try:
                    hrs = float(input(" Hours slept (e.g. 6.5): ").strip())
                    qual = int(input(" Sleep quality (1-5): ").strip())
                    buf = int(input(" Screen-free minutes before bed: ").strip())
                    self.log_entry(hrs, qual, buf)
                    print(f" >> Sleep logged. Score: {self._daily_score:.1f} | Debt: {self.__cumulative_sleep_debt} hrs")
                except ValueError as e:
                    print(f" [Error] {e}")
            elif choice == "2":
                print(" >> " + self.check_curfew_compliance())
            elif choice == "3":
                print(" >> " + self.get_recommendation(True))
            elif choice == "4":
                if not self.__sleep_logs:
                    print(" No sleep logs recorded yet.")
                    continue
                for idx, s in enumerate(self.__sleep_logs):
                    print(f"   [{idx}] {s['hours']} hrs | Quality: {s['quality']}/5")
                act = input(" Enter [M]odify or [D]elete:or [C]ancel: ").strip().upper()
                if act == "C":
                    print(" >> Cancelled.")
                    continue
                try:
                    idx = int(input(" Enter record index: ").strip())
                    if act == "M":
                        nh = float(input(" New hours slept: ").strip())
                        nq = int(input(" New quality (1-5): ").strip())
                        self.modify_entry(idx, nh, nq)
                        print(" >> Sleep record updated.")
                    elif act == "D":
                        self.delete_entry(idx)
                        print(" >> Sleep record deleted.")
                except (ValueError, IndexError) as e:
                    print(f" [Error] {e}")
            elif choice == "0":
                break
            else:
                print(" Invalid command.")
