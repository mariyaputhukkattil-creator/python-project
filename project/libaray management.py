import os

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = False

    def __str__(self):
        return f"{self.book_id}, {self.title}, {self.author}, {'Issued' if self.issued else 'Available'}"

class Library:
    def __init__(self, filename="library.txt"):
        self.filename = filename
        self.books = []
        self.load_books()

    def load_books(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                for line in file:
                    book_id, title, author, issued = line.strip().split(", ")
                    book = Book(book_id, title, author)
                    book.issued = issued == "Issued"
                    self.books.append(book)

    def save_books(self):
        with open(self.filename, "w") as file:
            for book in self.books:
                file.write(f"{book.book_id}, {book.title}, {book.author}, {'Issued' if book.issued else 'Available'}\n")

    def add_book(self, book_id, title, author):
        self.books.append(Book(book_id, title, author))
        self.save_books()
        print("Book added successfully!")

    def view_books(self):
        if not self.books:
            print("No books available.")
        else:
            for book in self.books:
                print(book)

    def issue_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.issued:
                    book.issued = True
                    self.save_books()
                    print("Book issued successfully!")
                    return
                else:
                    print("Book is already issued.")
                    return
        print("Book not found.")

    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.issued:
                    book.issued = False
                    self.save_books()
                    print("Book returned successfully!")
                    return
                else:
                    print("Book was not issued.")
                    return
        print("Book not found.")


def main():
    library = Library()

    while True:
        print("\nLibrary Management System")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            book_id = input("Enter Book ID: ")
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            library.add_book(book_id, title, author)
        elif choice == "2":
            library.view_books()
        elif choice == "3":
            book_id = input("Enter Book ID to issue: ")
            library.issue_book(book_id)
        elif choice == "4":
            book_id = input("Enter Book ID to return: ")
            library.return_book(book_id)
        elif choice == "5":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()


    