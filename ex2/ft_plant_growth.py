#!/usr/bin/env python3

class Plant:
    def __init__(self, name, height, age, growth_rate):
        self.name = name
        self.height = height
        self.age_in_days = age
        self.growth_rate = growth_rate

    def grow(self):
        self.height = round(self.height + self.growth_rate, 1)

    def age(self):
        self.age_in_days += 1

    def show(self):
        print(f"{self.name}: {self.height}cm, "
              f"{self.age_in_days} days old")


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    rose = Plant("Rose", 25.0, 30, 0.8)
    rose.show()

    initial_height = rose.height

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()

    total_growth = round(rose.height - initial_height, 1)
    print(f"Growth this week: {total_growth}cm")
