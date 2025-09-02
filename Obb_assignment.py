#Answer 1
# Parent class: Device
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Child class: Smartphone (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        # call parent constructor
        super().__init__(brand, model)
        self.storage = storage
        self.battery = battery

    def make_call(self, number):
        return f"📞 Calling {number} using {self.device_info()}..."

    def check_battery(self):
        return f"🔋 Battery level: {self.battery}%"

    def __str__(self):
        return f"{self.device_info()} | Storage: {self.storage}GB | Battery: {self.battery}%"

#Answer 2
# Create objects (instances)
phone1 = Smartphone("Apple", "iPhone 14", 256, 85)
phone2 = Smartphone("Samsung", "Galaxy S22", 128, 65)

# Test methods
print(phone1)
print(phone1.make_call("123-456-789"))
print(phone2.check_battery())


# Base class
class Vehicle:
    def move(self):
        pass   # abstract method placeholder


# Child class Car
class Car(Vehicle):
    def move(self):
        return "🚗 Driving on the road"


# Child class Plane
class Plane(Vehicle):
    def move(self):
        return "✈️ Flying in the sky"


# Child class Boat
class Boat(Vehicle):
    def move(self):
        return "⛵ Sailing on the water"


# Test polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())
