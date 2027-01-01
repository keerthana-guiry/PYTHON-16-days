
class Book2:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def borrow(self):
        if self.available:
            self.available = False
            print("Book borrowed successfully!")
        else:
            print("Sorry, book is already borrowed.")

    def return_book(self):
        if not self.available:
            self.available = True
            print("Book returned successfully!")
        else:
            print("This book is already available.")

    def display(self):
        status = "Available" if self.available else "Borrowed"
        print(f"{self.title} | {self.author} | {status}")


# Store books in a list
books = [
    Book2("Python Basics", "John"),
    Book2("Java Programming", "James"),
    Book2("Data Structures", "Mark")
]


# Menu-driven program
while True:
    print("\n===== LIBRARY MANAGER =====")
    print("1. View Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\n--- Book List ---")
        for i, book in enumerate(books, start=1):
            print(i, end=". ")
            book.display()

    elif choice == "2":
        title = input("Enter book title to borrow: ")

        found = False
        for book in books:
            if book.title.lower() == title.lower():
                book.borrow()
                found = True
                break

        if not found:
            print("Book not found!")

    elif choice == "3":
        title = input("Enter book title to return: ")

        found = False
        for book in books:
            if book.title.lower() == title.lower():
                book.return_book()
                found = True
                break

        if not found:
            print("Book not found!")

    elif choice == "4":
        print("Thank you for using Library Manager!")
        break

    else:
        print("Invalid choice! Try again.")
