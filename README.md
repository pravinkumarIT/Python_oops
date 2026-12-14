# Python OOP – 4 Programming Challenges

A set of four beginner-friendly Python programs that demonstrate the core concepts of Object-Oriented Programming (OOP).

## Programs

| # | Program | Concepts |
|---|---------|----------|
| 1 | Library Management System | Encapsulation, Classes and Objects |
| 2 | Employee Salary Management | Inheritance, Method Overriding, Polymorphism |
| 3 | Online Shopping Payment System | Abstraction, Inheritance, Polymorphism |
| 4 | Vehicle Rental System | Multilevel Inheritance, Method Overriding, Encapsulation |

## Project Structure

```
python-oop-challenges/
├── question1_library.py
├── question2_employee.py
├── question3_payment.py
├── question4_vehicle.py
└── README.md
```

## Program Details

### 1. Library Management System
A `Library` class with private attributes (`__book_name`, `__author`, `__available_copies`).
- `borrow_book()` decreases copies by 1, or shows a message if none are left
- `return_book()` increases copies by 1
- A getter method reads the available copies
- Direct modification of copies from outside the class is prevented

### 2. Employee Salary Management
A parent class `Employee` with child classes `Developer`, `Manager` and `Intern`.
- Developer gets a 20% bonus
- Manager gets a 30% bonus
- Intern gets a fixed Rs.2000 added
- Objects are stored in a list and `calculate_salary()` is called in a loop

### 3. Online Shopping Payment System
An abstract class `Payment` with child classes `UPI`, `CreditCard` and `NetBanking`.
- `process_payment()` is abstract, so every child must implement it
- `display_message()` is a concrete method shared by all children
- UPI adds a 2% charge, CreditCard adds 5%, NetBanking adds none

### 4. Vehicle Rental System
A three-level chain: `Vehicle` → `Car` → `ElectricCar`.
- `__vehicle_number` is private and read through a getter
- `display_details()` is overridden in each child
- `super().__init__()` passes common values up to the parent
- Rental cost is calculated from rent per day and number of days

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/python-oop-challenges.git
   cd python-oop-challenges
   ```
3. Run any program:
   ```bash
   python question1_library.py
   python question2_employee.py
   python question3_payment.py
   python question4_vehicle.py
   ```

## Sample Output

**Question 2**
```
Arun salary: 60000.0
Priya salary: 104000.0
Karthik salary: 12000
```

**Question 4 (3 rental days)**
```
Vehicle number: TN37EV1020
Rent per day: 3000
Seats: 5
Battery capacity: 60
Vehicle number using getter: TN37EV1020
Total rental cost: 9000
```

## OOP Concepts Covered

- **Encapsulation:** hiding data using private attributes and accessing it through getters
- **Inheritance:** a child class reusing the parent's attributes and methods
- **Multilevel inheritance:** a chain of classes (grandparent → parent → child)
- **Method overriding:** a child redefining a parent's method
- **Polymorphism:** the same method call behaving differently for different objects
- **Abstraction:** abstract classes that force children to implement certain methods

## Author

**Pravin Kumar Thanigaivel**
B.Tech Information Technology, Bannari Amman Institute of Technology

## License

This project is for learning purposes.
