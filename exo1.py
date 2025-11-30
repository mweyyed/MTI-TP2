class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}")

    def is_passed(self):
        return self.grade >= 10

    def __str__(self):
        return f"{self.name} ({self.age} years) — Grade: {self.grade}"


# Test
s1 = Student("Ali", 20, 12)
s2 = Student("Sara", 19, 8)

s1.display_info()
print("Passed:", s1.is_passed())
print(s2)
