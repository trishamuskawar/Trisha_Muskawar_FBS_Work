
import book

while True:
    print("\n===== BOOK MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Delete Book by ID")
    print("3. Display All Books")
    print("4. Search Book by ID")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        book.add_book()

    elif choice == 2:
        book.delete_book()

    elif choice == 3:
        book.display_books()

    elif choice == 4:
        book.search_book()

    elif choice == 5:
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Try Again.")
