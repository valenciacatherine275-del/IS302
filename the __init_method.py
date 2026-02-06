class Person:
    def __init__(self, name, age, height_in_cm):
        self.name = name
        self.age = age
        self.height_in_cm = height_in_cm
    def speak(self):
                print(f"Hello, my name is {self.name} and I am {self.age} years old and.")

adam = Person("Adam", 47, 193)
lovelace = Person("Lovelance", 24, 178)
lucer = Person("Luce", 13, 154)

adam.speak()
("Hello! My name is Adam and I am 47 years old.")
lovelace.speak()
("Hello! My name is Lovelace and I am 24 years old.")
lucer.speak()
("Hello! My name is Luce and I am 13 years old.")