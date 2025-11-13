# src/book.py

class Book:
    def __init__(self, title: str, author: str, isbn: str, genre: str, quantity: int):
        """
        Initialize a Book with given attributes.
        """
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.quantity = max(0, int(quantity))  # ensure non-negative

    def update_details(self, title=None, author=None, isbn=None, genre=None, quantity=None):
        """
        Update provided fields. None means "do not change".
        """
        if title is not None:
            self.title = title
        if author is not None:
            self.author = author
        if isbn is not None:
            self.isbn = isbn
        if genre is not None:
            self.genre = genre
        if quantity is not None:
            q = int(quantity)
            if q >= 0:
                self.quantity = q
            else:
                raise ValueError("Quantity cannot be negative")

    def is_available(self) -> bool:
        """
        Returns True if at least one copy is available.
        """
        return self.quantity > 0

    def __repr__(self):
        return f"Book(title={self.title!r}, author={self.author!r}, isbn={self.isbn!r}, genre={self.genre!r}, quantity={self.quantity})"
