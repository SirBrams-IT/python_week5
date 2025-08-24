# parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"Brand: {self.brand}, Model: {self.model}"

# Inherited class
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Calling parent constructor
        self.storage = storage
        self.battery = battery

    def make_call(self, number):
        print(f"Calling {number} from {self.model}...")

    def check_battery(self):
        print(f"Battery level: {self.battery}%")

    def phone_info(self):
        return f"{self.device_info()}, Storage: {self.storage}GB, Battery: {self.battery}%"

# objects
phone1 = Smartphone("Samsung", "Galaxy S22", 128, 85)
phone2 = Smartphone("Apple", "iPhone 14", 256, 90)

# Using methods
print(phone1.phone_info())
phone1.make_call("+254742524370")
phone2.check_battery()
