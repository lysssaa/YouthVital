#Module 4: Bond & Connect (SocialModule)
# Module 4: Bond & Connect (SocialModule)
from wellness_base import WellnessModule


class SocialModule(WellnessModule):
    VALID_MOODS = ("Lonely", "Exhausted", "Normal", "Socially Energized")

    def __init__(self):
        super().__init__("M4_Social", "Bond & Connect")
        self.__mood_state = "Normal"
        self.__friends_contacts = [
            {"name": "Sarah", "target_days": 7, "days_since": 10},
            {"name": "Alex", "target_days": 14, "days_since": 5},
        ]
        self.__social_logs = []
        self._daily_score = 72.0

    @property
    def mood_state(self) -> str:
        return self.__mood_state

    @property
    def friends_contacts(self) -> list[dict]:
        return [dict(friend) for friend in self.__friends_contacts]

    def _sync_social_json(self) -> None:
        self.save_to_json(
            extra_data={
                "mood_state": self.__mood_state,
                "social_score": self._daily_score,
                "friends_contacts": self.friends_contacts,
                "social_logs_count": len(self.__social_logs),
            }
        )

    def log_entry(self, mood: str, interaction_note: str):
        mood = (mood or "").strip()
        if mood not in self.VALID_MOODS:
            raise ValueError(f"Invalid mood. Choose from: {list(self.VALID_MOODS)}")

        note = interaction_note.strip() if interaction_note else "Check-in"
        self.__mood_state = mood
        self.__social_logs.append({"mood": mood, "activity": note})
        self.calculate_score()
        self._sync_social_json()

    def add_friend_contact(self, name: str, target_days: int, days_since: int):
        clean_name = (name or "").strip()
        if not clean_name:
            raise ValueError("Friend name cannot be empty.")
        if target_days <= 0:
            raise ValueError("Target contact interval must be greater than 0 days.")
        if days_since < 0:
            raise ValueError("Days since last contact cannot be negative.")

        self.__friends_contacts.append(
            {
                "name": clean_name,
                "target_days": int(target_days),
                "days_since": int(days_since),
            }
        )
        self._sync_social_json()

    def remove_friend_contact(self, name: str):
        target = (name or "").strip().lower()
        for i, f in enumerate(self.__friends_contacts):
            if f["name"].lower() == target:
                self.__friends_contacts.pop(i)
                self._sync_social_json()
                return True
        raise ValueError(f"Contact '{name}' not found.")

    def calculate_score(self) -> float:
        mood_map = {
            "Lonely": 45.0,
            "Exhausted": 55.0,
            "Normal": 75.0,
            "Socially Energized": 95.0,
        }
        base = mood_map.get(self.__mood_state, 70.0)
        bonus = min(15.0, len(self.__social_logs) * 5.0)
        self._daily_score = round(min(100.0, base + bonus), 2)
        return self._daily_score

    def ping_overdue_friends(self) -> list:
        overdue = []
        for f in self.__friends_contacts:
            if f["days_since"] > f["target_days"]:
                overdue.append(
                    f"Overdue: Reconnect with {f['name']} ({f['days_since']}d > {f['target_days']}d target)"
                )
        return overdue

    def get_recommendation(self) -> str:
        if self.__mood_state in ["Exhausted", "Lonely"]:
            return "Low-Energy Social Prompt: Send a quick voice note or take a 15-minute walk with a close friend."
        return "Low-Pressure Outing Idea: Study together at the campus library or visit an affordable local cafe."

    def display_ui(self):
        while True:
            print("\n" + "=" * 50)
            print("      MODULE 4: BOND & CONNECT (SOCIAL)")
            print("=" * 50)
            print(f" Social Score: {self._daily_score:.1f}/100 | Current Mood: {self.__mood_state}")
            print("-" * 50)
            print(" [1] Social Battery & Mood Check-In")
            print(" [2] Run Friendship Connection Pinger")
            print(" [3] Get Low-Pressure Outing Idea")
            print(" [4] Add / Remove Friend Contact")
            print(" [0] Return to Main Dashboard")
            print("=" * 50)
            choice = input(" Select option [0-4]: ").strip()

            if choice == "1":
                print(" Moods: 1. Lonely | 2. Exhausted | 3. Normal | 4. Socially Energized")
                m_map = {"1": "Lonely", "2": "Exhausted", "3": "Normal", "4": "Socially Energized"}
                ms = input(" Choose mood [1-4]: ").strip()
                note = input(" Brief social interaction note: ").strip()
                try:
                    self.log_entry(m_map.get(ms, "Invalid"), note)
                    print(f" >> Mood recorded. Social Score: {self._daily_score:.1f}")
                except ValueError as e:
                    print(f" [Error] {e}")
            elif choice == "2":
                alerts = self.ping_overdue_friends()
                if alerts:
                    for a in alerts:
                        print(" >> " + a)
                else:
                    print(" >> All friend check-ins are up to date!")
            elif choice == "3":
                print(" >> " + self.get_recommendation())
            elif choice == "4":
                print("\n Current Friends List:")
                if not self.__friends_contacts:
                    print("   (No friends saved yet)")
                else:
                    for idx, f in enumerate(self.__friends_contacts, start=1):
                        print(f"   [{idx}] {f['name']} \t Target: every {f['target_days']}d \t Last contact: {f['days_since']}d ago")

                act = input("\n Enter [A]dd, [R]emove, or [C]ancel: ").strip().upper()
                if act == "C":
                    print(" >> Cancelled.")
                    continue
                try:
                    if act == "A":
                        fn = input(" Friend name: ").strip()
                        td = int(input(" Target contact interval (days): ").strip())
                        ds = int(input(" Days since last contact: ").strip())
                        self.add_friend_contact(fn, td, ds)
                        print(f" >> Added {fn}.")
                    elif act == "R":
                        fn = input(" Friend name to remove: ").strip()
                        self.remove_friend_contact(fn)
                        print(f" >> Removed {fn}.")
                    else:
                        print(" [Error] Invalid action. Enter A, R, or C.")
                except ValueError as e:
                    print(f" [Error] {e}")
            elif choice == "0":
                break
            else:
                print(" Invalid command.")
