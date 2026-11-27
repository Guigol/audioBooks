"""BOOKS"""

class Book:
    """Book."""

    def __init__(self, name, author):
        """Initialise le nom et l'auteur. """
        self.name = name
        self.author = author
        self.where = None

    def __str__(self):
        return f"{self.name} ({self.author}) - {self.type}"

    def __repr__(self) -> str:
        return str(self)


class BookPoche(Book):
    """Livre de poche."""

    type = "poche"

    def __init__(self, name, author):
        """Initialise le type."""
        super().__init__(name, author)
        self.magnetic_tape = True


class BookDeluxe(Book):
    """Livre deluxe."""

    type = "deluxe"

    def __init__(self, name, author):
        """Initialise le type."""
        super().__init__(name, author)
        self.mega_octets = 4700


class BookCleaner:
    """Génère un livre à partir de données brutes."""

    NAME_AND_AUTHOR_INDEX = 0
    TYPE_INDEX = 1

    def __init__(self, book_data):
        self.book_data = book_data

    def generate(self):
        """Génère le livre."""
        name = self.generate_name()
        author = self.generate_author()
        type = self.generate_type()

        # ici on itère sur un tuple de classes (et non d'instances) !
        for Book in (BookPoche, BookDeluxe):
            # on vérifie le type du livre par rapport au type de chaque classe
            if type == Book.type:
                # et on retourne un instance de la classe choisie.
                return Book(name, author)

    def generate_name(self):
        """Génère le nom."""
        name_author = self.book_data[self.NAME_AND_AUTHOR_INDEX]
        return name_author[: name_author.index("(")].strip()

    def generate_author(self):
        """Génère l'auteur'."""
        name_author = self.book_data[self.NAME_AND_AUTHOR_INDEX]
        author_with_parenthesis = name_author[name_author.index("(") :]
        author_letters = author_with_parenthesis.replace("(", "").replace(")", "")
        return (author_letters)

    def generate_type(self):
        """Génère le type."""
        return self.book_data[self.TYPE_INDEX].lower()
