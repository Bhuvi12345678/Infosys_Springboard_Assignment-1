class Animal:
    def eat(self):
        print("This animal eats food.")

class Dog(Animal):
    def bark(self):
        print("Dog barks: Woof! Woof!")


dog = Dog()
dog.eat()
dog.bark()
