from models import Book, Member, Magazine, DVD, LibraryItem  # TODO: also import Magazine, DVD

before = LibraryItem.total_items
book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("DSA",1,102)
dvd = DVD("DSA Crash Course",1,120)

# TODO: create one Magazine and one DVD

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling
try:
    print("Borrowing with error handling")
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)
print("\n")
# 2. TODO: trigger the borrow-limit error and the not-borrowed error, catching each
print("Triggering the borrow-limit error and the not-borrowed error, catching each")
print("Borrow limit error: ")
# borrow limit error
try:
    bob.borrow(dvd)  
    bob.borrow(magazine)
except ValueError as e:
    print("Could not borrow:", e)

# Return error
print("Return error")
try:
    bob.return_item(book)
except ValueError as e:
    print("Could not borrow:", e)
print("\n")


# 3. Polymorphism: one loop, no type checks

# 4. Class attribute shared by all objects
print("Class attribute shared by all objects")
print("Total items created:", Book.total_items)

print("\n")
print("Check pointer - 2")
from models import LibraryItem

try:
    LibraryItem("x", 1)
except TypeError as e:
    print("Checkpoint passed:", e)

print("\n")
print("Check pointer - 3")
print("Initail items:", before)
print("New items:", LibraryItem.total_items )

print("\n")
print("check pointer - 4")

member = Member("Test", 1)  # max_items defaults to 3
items = [
    Book("Book", 1, "Author"),
    Magazine("Magazine", 2, 1),
    DVD("DVD", 3, 90),
]
extra = Book("Extra", 4, "Author")

for item in items:
    member.borrow(item)

for item in (extra, items[0]):
    try:
        member.borrow(item)
    except ValueError as e:
        print("Checkpoint passed:", e)
print("\n")
print("check pointer - 5")
print("Polymorphism: one loop, no type checks")
items = [book,magazine,dvd]  # TODO: add the magazine and the DVD
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

print("\n")

print("Check pointer - 6")
try:
    print(book.__available)
except AttributeError as e:
    print("Private attribute is inaccessible:", e)

print("Available through method:", book.is_available())
