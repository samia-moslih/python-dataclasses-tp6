from collections import namedtuple

from livre import Livre


if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())

    livre_promo = livre.promo(7.50)
    print("Original :", livre)
    print("Promotion :", livre_promo)
    print("Livre rechargé :", Livre.from_json(livre.to_json()))

    catalogue = [livre, Livre("Dune", "Frank Herbert", 1965, 12.50)]
    print("Triés par prix :", sorted(catalogue))

    LivreTuple = namedtuple("LivreTuple", ["titre", "auteur", "annee", "prix"])
    livre_tuple = LivreTuple("1984", "George Orwell", 1949, 9.90)
    print("namedtuple :", livre_tuple)
