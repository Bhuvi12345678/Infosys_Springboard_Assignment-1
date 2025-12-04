from abc import ABC, abstractmethod

class Car(ABC):
    @abstractmethod
    def start_engine(self):
        pass

class Tesla(Car):
    def start_engine(self):
        return "Silent electric engine started."

class BMW(Car):
    def start_engine(self):
        return "Petrol engine started with a roar!"


car1 = Tesla()
car2 = BMW()

print(car1.start_engine())
print(car2.start_engine())
