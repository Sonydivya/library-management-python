# src/library.py

from datetime import datetime, timedelta
from src.book import Book
from src.borrower import Borrower

class Library:
    def __init__(self, loan_days: int = 14):
        """
        Library holds lists of Book objects and Borrower objects.
        loan_days specifies default loan period for borrowed books.
        """
        self.books = []      # list of Book
        self.borrowers = []  # list of Borrower
        self.loan_days = int(loan_days)

    # -----------------------
    # Book management
    # -----------------------
    def add_book(self, book: Book):
        """
        Add a Book instance. If ISBN exists, increase quantity.
        """
        existing = self._find_book_by_isbn(book.isbn)
        if existing:
            existing.quantity += book.quantity
        else:
            self.books.append(book)

    def update_book(self, isbn, **kwargs):
        book = self._find_book_by_isbn(isbn)
        if not book:
            raise ValueError("Book not found")
        book.update_details(**kwargs)
        return book

    def remove_book(self, isbn):
        book = self._find_book_by_isbn(isbn)
        if not book:
            return False
        self.books.remove(book)
        return True

    # -----------------------
    # Borrower management
    # -----------------------
    def add_borrower(self, borrower: Borrower):
        if self._find_borrower_by_membership(borrower.membership_id):
            raise ValueError("Membership ID already exists")
        self.borrowers.append(borrower)

    def update_borrower(self, membership_id, name=None, contact=None):
        borrower = self._find_borrower_by_membership(membership_id)
        if not borrower:
            raise ValueError("Borrower not found")
        if name: borrower.name = name
        if contact: borrower.contact = contact
        return borrower

    def remove_borrower(self, membership_id):
        borrower = self._find_borrower_by_membership(membership_id)
        if not borrower:
            return False
        if borrower.borrowed_books:
            # Do not remove borrower who currently has borrowed books
            raise ValueError("Borrower has borrowed books; cannot remove")
        self.borrowers.remove(borrower)
        return True

    # -----------------------
    # Borrowing / Returning
    # -----------------------
    def borrow_book(self, membership_id: str, isbn: str):
        borrower = self._find_borrower_by_membership(membership_id)
        if not borrower:
            return False, "Borrower not found"

        book = self._find_book_by_isbn(isbn)
        if not book:
            return False, "Book not found"

        if book.quantity <= 0:
            return False, "No copies available"

        # Reduce quantity and add to borrower's list
        book.quantity -= 1
        due_date = datetime.now() + timedelta(days=self.loan_days)
        borrower.add_borrowed_book(isbn, book.title, due_date)
        return True, due_date

    def return_book(self, membership_id: str, isbn: str):
        borrower = self._find_borrower_by_membership(membership_id)
        if not borrower:
            return False, "Borrower not found"

        removed = borrower.remove_borrowed_book(isbn)
        if not removed:
            return False, "This borrower did not borrow that ISBN"

        book = self._find_book_by_isbn(isbn)
        if book:
            book.quantity += 1
        else:
            # If library no longer has the book record, create a minimal record
            self.books.append(Book(title="Unknown (returned)", author="Unknown", isbn=isbn, genre="Unknown", quantity=1))
        return True, "Returned successfully"

    # -----------------------
    # Search and availability
    # -----------------------
    def search_books(self, query: str, field: str = "title"):
        """
        Search the books list. field can be 'title', 'author', 'genre', or 'isbn'.
        Returns a list of matching Book objects.
        """
        q = query.lower().strip()
        if field not in ("title", "author", "genre", "isbn"):
            raise ValueError("Invalid search field")
        result = []
        for b in self.books:
            value = getattr(b, field).lower()
            if q in value:
                result.append(b)
        return result

    def show_availability(self, isbn: str):
        book = self._find_book_by_isbn(isbn)
        if not book:
            return None
        return book.quantity

    # -----------------------
    # Overdue handling
    # -----------------------
    def check_overdue_for_borrower(self, membership_id: str):
        borrower = self._find_borrower_by_membership(membership_id)
        if not borrower:
            return []
        now = datetime.now()
        overdue = []
        for isbn, title, due in borrower.borrowed_books:
            if due < now:
                overdue.append((isbn, title, due))
        return overdue

    def list_all_overdues(self):
        now = datetime.now()
        results = []
        for borrower in self.borrowers:
            for isbn, title, due in borrower.borrowed_books:
                if due < now:
                    results.append((borrower.membership_id, borrower.name, isbn, title, due))
        return results

    # -----------------------
    # Helper private methods
    # -----------------------
    def _find_book_by_isbn(self, isbn: str):
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    def _find_borrower_by_membership(self, membership_id: str):
        for br in self.borrowers:
            if br.membership_id == membership_id:
                return br
        return None

    # Small utility to list books and borrowers (for debugging / show)
    def list_books(self):
        return list(self.books)

    def list_borrowers(self):
        return list(self.borrowers)
