# Question 3: Online Shopping Payment System

# Concepts: Abstraction + Inheritance + Polymorphism

# Create an abstract class Payment with:

# Abstract method process_payment(amount).
# Concrete method display_message() that prints "Payment Processing Started".

# Create three child classes:

# UPI
# Apply a 2% transaction charge.
# CreditCard
# Apply a 5% transaction charge.
# NetBanking
# No transaction charge.

# Requirements:

# Each child class must implement process_payment().
# Create objects for all payment methods.
# Call the same method using different objects.
# Display the final payment amount.
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass

    def display_message(self):
        print("Payment Processing Started")


class UPI(Payment):
    def process_payment(self, amount):
        self.display_message()
        total = amount + amount * 0.02
        print("UPI payment")
        print("Final amount:", total)


class CreditCard(Payment):
    def process_payment(self, amount):
        self.display_message()
        total = amount + amount * 0.05
        print("Credit card payment")
        print("Final amount:", total)


class NetBanking(Payment):
    def process_payment(self, amount):
        self.display_message()
        total = amount
        print("Net banking payment")
        print("Final amount:", total)


# main
amount = int(input("Enter amount: "))

u = UPI()
c = CreditCard()
n = NetBanking()

payments = [u, c, n]

for p in payments:
    p.process_payment(amount)
    print()