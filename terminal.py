from models import Habit, DailyHabit, HabitManager

def main():
    manager = HabitManager("habits.json")

    while True:
        print("\n--- HABIT TRACKER ---")
        print("1. Visa vanor")
        print("2. Lägg till vana")
        print("3. Checka in vana")
        print("4. Ta bort vana")
        print("5. Avsluta")

        choice = input("Välj ett alternativ (1-5): ")

        if choice == "1":
            habits = manager.get_habits()
            if not habits:
                print("Du har inga vanor än.")
            else:
                for i, habit in enumerate(habits, start=1):
                    print(f"{i}. {habit.get_name()}")
                    print(f"   Beskrivning: {habit.get_description()}")
                    print(f"   Antal incheckningar: {habit.get_check_ins()}")

                    if isinstance(habit, DailyHabit):
                        print(f"   Status: {habit.get_status()}")

        elif choice == "2":
            print("\n--- LÄGG TILL VANA ---")
            print("1. Vanlig vana")
            print("2. Daglig vana")

            habit_type = input("Välj typ av vana (1-2): ")

            name = input("Namn på vanan: ")
            description = input("Beskrivning: ")

            if habit_type == "1":
                habit = Habit(name, description)
                manager.add_habit(habit)
                print("Vanan har lagts till!")

            elif habit_type == "2":
                habit = DailyHabit(name, description)
                manager.add_habit(habit)
                print("Den dagliga vanan har lagts till!")

            else:
                print("Ogiltigt val!")

        elif choice == "3":
            habits = manager.get_habits()

            if not habits:
                print("Du har inga vanor att checka in.")
            else:
                print("\n--- CHECKA IN VANA ---")

                for i, habit in enumerate(habits, start=1):
                    print(f"{i}. {habit.get_name()}")

                try:
                    choice = int(input("Välj en vana att checka in: "))

                    if 1 <= choice <= len(habits):
                        habit = habits[choice - 1]
                        habit.check_in()
                        manager.save()
                        print("Vanan har checkats in!")

                    else:
                        print("Ogiltigt nummer!")

                except ValueError:
                    print("Du måste ange ett nummer!")

        elif choice == "4":
            habits = manager.get_habits()

            if not habits:
                print("Du har inga vanor att ta bort.")
            else:
                print("\n--- TA BORT VANA ---")

                for i, habit in enumerate(habits, start=1):
                    print(f"{i}. {habit.get_name()}")

                try:
                    choice = int(input("Välj en vana att ta bort: "))

                    if 1 <= choice <= len(habits):
                        habit = habits[choice - 1]
                        manager.remove_habit(habit)
                        print("Vanan har tagits bort!")

                    else:
                        print("Ogiltigt nummer!")

                except ValueError:
                    print("Du måste ange ett nummer!")

        elif choice == "5":
            print("Programmet har avslutats.")
            break

        else:
            print("Ogiltigt val!")

if __name__ == "__main__":
    main()