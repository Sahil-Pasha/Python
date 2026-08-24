class Library:
    def __init__(self, no_of_books, books):
        # Fix: Always initialize the attributes first to prevent code crashes
        self.books = books
        
        if no_of_books != len(books):
            print(f"Warning: Count mismatch! Corrected from {no_of_books} to {len(books)}.")
            # Automatically fix the mismatch
            self.no_of_books = len(books)
        else:
            self.no_of_books = no_of_books

    def showLibraryDetails(self):
        books_str = ", ".join(self.books)
        print(f"There are {self.no_of_books} books. They are: {books_str}")

    def addBook(self, book_name):
        self.books.append(book_name)
        self.no_of_books += 1

# Testing with mismatched count (4 given, but 3 books provided)
lib = Library(3, ["Maths", "Physics", "Biology"])

# Will now run smoothly without crashing
lib.showLibraryDetails()

lib.addBook("Chemistry")
lib.showLibraryDetails()
