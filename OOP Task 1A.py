class Member:
    def __init__(self, name, member_id): # FIXED: Changed _init_ to __init__
        self.__name = name
        self.__member_id = member_id
        self.__borrowed_books = []

    # Getter for name
    def get_name(self):
        return self.__name

    # Setter for name (cannot be empty)
    def set_name(self, new_name):
        if new_name.strip() != "":
            self.__name = new_name
        else:
            print("Name cannot be empty!")

    # Method to borrow a book
    def borrow_book(self, book_name):
        self.__borrowed_books.append(book_name)
        print(f'"{book_name}" has been borrowed.')

    # Method to return a book
    def return_book(self, book_name):
        if book_name in self.__borrowed_books:
            self.__borrowed_books.remove(book_name)
            print(f'"{book_name}" has been returned.')
        else:
            print(f'"{book_name}" is not in the borrowed list.')

    # Show info method
    def show_info(self):
        print(f"Member Name: {self.__name}")
        print(f"Member ID: {self.__member_id}")
        # FIXED: Changed self._borrowed_books to self.__borrowed_books
        print("Borrowed Books:", ", ".join(self.__borrowed_books) if self.__borrowed_books else "None")

    # Protected access to borrowed books (read-only)
    @property
    def borrowed_books(self):
        return self.__borrowed_books.copy()  # Return a copy to prevent modification


# Example Usage
member1 = Member("Trisha", "M001")
member1.borrow_book("Harry Potter")
member1.borrow_book("The Alchemist")
member1.show_info()

member1.return_book("Harry Potter")
member1.show_info()

member1.set_name("")  # Won’t change name
member1.set_name("Trisha Patel")
member1.show_info()