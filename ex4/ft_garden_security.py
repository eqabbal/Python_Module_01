
#!/usr/bin/env python3

class Plant:
    def __init__(self, name, height, age):
        self.name = name

        if height < 0:
            print(f"{name}: Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height

        if age < 0:
            print(f"{name}: Error, age can't be negative")
            self._age = 0
        else:
            self._age = age

    def get_height(self):
        return self._height

    def get_age(self):
        return self._age

    def set_height(self, height):
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            return False

        self._height = height
        print(f"Height updated: {height:g}cm")
        return True

    def set_age(self, age):
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            return False

        self._age = age
        print(f"Age updated: {age} days")
        return True

    def show(self):
        print(f"{self.name}: {self._height:.1f}cm, "
              f"{self._age} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15.0, 10)

    print("Plant created: ", end="")
    rose.show()

    rose.set_height(25)
    rose.set_age(30)

    if not rose.set_height(-5):
        print("Height update rejected")

    if not rose.set_age(-10):
        print("Age update rejected")

    print("Current state: ", end="")
    rose.show()

