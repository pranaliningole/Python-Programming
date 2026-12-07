class Car:
    def __init__(self, __brand, model):
        self.brand = __brand
        self.model = model

    def get_brand(self):
        return self.brand     

    def my_full_name(self):
        return f"{self.brand} {self.model}"

    def display(self):
        print("Model : ",self.model)
        print("brand : ",self.brand)

class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

my_tata = ElectricCar("Tata", "Punch EV", "25 kWh and 35 kWh")
print(my_tata.model)
print(my_tata.my_full_name())
print(my_tata.battery_size)
print(my_tata.get_brand())

# my_car = Car("TATA", "Safari")
# print(my_car.model)
# print(my_car.brand) 
# print(my_car.my_full_name())

# my_new_car = Car("Mahindra", "Thar")
# my_new_car.display()