
class Book:
    def __init__(self, bid, name, price, author):
        self.bid = bid
        self.name = name
        self.price = price
        self.author = author


books = {}


def add_book():
    bid = int(input("Enter Book ID: "))

    if bid in books:
        print("Book ID already exists!")
    else:
        name = input("Enter Book Name: ")
        price = float(input("Enter Book Price: "))
        author = input("Enter Author Name: ")

        book = Book(bid, name, price, author)

        books[bid] = {
            "name": book.name,
            "price": book.price,
            "author": book.author
        }

        print("Book added successfully!")


def delete_book():
    bid = int(input("Enter Book ID to delete: "))

    if bid in books:
        del books[bid]
        print("Book deleted successfully!")
    else:
        print("Book not found!")


def display_books():
    if not books:
        print("No books available!")
    else:
        print("\nAll Books:")

        # Dictionary comprehension
        book_list = {
            bid: details for bid, details in books.items()
        }

        for bid, details in book_list.items():
            print("\nBook ID:", bid)
            print("Name:", details["name"])
            print("Price:", details["price"])
            print("Author:", details["author"])


def search_book():
    bid = int(input("Enter Book ID to search: "))

    # Dictionary comprehension
    result = {
        key: value for key, value in books.items()
        if key == bid
    }

    if result:
        for key, value in result.items():
            print("\nBook Found!")
            print("Book ID:", key)
            print("Name:", value["name"])
            print("Price:", value["price"])
            print("Author:", value["author"])
    else:
        print("Book not found!")
