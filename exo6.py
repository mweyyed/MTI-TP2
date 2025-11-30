class Engine:
    def start(self):
        print("Engine running...")


class Car:
    def __init__(self):
        self.engine = Engine()  # Composition

    def start(self):
        self.engine.start()


class Driver:
    def __init__(self, name, car):
        self.name = name
        self.car = car  # Aggregation

    def drive(self):
        print(f"{self.name} is driving.")
        self.car.start()


# Destroying the car deletes the engine
mycar = Car()
driver = Driver("Ali", mycar)

driver.drive()

del mycar  # engine gone, but driver still exists
