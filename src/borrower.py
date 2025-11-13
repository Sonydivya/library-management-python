# src/borrower.py

from datetime import datetime

class Borrower:
    def __init__(self, name: str, contact: str, membership_id: str):
        """
        Initialize Borrower.
        borrowed_books is a list of tuples: (isbn, title, due_date)
        """
        self.name = name
        self.contact = contact
        self.membership_id = membership_id
        self.borrowed_books = []  # list of (isbn, title, due_date: datetime)

    def update_contact(self, new_contact: str):
        self.contact = new_contact

    def add_borrowed_book(self, isbn: str, title: str, due_date: datetime):
        self.borrowed_books.append((isbn, title, due_date))

    def remove_borrowed_book(self, isbn: str):
        # Remove first occurrence of isbn
        for i, (b_isbn, b_title, b_due) in enumerate(self.borrowed_books):
            if b_isbn == isbn:
                self.borrowed_books.pop(i)
                return True
        return False

    def list_borrowed(self):
        return list(self.borrowed_books)

    def has_borrowed(self, isbn: str) -> bool:
        return any(b_isbn == isbn for (b_isbn, _, _) in self.borrowed_books)

    def __repr__(self):
        return f"Borrower(name={self.name!r}, membership_id={self.membership_id!r}, borrowed_books={len(self.borrowed_books)})"
