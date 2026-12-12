from film import Film, charger_favoris, serialiser_favoris


if __name__ == "__main__":
    films = [
        Film("Le Voyage de Chihiro", "Hayao Miyazaki", 2001, 8.6),
        Film("Les Temps modernes", "Charlie Chaplin", 1936, 8.5),
        Film("Interstellar", "Christopher Nolan", 2014, 8.7),
    ]

    for film in sorted(films):
        print(f"{film.titre} — note {film.note:.1f}/10 — classique : {film.est_classique()}")

    texte_json = serialiser_favoris(films)
    print("Favoris JSON :", texte_json)
    print("Favoris rechargés :", charger_favoris(texte_json))
