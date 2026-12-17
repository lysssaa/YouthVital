from fuel_module import FuelModule
from sleep_module import SleepModule
from movement_module import MovementModule
from social_module import SocialModule


class UserProfile:
    def __init__(self, user_id: str, username: str):
        self.__user_id = user_id
        self.__username = username

    @property
    def user_id(self) -> str:
        return self.__user_id

    @property
    def username(self) -> str:
        return self.__username


class VitalDashboardApp:
    def __init__(self, user: UserProfile):
        self.__user = user
        self.__modules = {
            "1": FuelModule(),
            "2": SleepModule(),
            "3": MovementModule(),
            "4": SocialModule()
        }

    def calculate_vitality_score(self) -> float:
        f = self.__modules["1"].daily_score
        s = self.__modules["2"].daily_score
        m = self.__modules["3"].daily_score
        c = self.__modules["4"].daily_score
        return round((f * 0.25) + (s * 0.25) + (m * 0.25) + (c * 0.25), 2)

    def sync_all_json(self):
        for mod in self.__modules.values():
            mod.save_to_json()

    def run_main_menu(self):
        self.sync_all_json()
        while True:
            pts = self.__modules["3"].vitality_points
            v_score = self.calculate_vitality_score()
            print("\n" + "=" * 52)
            print("           YOUTH VITAL - MAIN DASHBOARD")
            print("=" * 52)
            print(f" User: {self.__user.username} (ID: {self.__user.user_id}) | Vitality Pts: {pts}")
            print("-" * 52)
            print(f" [1] Fuel & Nourish Score   : {self.__modules['1'].daily_score:5.1f} / 100")
            print(f" [2] Rest & Reset Score     : {self.__modules['2'].daily_score:5.1f} / 100")
            print(f" [3] Rise & Active Score    : {self.__modules['3'].daily_score:5.1f} / 100")
            print(f" [4] Bond & Connect Score   : {self.__modules['4'].daily_score:5.1f} / 100")
            print("-" * 52)
            print(f" >> OVERALL VITALITY SCORE  : {v_score:5.1f} / 100")
            print("=" * 52)
            choice = input(" Select Module [1-4] or [0] Save & Exit: ").strip()

            if choice in self.__modules:
                self.__modules[choice].display_ui()
            elif choice == "0":
                self.sync_all_json()
                print(" All module states saved to vital_data.json. Exiting Youth Vital Dashboard. Stay Vital!")
                break
            else:
                print(" Invalid selection. Please choose 0-4.")


if __name__ == "__main__":
    UserLogin = {
        "jianhao": ("103616", "Chan Jian hao"),
        "intan": ("108092", "Intan Nazurah binti Azamri"),
        "ellyssa": ("109721", "Ellyssa Annte Lim"),
        "illham ": ("111320", "Noor Illham bin Abdullah "),
    }

    print("=== Youth Vital System Login ===")
    print("Demo -> Username: YouthVital | Password: vital2026 (or press Enter for Quick Demo)")
    uname = input("Username: ").strip()
    pwd = input("Password: ").strip()

    normalized_uname = uname.lower().replace(" ", "")

    if uname == "" or (uname == "YouthVital" and pwd == "vital2026"):
        active_user = UserProfile("YouthVital", "Demo User")
        app = VitalDashboardApp(active_user)
        app.run_main_menu()
    elif normalized_uname in UserLogin and UserLogin[normalized_uname][0].lower() == pwd.lower():
        uid, display_name = UserLogin[normalized_uname]
        active_user = UserProfile(uid, display_name)
        app = VitalDashboardApp(active_user)
        app.run_main_menu()
    else:
        print("Invalid credentials. Exiting...")
