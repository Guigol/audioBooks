"""Users."""

from .data import users


class User:
   
    def __init__(self, name, book=None):
        """Initialise le nom, et un livre empreinté si c'est le cas."""
        self.name = name
        self.book = book
        if book:
            book.where = self

    def __str__(self):
        return f"{self.name}"

    def __repr__(self):
        return self.__str__()


class UserCleaner:
    """Génère un utilisateur d'après les données brutes."""

    NAME_INDEX = 0
    BOOK_INDEX = 1

    def __init__(self):
        """Initialise les données d'utilisateurs."""
        self.users = users

    def generate(self, data, lib):
        """Retourne un utilisateur à partir des données brutes.

        Attention ici l'exercice consistait à utiliser
        de vrais objets livres et pas juste le nom du livre !
        """
        name = data[self.NAME_INDEX]
        if len(data) > 1:
            book_name = data[self.BOOK_INDEX]
            book = lib.find_by_name(book_name)
        else:
            book = None

        return User(name, book)

    def list_from_data(self, lib):
        """Retourne une liste d'utilisateurs à partir des données brutes."""
        result = []
        for data in self.users:
            user = self.generate(data, lib)
            result.append(user)
        return result
