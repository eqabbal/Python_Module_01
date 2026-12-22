#!/usr/bin/env python3

class Plant:
    def __init__(self,name,height,age):
        self.name = name 
        self.height = height
        self.age_in_days = age
    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, "f"{self.age} days old ")
    def grow(self):
        self.height += 2.1
        self.height = round(self.height,1)
    def age(self):
        self.age_in_days += 1
class Flower(Plant):
    def __init__(self, name, height,age, color):
        super().__init__(name, height,age)
        self.color = color
        self.has_bloomed = False
    def bloom(self):
        self.has_bloomed = True
    def show(self):
        super().show()
        print(f"color: {self.color}")
        if self.has_bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")
class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
    def show(self):
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")
    def produce_shade(self):
        print(f"Tree {self.name} now produces a shade "
               f"of {self.height:.1f}cm long and "
               f"{self.trunk_diameter:.1f}cm wide."
             )
class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0
    def show(self):
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")
    def grow(self):
        super().grow()

    def age(self):
        super().age()
        self.nutritional_value += 1
if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()

    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()

    print("[make tomato grow and age for 20 days]")

    for day in range(20):
        tomato.grow()
        tomato.age()

    tomato.show()
