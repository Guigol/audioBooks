"""Définit la bibliothèque virtuelle."""

import random

from .book import BookCleaner
from .data import books


class Lib:
    """Bibliothèque de livres."""

    def __init__(self):
        """Initialise les livres."""
        self.books = []
        for book_data in books:
            book = BookCleaner(book_data).generate()
            book.where = self
            self.books.append(book)

        self.sort_by_author_and_name()

    def sort_by_author_and_name(self):
        """Tri les livres par auteur et par nom."""
        self.books.sort(key=lambda book: (book.author, book.name))

    def sort_by_type(self):
        """Tri les livres par type."""
        self.books.sort(key=lambda book: book.type)

    def get_random_choice(self):
        """Retourne un livre au hasard."""
        return random.choice(self.books)

    def get_books_lent(self):
        """retourne la liste des livres utilisés."""
        books_lent = []
        for book in self.books:
            if book.where is not self:  # le livre n'est pas dans la bibliothèque
                books_lent.append(book)
        return books_lent

    def find_by_name(self, name):
        """Retourne un livre si le nom correspond, sinon None."""
        for book in self.books:
            if name == book.name:
                return book
        return None
