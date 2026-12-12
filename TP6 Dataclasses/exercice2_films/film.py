from __future__ import annotations

from dataclasses import asdict, dataclass
from functools import total_ordering
import json


@total_ordering
@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self) -> None:
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")
        if not isinstance(self.realisateur, str) or not self.realisateur.strip():
            raise ValueError("Le réalisateur doit être une chaîne non vide.")
        if not isinstance(self.annee, int) or isinstance(self.annee, bool) or self.annee <= 0:
            raise ValueError("L’année doit être un entier positif.")
        if not isinstance(self.note, (int, float)) or isinstance(self.note, bool):
            raise TypeError("La note doit être un nombre compris entre 0 et 10.")
        if not 0 <= self.note <= 10:
            raise ValueError("La note doit être comprise entre 0 et 10.")
        object.__setattr__(self, "note", float(self.note))

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, texte: str) -> Film:
        donnees = json.loads(texte)
        if not isinstance(donnees, dict):
            raise ValueError("Le JSON doit contenir un objet représentant un film.")
        try:
            return cls(
                titre=donnees["titre"],
                realisateur=donnees["realisateur"],
                annee=donnees["annee"],
                note=donnees["note"],
            )
        except KeyError as erreur:
            raise ValueError(f"Champ manquant dans le JSON : {erreur.args[0]}") from erreur

    def est_classique(self) -> bool:
        return self.annee < 2000

    def __lt__(self, autre: object) -> bool:
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note


def serialiser_favoris(films: list[Film]) -> str:
    """Sérialise une liste de films en tableau JSON."""
    return json.dumps([asdict(film) for film in films], ensure_ascii=False)


def charger_favoris(texte: str) -> list[Film]:
    donnees = json.loads(texte)
    if not isinstance(donnees, list):
        raise ValueError("Le JSON des favoris doit être une liste.")
    return [Film.from_json(json.dumps(entree, ensure_ascii=False)) for entree in donnees]
