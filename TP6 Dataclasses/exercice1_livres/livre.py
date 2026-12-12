from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import total_ordering
import json


@total_ordering
@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def __post_init__(self) -> None:
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")
        if not isinstance(self.auteur, str) or not self.auteur.strip():
            raise ValueError("L’auteur doit être une chaîne non vide.")
        if not isinstance(self.annee, int) or isinstance(self.annee, bool) or self.annee <= 0:
            raise ValueError("L’année doit être un entier positif.")
        if not isinstance(self.prix, (int, float)) or isinstance(self.prix, bool):
            raise TypeError("Le prix doit être un nombre.")
        if self.prix < 0:
            raise ValueError("Le prix ne peut pas être négatif.")
        object.__setattr__(self, "prix", float(self.prix))

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, texte: str) -> Livre:
        donnees = json.loads(texte)
        if not isinstance(donnees, dict):
            raise ValueError("Le JSON doit contenir un objet représentant un livre.")
        try:
            return cls(
                titre=donnees["titre"],
                auteur=donnees["auteur"],
                annee=donnees["annee"],
                prix=donnees["prix"],
            )
        except KeyError as erreur:
            raise ValueError(f"Champ manquant dans le JSON : {erreur.args[0]}") from erreur

    def promo(self, prix_reduit: float) -> Livre:
        if not isinstance(prix_reduit, (int, float)) or isinstance(prix_reduit, bool):
            raise TypeError("Le prix réduit doit être un nombre.")
        if prix_reduit < 0 or prix_reduit > self.prix:
            raise ValueError("Le prix réduit doit être compris entre zéro et le prix actuel.")
        return replace(self, prix=float(prix_reduit))

    def __lt__(self, autre: object) -> bool:
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix < autre.prix
