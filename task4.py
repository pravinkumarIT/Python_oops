# Question 4: Vehicle Rental System

# Concepts: Multilevel Inheritance + Method Overriding + Encapsulation

# Create a parent class Vehicle with:

# Private attribute __vehicle_number.
# Attribute rent_per_day.
# Method display_details().

# Create a child class Car with:

# Attribute number_of_seats.
# Override display_details().

# Create another child class ElectricCar that inherits from Car with:

# Attribute battery_capacity.
# Override display_details().

# Requirements:

# Use constructors in all classes.
# Access the private vehicle number through a getter method.
# Calculate rental cost using the number of rental days.
# Display complete details of an ElectricCar object.            
            
class Vehicle:
    def __init__(self, vehicle_number, rent_per_day):
        self.__vehicle_number = vehicle_number
        self.rent_per_day = rent_per_day

    def get_vehicle_number(self):
        return self.__vehicle_number

    def rental_cost(self, days):
        return self.rent_per_day * days

    def display_details(self):
        print("Vehicle number:", self.__vehicle_number)
        print("Rent per day:", self.rent_per_day)


class Car(Vehicle):
    def __init__(self, vehicle_number, rent_per_day, seats):
        super().__init__(vehicle_number, rent_per_day)
        self.number_of_seats = seats

    def display_details(self):
        super().display_details()
        print("Seats:", self.number_of_seats)


class ElectricCar(Car):
    def __init__(self, vehicle_number, rent_per_day, seats, battery):
        super().__init__(vehicle_number, rent_per_day, seats)
        self.battery_capacity = battery

    def display_details(self):
        super().display_details()
        print("Battery capacity:", self.battery_capacity)

ev = ElectricCar("TN37EV1020", 3000, 5, 60)

ev.display_details()

print("Vehicle number using getter:", ev.get_vehicle_number())

days = int(input("Enter rental days: "))
print("Total rental cost:", ev.rental_cost(days))

