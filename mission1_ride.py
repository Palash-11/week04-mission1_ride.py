# ---------- Parent class ----------
class Ride:
    base = 0          # class attribute
    per_km = 0        # class attribute
    total_rides = 0   # class-level counter

    def __init__(self, rider, km):
        self.rider = rider
        self.km = km
        Ride.total_rides += 1   # incremented on the class, not on self

    def fare(self):
        return self.base + self.per_km * self.km


# ---------- Child classes ----------
class Bike(Ride):
    base = 20
    per_km = 12


class CNG(Ride):
    base = 30
    per_km = 18


class Car(Ride):
    base = 60
    per_km = 30
    ac_charge = 50

    def __init__(self, rider, km, ac=False):
        super().__init__(rider, km)   # parent handles rider, km and the counter
        self.ac = ac

    def fare(self):
        total = super().fare()        # base + per_km * km comes from the parent
        if self.ac:
            total += self.ac_charge
        return total


# ---------- Driver ----------
class Driver:
    def __init__(self, name):
        self.name = name
        self.__balance = 0            # private

    @property
    def balance(self):                # read-only access
        return self.__balance

    def complete(self, ride):
        # 80% goes to the driver, 20% to the company commission
        self.__balance += ride.fare() * 80 / 100

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            print(f"Tk {amount} withdrawn")


# ---------- Main ----------
rides = [
    Bike("Rafi", 5),
    CNG("Nila", 10),
    Car("Tanvir", 10, ac=True),
    Car("Sumi", 4),
]

milon = Driver("Milon")

# Polymorphism: no if-statements in the loop
total_fare = 0
for ride in rides:
    print(f"{type(ride).__name__} | {ride.rider} | {ride.km} km -> Tk {ride.fare()}")
    total_fare += ride.fare()
    milon.complete(ride)

commission = total_fare * 20 / 100

print("Total fare:", total_fare)                      # 880
print("Company commission:", commission)              # 176.0
print("Milon's balance:", milon.balance)              # 704.0
print("Ride.total_rides =", Ride.total_rides)         # 4

milon.withdraw(500)
print("Balance:", milon.balance)                      # 204.0
milon.withdraw(300)                                   # Insufficient balance
milon.withdraw(-50)                                   # Amount must be greater than 0

# milon.balance = 5000   # <- raises AttributeError (take a screenshot, then comment out)