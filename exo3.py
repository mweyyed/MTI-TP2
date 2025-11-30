class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print("I am a person.")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def speak(self):
        print(f"I am teacher {self.name} and I teach {self.subject}.")

    def teach(self):
        print("Teaching...")


class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def speak(self):
        print(f"I am student {self.name}.")

    def study(self):
        print("Studying...")
