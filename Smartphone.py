# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")
    
    def info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage"

# Child class (inheritance + polymorphism)
class AndroidPhone(Smartphone):
    def __init__(self, brand, model, storage, os_version):
        super().__init__(brand, model, storage)  # call parent constructor
        self.os_version = os_version
    
    # Overriding method (polymorphism)
    def info(self):
        return f"{self.brand} {self.model} runs Android {self.os_version} with {self.storage}GB storage"

# Create objects
phone1 = Smartphone("Apple", "iPhone 15", 256)
phone2 = AndroidPhone("Samsung", "Galaxy S24", 512, "14.0")

print(phone1.info())   # Apple iPhone 15 with 256GB storage
print(phone2.info())   # Samsung Galaxy S24 runs Android 14.0 with 512GB storage
phone1.call("123-456-7890")
phone2.call("987-654-3210")


# Encapsulation example
class SecurePhone(Smartphone):
    def __init__(self, brand, model, storage, pin):
        super().__init__(brand, model, storage)
        self.__pin = pin  # private attribute
    
    def unlock(self, pin):
        if pin == self.__pin:
            print(f"{self.brand} {self.model} is unlocked 🔓")
        else:
            print("Incorrect PIN! ❌")           
    def change_pin(self, old_pin, new_pin):
        if old_pin == self.__pin:
            self.__pin = new_pin
            print("PIN changed successfully 🔄")
        else:
            print("Incorrect old PIN! ❌")                  
    def info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage (Secure)"
    
class Car:
    def move(self):
        print("Driving ")

class Plane:
    def move(self):
        print("Flying ")

class Boat:
    def move(self):
        print("Sailing ")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
