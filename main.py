"""Point d'entrée."""

# l'utilisation de pprint permet de mieux afficher les conteneurs.
from pprint import pprint

from books.user import UserCleaner
from books.lib import Lib


def main():
    """Code client."""
    lib = Lib()

    books = lib.books
    users = UserCleaner().list_from_data(lib)

    print("Tous les livres :")
    pprint(books)
    print()
    print("Tous les utilisateurs :")
    pprint(users)
    print()

    lib.sort_by_type()
    print("Mes livres triés par type:")
    pprint(books)
    print()

    book = lib.get_random_choice()
    print(f"Livre récupéré au hasard: {book}")
    print()

    books_lent = lib.get_books_lent()
    print("J'ai prêté ces livres:")
    pprint(books_lent)
    print()

    for book in books_lent:
        print(f"Le livre '{book}' est empreinté par", book.where)

if __name__ == "__main__":
    main()
