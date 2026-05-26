from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


class Car(Vehicle):

    def start(self):
        print("Car is starting with key ignition")


class Bike(Vehicle):

    def start(self):
        print("Bike is starting with self start")


# Objects
c = Car()
b = Bike()

c.start()
b.start()
