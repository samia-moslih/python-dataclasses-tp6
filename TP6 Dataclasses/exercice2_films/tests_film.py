import json
import unittest
from dataclasses import FrozenInstanceError

from film import Film, charger_favoris, serialiser_favoris


class TestFilm(unittest.TestCase):
    def setUp(self) -> None:
        self.film = Film("1984", "Michael Radford", 1984, 7.1)

    def test_film_est_immuable(self) -> None:
        with self.assertRaises(FrozenInstanceError):
            self.film.note = 8.0  # type: ignore[misc]

    def test_note_aux_limites_est_acceptee(self) -> None:
        self.assertEqual(Film("A", "B", 2000, 0).note, 0.0)
        self.assertEqual(Film("A", "B", 2000, 10).note, 10.0)

    def test_note_hors_limites_est_refusee(self) -> None:
        for note in (-0.1, 10.1):
            with self.subTest(note=note), self.assertRaises(ValueError):
                Film("A", "B", 2000, note)

    def test_types_et_champs_vides_sont_refuses(self) -> None:
        cas_invalides = [
            (None, "Réalisateur", 2000, 5),
            ("Titre", "", 2000, 5),
            ("Titre", "Réalisateur", True, 5),
            ("Titre", "Réalisateur", 2000, "8"),
        ]
        for arguments in cas_invalides:
            with self.subTest(arguments=arguments), self.assertRaises((TypeError, ValueError)):
                Film(*arguments)

    def test_est_classique(self) -> None:
        self.assertTrue(self.film.est_classique())
        self.assertFalse(Film("Film récent", "Réalisateur", 2000, 5).est_classique())

    def test_aller_retour_json(self) -> None:
        self.assertEqual(Film.from_json(self.film.to_json()), self.film)

    def test_tri_par_note(self) -> None:
        films = [Film("C", "R", 2000, 9), Film("A", "R", 2000, 3)]
        self.assertEqual([film.note for film in sorted(films)], [3.0, 9.0])

    def test_serialisation_des_favoris(self) -> None:
        texte = serialiser_favoris([self.film])
        self.assertEqual(charger_favoris(texte), [self.film])
        self.assertIsInstance(json.loads(texte), list)


if __name__ == "__main__":
    unittest.main()
