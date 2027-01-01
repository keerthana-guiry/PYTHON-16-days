class Book1:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}"


book1 = Book1("Wings of Fire", "A.P.J. Abdul Kalam")
book2 = Book1("The Alchemist", "Paulo Coelho")

print(book1)
print(book2)