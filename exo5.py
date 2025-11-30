from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass


class Car(Vehicle):
    def start_engine(self):
        print("Car engine started.")

    def stop_engine(self):
        print("Car engine stopped.")


class Bike(Vehicle):
    def start_engine(self):
        print("Bike engine started.")

    def stop_engine(self):
        print("Bike engine stopped.")


class Truck(Vehicle):
    def start_engine(self):
        print("Truck engine ROARS.")

    def stop_engine(self):
        print("Truck engine stopped.")


# Factory
def vehicle_factory(vtype):
    if vtype == "car": return Car()
    if vtype == "bike": return Bike()
    if vtype == "truck": return Truck()
    return None
