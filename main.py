
class Book:
    def __init__(self, title, author, genre, year):
        self.title = title
        self.author = author
        self.genre = genre
        self.year = year
    def show_book(self):
        print(f"Title: {self.title}, Author: {self.author}, Genre: {self.genre}, Year: {self.year}")


books = []

while True:
    print("""
    ===== Library Management System =====

    1. Add Book
    2. View Books
    3. Search Book
    4. Delete Book
    5. Exit
    """)

    try:
        choice = int(input("Enter your choice: "))
    except:
        print("Enter a valid choice.")
        continue


    if choice == 1:
        title = input("Enter Book Title: ")
        author = input("Enter Book Author: ")
        genre = input("Enter Book Genre: ")
        year = int(input("Enter Book Year: "))
        book = Book(title, author, genre, year)
        books.append(book)
        print("Book added successfully.")

    elif choice == 2:
        for book in books:
            book.show_book()

    elif choice == 3:
        title = input("Enter Book Title: ")
        found = False
        for book in books:
            if book.title == title:
                book.show_book()
                found = True
                break
        if not found:
            print("Book not found")

    elif choice == 4:
        title = input("Enter Book Title: ")
        found = False
        for book in books:
            if book.title == title:
                books.remove(book)
                print("Book removed successfully!")
                found = True
                break
        if not found:
            print("Book not found")

    elif choice == 5:
            print("Thank you for using this library.")
            break
    else:
            print("Invalid choice.")

