import json
import logging
from pathlib import Path

# Chemin absolu vers data/movies.json quel que soit le dossier d'exécution
DATA_PATH = Path(__file__).resolve().parent / "data" / "movies.json"


class Movie:
    """Représente un film du Ciné Club et gère sa persistance dans movies.json."""

    def __init__(self, title: str):
        # Nettoie les espaces et met une majuscule sur chaque mot
        self.title = title.strip().title()

    def __str__(self) -> str:
        # Affichage lisible lors d'un print(movie)
        return self.title

    def __repr__(self) -> str:
        # Affichage explicite dans une liste en console
        return f"Movie(title={self.title!r})"

    def _get_movies(self) -> list[str]:
        """Méthode privée : lit la liste des titres enregistrés dans movies.json."""
        if not DATA_PATH.exists():
            DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
            self._write_movies([])
            return []

        with DATA_PATH.open("r", encoding="utf-8") as fichier:
            contenu = fichier.read().strip()
            if not contenu:
                return []
            donnees = json.loads(contenu)
            return donnees if isinstance(donnees, list) else []

    def _write_movies(self, movies: list[str]) -> None:
        """Méthode privée : écrit la liste complète des titres dans movies.json."""
        DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        with DATA_PATH.open("w", encoding="utf-8") as fichier:
            json.dump(movies, fichier, indent=4, ensure_ascii=False)

    def add_to_movies(self) -> bool:
        """Ajoute le film au fichier JSON s'il n'est pas déjà présent."""
        movies = self._get_movies()
        if self.title not in movies:
            movies.append(self.title)
            self._write_movies(movies)
            return True
        logging.warning("Le film '%s' existe déjà dans movies.json.", self.title)
        return False

    def remove_from_movies(self) -> bool:
        """Supprime le film du fichier JSON s'il existe."""
        movies = self._get_movies()
        if self.title in movies:
            movies.remove(self.title)
            self._write_movies(movies)
            return True
        logging.warning("Le film '%s' est absent de movies.json.", self.title)
        return False


def get_movies() -> list[Movie]:
    """Retourne tous les films de movies.json sous forme d'instances Movie."""
    if not DATA_PATH.exists():
        return []

    with DATA_PATH.open("r", encoding="utf-8") as fichier:
        contenu = fichier.read().strip()
        if not contenu:
            return []
        titres = json.loads(contenu)

    return [Movie(titre) for titre in titres]


if __name__ == "__main__":
    movies = get_movies()
    print("Films chargés :", movies)