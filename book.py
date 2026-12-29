class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
    def get_info(self):
        return f"Title: {self.title} | Author: {self.author} | Price: {self.price}"
book1 = Book("Pride and Prejudice", "Jane Austen", 650000)
print(book1.get_info())