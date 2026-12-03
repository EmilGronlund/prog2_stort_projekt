import json
import os
from datetime import date

class Habit:
    def __init__(self, name, description, check_ins=0):
        self._name = name
        self._description = description
        self._check_ins = check_ins

    def get_name(self):
        return self._name

    def set_name(self, new_name):
        self._name = new_name

    def get_description(self):
        return self._description

    def set_description(self, new_description):
        self._description = new_description

    def get_check_ins(self):
        return self._check_ins

    def check_in(self):
        self._check_ins += 1

    def to_dict(self):
        return {
            "name": self._name,
            "description": self._description,
            "check_ins": self._check_ins
        }

class DailyHabit(Habit):
    def __init__(self, name, description, check_ins=0, last_check_in=None):
        super().__init__(name, description, check_ins)
        self._last_check_in = last_check_in

    def check_in(self):
        super().check_in()
        self._last_check_in = date.today().isoformat()

    def get_status(self):
        if self._last_check_in == date.today().isoformat():
            return "Genomförd idag"
        else:
            return "Inte genomförd idag"

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "daily"
        data["last_check_in"] = self._last_check_in
        return data

class HabitManager:
    def __init__(self, filename="habits.json"):
        self._filename = filename
        self._habits = []
        self.load()

    def add_habit(self, habit):
        self._habits.append(habit)
        self.save()

    def remove_habit(self, habit):
        self._habits.remove(habit)
        self.save()

    def get_habits(self):
        return self._habits

    def save(self):
        data = [habit.to_dict() for habit in self._habits]
        with open(self._filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    def load(self):
        if not os.path.exists(self._filename):
            self._habits = []
            return

        with open(self._filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        self._habits = []

        for item in data:
            if item.get("type") == "daily":
                habit = DailyHabit(
                    item["name"],
                    item["description"],
                    item["check_ins"],
                    item["last_check_in"]
                )

            else:
                habit = Habit(
                    item["name"],
                    item["description"],
                    item["check_ins"]
                )

            self._habits.append(habit)
