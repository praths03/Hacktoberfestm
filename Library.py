import os

class Library:
    def __init__(self, name):
        self.name = name
        self.books = {}

    def add_book(self, title, copies):
        self.books[title] = self.books.get(title, 0) + copies
        print(f"Added {copies} copies of '{title}'.")

    def lend_book(self, title, borrower):
        if title in self.books and self.books[title] > 0:
            self.books[title] -= 1
            print(f"'{title}' has been lent to {borrower}.")
        else:
            print(f"Sorry, '{title}' is not available right now.")

    def return_book(self, title):
        self.books[title] = self.books.get(title, 0) + 1
        print(f"'{title}' has been returned.")

    def display_books(self):
        print(f"\nBooks available in {self.name}:")
        for title, copies in self.books.items():
            print(f"{title} - {copies} copies")

def save_library(library, filename="library_data.txt"):
    with open(filename, "w") as file:
        for title, copies in library.books.items():
            file.write(f"{title}:{copies}\n")
    print("\nLibrary data saved successfully!")

def load_library(filename="library_data.txt"):
    library = Library("My Library")
    if os.path.exists(filename):
        with open(filename, "r") as file:
            for line in file:
                title, copies = line.strip().split(":")
                library.books[title] = int(copies)
    return library

def main():
    library = load_library()
    print("Welcome to the Library Management System!")
    
    while True:
        print("\nOptions:")
        print("1. Add Book")
        print("2. Lend Book")
        print("3. Return Book")
        print("4. Display Books")
        print("5. Save and Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            title = input("Enter book title: ")
            copies = int(input("Enter number of copies: "))
            library.add_book(title, copies)
        elif choice == "2":
            title = input("Enter book title: ")
            borrower = input("Enter borrower's name: ")
            library.lend_book(title, borrower)
        elif choice == "3":
            title = input("Enter book title: ")
            library.return_book(title)
        elif choice == "4":
            library.display_books()
        elif choice == "5":
            save_library(library)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
