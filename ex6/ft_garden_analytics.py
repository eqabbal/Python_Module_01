
#!/usr/bin/env python3

class Plant:

    class Statistics:
        def __init__(self):
            self.__grow_count = 0
            self.__age_count = 0
            self.__show_count = 0

        def record_grow(self):
            self.__grow_count += 1

        def record_age(self):
            self.__age_count += 1

        def record_show(self):
            self.__show_count += 1

        def display(self):
            print(f"Stats: {self.__grow_count} grow, "
                  f"{self.__age_count} age, "
                  f"{self.__show_count} show")

    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age_in_days = age
        self.stats = self.Statistics()

    def grow(self):
        self.height += 2.1
        self.stats.record_grow()

    def age(self):
        self.age_in_days += 1
        self.stats.record_age()

    def show(self):
        self.stats.record_show()
        print(f"{self.name}: {self.height:.1f}cm, "
              f"{self.age_in_days} days old")

    @staticmethod
    def is_year_old(age):
        return age > 365

    @classmethod
    def create_anonymous(cls):
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):

    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.has_bloomed = False

    def bloom(self):
        self.has_bloomed = True
        print(f"{self.name} is blooming beautifully!")

    def show(self):
        super().show()
        print(f"Color: {self.color}")
        if self.has_bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class Tree(Plant):

    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.shade_count = 0

    def produce_shade(self):
        self.shade_count += 1
        print(f"Tree {self.name} now produces a shade of "
              f"{self.height:.1f}cm long and "
              f"{self.trunk_diameter:.1f}cm wide.")


class Seed(Flower):

    def __init__(self, name, height, age, color, total_seeds):
        super().__init__(name, height, age, color)
        self.seeds = 0
        self.total_seeds = total_seeds

    def bloom(self):
        self.has_bloomed = True
        self.seeds = self.total_seeds
        print(f"{self.name} is blooming beautifully!")

    def show(self):
        super().show()
        print(f"Seeds: {self.seeds}")


def display_plant_stats(plant):
    print(f"[statistics for {plant.name}]")
    plant.stats.display()


if __name__ == "__main__":

    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> "
          f"{Plant.is_year_old(30)}")
    print(f"Is 400 days more than a year? -> "
          f"{Plant.is_year_old(400)}")

    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    display_plant_stats(rose)

    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.grow()
    rose.grow()
    rose.grow()
    rose.bloom()
    rose.show()
    display_plant_stats(rose)

    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    display_plant_stats(oak)
    print(f"{oak.shade_count} shade")

    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_plant_stats(oak)
    print(f"{oak.shade_count} shade")

    print("=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow", 42)
    sunflower.show()

    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.grow()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_plant_stats(sunflower)

    print("=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    display_plant_stats(anonymous)

