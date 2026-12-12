# TP 6 — Dataclasses en Python

Ce TP utilise `@dataclass` pour créer des objets de données compacts, immuables et sérialisables. Il présente aussi les options `frozen=True`, `slots=True`, les comparaisons et les tests unitaires.

## Exercices

### Exercice 1 — Catalogue de livres

La classe `Livre` est immuable et utilise `slots`. Elle peut produire du JSON, être reconstruite depuis du JSON, créer une version promotionnelle et être triée par prix. La démonstration compare aussi son usage à un `namedtuple`.

### Exercice 2 — Catalogue de films

La classe `Film` valide ses champs, est immuable et sérialisable en JSON. Elle identifie les films classiques et se trie par note. Les tests sont placés séparément dans `tests_film.py`.


