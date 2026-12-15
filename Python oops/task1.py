# Question 1: Library Management System

# Concepts: Encapsulation + Classes and Objects

# Create a class Library with the following attributes:

# __book_name
# __author
# __available_copies

# Requirements:

# Create a constructor to initialize book details.
# Create a method borrow_book() that decreases available copies by 1.
# If no copies are available, display an appropriate message.
# Create a method return_book() that increases available copies by 1.
# Create a getter method to display available copies.
# Prevent direct modification of available copies.
 
 
class Library:
    def __init__(self, book_name, author, copies):
        self.__book_name = book_name
        self.__author = author
        self.__available_copies = copies

    def borrow_book(self):
        if self.__available_copies > 0:
            self.__available_copies -= 1
            print("Book borrowed")
        else:
            print("No copies available")

    def return_book(self):
        self.__available_copies += 1
        print("Book returned")

    def get_copies(self):
        return self.__available_copies


b = Library("Python", "Guido", 2)

print("Copies:", b.get_copies())
b.borrow_book()
b.borrow_book()
b.borrow_book()
print("Copies:", b.get_copies())
b.return_book()
print("Copies:", b.get_copies())