# main.py
from src.library import Library
from src.book import Book
from src.borrower import Borrower
from datetime import datetime

def pretty_date(dt):
    """Return formatted date string for due dates."""
    if dt is None:
        return "N/A"
    if isinstance(dt, datetime):
        return dt.strftime("%Y-%m-%d %H:%M")
    return str(dt)

def prompt_non_empty(prompt_text):
    """Prompt until non-empty input is given."""
    value = input(prompt_text).strip()
    while value == "":
        print("Input cannot be empty. Please try again.")
        value = input(prompt_text).strip()
    return value

def main():
    library = Library(loan_days=14)

    # Optional: seed library with a couple of books for quick testing
    library.add_book(Book("The Alchemist", "Paulo Coelho", "ISBN-001", "Fiction", 3))
    library.add_book(Book("Python Crash Course", "Eric Matthes", "ISBN-002", "Programming", 2))

    print("Welcome to the Library Management System (CLI)\n")

    while True:
        print("\nLibrary Menu")
        print("1. Add Book")
        print("2. Update Book")
        print("3. Remove Book")
        print("4. Add Borrower")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Search Books")
        print("8. Show All Books")
        print("9. Show Borrower Borrowed Books / Overdues")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        try:
            # -------------------- Add Book --------------------
            if choice == "1":
                title = prompt_non_empty("Title: ")
                author = prompt_non_empty("Author: ")
                isbn = prompt_non_empty("ISBN: ")
                genre = input("Genre: ").strip() or "Unknown"
                qty_text = prompt_non_empty("Quantity: ")
                try:
                    quantity = int(qty_text)
                    if quantity < 0:
                        raise ValueError()
                except ValueError:
                    print("Invalid quantity. Please enter a non-negative integer.")
                    continue

                library.add_book(Book(title, author, isbn, genre, quantity))
                # EXACT success message requested:
                print("Book added successfully!")

            # -------------------- Update Book --------------------
            elif choice == "2":
                isbn = prompt_non_empty("Enter ISBN of book to update: ")
                print("Press Enter to skip a field.")
                title = input("New title: ").strip() or None
                author = input("New author: ").strip() or None
                genre = input("New genre: ").strip() or None
                qty_raw = input("New quantity (leave blank to skip): ").strip()
                quantity = None
                if qty_raw != "":
                    try:
                        q = int(qty_raw)
                        if q < 0:
                            raise ValueError()
                        quantity = q
                    except ValueError:
                        print("Invalid quantity. Update aborted.")
                        continue
                try:
                    library.update_book(isbn, title=title, author=author, genre=genre, quantity=quantity)
                    # EXACT success message requested:
                    print("Book details updated successfully!")
                except Exception:
                    # If update_book failed (e.g., book not found), show friendly message
                    print("Book not found!")

            # -------------------- Remove Book --------------------
            elif choice == "3":
                isbn = prompt_non_empty("ISBN to remove: ")
                try:
                    removed = library.remove_book(isbn)
                    if removed:
                        # EXACT success message requested:
                        print("Book removed successfully!")
                    else:
                        print("Book not found!")
                except Exception:
                    print("Book not found!")

            # -------------------- Add Borrower --------------------
            elif choice == "4":
                name = prompt_non_empty("Name: ")
                contact = prompt_non_empty("Contact: ")
                membership_id = prompt_non_empty("Membership ID: ")
                try:
                    library.add_borrower(Borrower(name, contact, membership_id))
                    # EXACT success message requested:
                    print("Borrower added successfully!")
                except Exception:
                    # membership id duplicate or other error
                    print("Failed to add borrower. Membership ID may already exist.")

            # -------------------- Borrow Book --------------------
            elif choice == "5":
                membership_id = prompt_non_empty("Membership ID: ")
                isbn = prompt_non_empty("ISBN to borrow: ")
                ok, info = library.borrow_book(membership_id, isbn)
                if ok:
                    # info is due_date (datetime) — print exact success pattern
                    print(f"Borrowed successfully. Due on: {pretty_date(info)}")
                else:
                    # friendly fallback
                    print("Cannot borrow the book. Check availability or membership ID.")

            # -------------------- Return Book --------------------
            elif choice == "6":
                membership_id = prompt_non_empty("Membership ID: ")
                isbn = prompt_non_empty("ISBN to return: ")
                ok, info = library.return_book(membership_id, isbn)
                if ok:
                    # EXACT success message requested:
                    print("Returned successfully!")
                else:
                    print("Return failed! Check ISBN or membership ID.")

            # -------------------- Search Books --------------------
            elif choice == "7":
                field = input("Search field (title/author/genre/isbn) [title]: ").strip().lower() or "title"
                if field not in ("title", "author", "genre", "isbn"):
                    print("Invalid search field. Use title, author, genre, or isbn.")
                    continue
                query = prompt_non_empty("Query: ")
                results = library.search_books(query, field=field)
                if not results:
                    print("No matching books found.")
                else:
                    for b in results:
                        print(f"{b.title} | {b.author} | {b.isbn} | {b.genre} | copies: {b.quantity}")

            # -------------------- Show All Books --------------------
            elif choice == "8":
                books = library.list_books()
                if not books:
                    print("No books in library.")
                else:
                    for b in books:
                        print(f"{b.title} | {b.author} | {b.isbn} | {b.genre} | copies: {b.quantity}")

            # -------------------- Borrower Borrowed Books / Overdues --------------------
            elif choice == "9":
                mem = input("Enter membership ID to check (leave blank to list all overdues): ").strip()
                if mem:
                    borrower = library._find_borrower_by_membership(mem)
                    if not borrower:
                        print("No borrower found with that Membership ID.")
                    else:
                        borrowed = borrower.list_borrowed()
                        if not borrowed:
                            print(f"Borrower {borrower.name} has no borrowed books.")
                        else:
                            now = datetime.now()
                            for isbn, title, due in borrowed:
                                status = "OVERDUE" if due < now else "Due"
                                print(f"{isbn} | {title} | due: {pretty_date(due)} | {status}")
                else:
                    overdues = library.list_all_overdues()
                    if not overdues:
                        print("No overdue books found.")
                    else:
                        for mid, name, isbn, title, due in overdues:
                            print(f"{mid} | {name} | {isbn} | {title} | due: {pretty_date(due)}")

            # -------------------- Exit --------------------
            elif choice == "0":
                print("Goodbye.")
                break

            else:
                print("Invalid choice. Please enter a number from the menu.")
        except Exception as e:
            # Generic catch-all to avoid crashing; show simple message
            print("An error occurred:", e)

if __name__ == "__main__":
    main()
