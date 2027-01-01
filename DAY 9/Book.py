#Create a Book class with a title and author, and make two objects.
#Add a describe() method that returns both.


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def describe(self):
        return f"{self.title} is written by {self.author}"


book1 = Book("Wings of Fire", "A.P.J. Abdul Kalam")
book2 = Book("The Alchemist", "Paulo Coelho")

'''print(book1.title)
print(book1.author)

print(book2.title)
print(book2.author)'''

print(book1.describe())
print(book2.describe())
