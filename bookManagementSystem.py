class Book:
    def __init__(self, title, author, isbn, status="available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status

    def borrow_book(self):
        if self.status == "available":
            self.status = "borrowed"
            print(f"You have successfully borrowed the book: {self.title}")
        else:
            print(f"Sorry, the book: {self.title} is currently not available for borrowing.")

    def return_book(self):
        if self.status == "borrowed":
            self.status = "available"
            print(f"You have successfully returned the book: {self.title}")
        else:
            print(f"The book: {self.title} was not borrowed.")

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) - {self.status}"


class Member:
    def __init__(self, name, member_id):
        self.name = name    
        self.member_id = member_id
        self.borrowed_books = []

    def borrow(self, book: Book):
        if book.status == "available":
            book.status = "borrowed"
            self.borrowed_books.append(book)
            print(f"{self.name} has borrowed the book: {book.title}")
        else:
            print(f"Sorry, the book: {book.title} is currently not available for borrowing.")

    def return_book(self, book: Book):
        if book in self.borrowed_books:
            book.status = "available"
            self.borrowed_books.remove(book)
            print(f"{self.name} has returned the book: {book.title}")
        else:
            print(f"{self.name} did not borrow the book: {book.title}")

    def __str__(self):
        return f"{self.name} (ID: {self.member_id})"


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book: Book):
        self.books.append(book)
        print(f"Book added: {book.title}")

    def remove_book(self, book: Book):
        if book in self.books:
            self.books.remove(book)
            print(f"Book removed: {book.title}")
        else:
            print(f"Book not found: {book.title}")

    def register_member(self, member: Member):
        self.members.append(member)
        print(f"Member registered: {member.name}")

    def find_book_by_isbn(self, isbn: str):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def find_member_by_id(self, member_id: str):
        for m in self.members:
            if m.member_id == member_id:
                return m
        return None

    def list_books(self):
        if not self.books:
            print("No books in library.")
            return
        for book in self.books:
            print(book)

    def list_members(self):
        if not self.members:
            print("No members registered.")
            return
        for m in self.members:
            borrowed = ", ".join(b.title for b in m.borrowed_books) or "None"
            print(f"{m} - Borrowed: {borrowed}")

    


def _print_menu():
    print("\n############# Library Management System #############")
    print("1. List books")
    print("2. Add book")
    print("3. Remove book")
    print("4. List members")
    print("5. Register member")
    print("6. Borrow book")
    print("7. Return book")
    print("8. Exit")


def run_cli():
    lib = Library()

    # sample data
    lib.add_book(Book("1984", "George Orwell", "ISBN003"))
    lib.add_book(Book("Pessimistic Tree", "Krishna Agarwal", "K141206"))
    lib.add_book(Book("To Kill a Mockingbird", "Harper Lee", "ISBN002"))
    lib.add_book(Book("Qayamat", "Baba", "B065"))
    lib.register_member(Member("Nivit", "M001"))
    lib.register_member(Member("Aseem", "A002"))
    lib.register_member(Member("Baba", "B003"))
    lib.register_member(Member("Nilang", "N004"))

    while True:
        _print_menu()
        choice = input("Enter choice: ").strip()
        if choice == "1":
            lib.list_books()
        elif choice == "2":
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            isbn = input("ISBN: ").strip()
            lib.add_book(Book(title, author, isbn))

        elif choice == "3":
            isbn = input("Book ISBN to remove: ").strip()
            book = lib.find_book_by_isbn(isbn)
            if not book:
                print("Book not found.")
            else:
                lib.remove_book(book)

        elif choice == "4":
            lib.list_members()
        elif choice == "5":
            name = input("Member name: ").strip()
            member_id = input("Member ID: ").strip()
            lib.register_member(Member(name, member_id))
        elif choice == "6":
            member_id = input("Member ID: ").strip()
            isbn = input("Book ISBN: ").strip()
            member = lib.find_member_by_id(member_id)
            book = lib.find_book_by_isbn(isbn)
            if not member:
                print("Member not found.")
            elif not book:
                print("Book not found.")
            else:
                member.borrow(book)
        elif choice == "7":
            member_id = input("Member ID: ").strip()
            isbn = input("Book ISBN: ").strip()
            member = lib.find_member_by_id(member_id)
            book = lib.find_book_by_isbn(isbn)
            if not member:
                print("Member not found.")
            elif not book:
                print("Book not found.")
            else:
                member.return_book(book)
        elif choice == "8":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    run_cli()

