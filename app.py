import sys
from PySide2 import QtWidgets
from movie import Movie, get_movies


class CineClubApp(QtWidgets.QWidget):
    """Interface graphique (GUI) consommant la logique de movie.py."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ciné Club")
        self.resize(420, 500)

        self._build_ui()
        self._connect_signals()
        self.populate_movies()

    def _build_ui(self) -> None:
        layout = QtWidgets.QVBoxLayout(self)

        self.le_movie_title = QtWidgets.QLineEdit()
        self.le_movie_title.setPlaceholderText("Entrez le titre d'un film...")

        self.btn_add_movie = QtWidgets.QPushButton("Ajouter un film")
        self.btn_remove_movie = QtWidgets.QPushButton("Supprimer un film")

        self.lw_movies = QtWidgets.QListWidget()
        self.lw_movies.setSelectionMode(QtWidgets.QListWidget.ExtendedSelection)

        layout.addWidget(self.le_movie_title)
        layout.addWidget(self.btn_add_movie)
        layout.addWidget(self.lw_movies)
        layout.addWidget(self.btn_remove_movie)

    def _connect_signals(self) -> None:
        self.btn_add_movie.clicked.connect(self.add_movie)
        self.le_movie_title.returnPressed.connect(self.add_movie)
        self.btn_remove_movie.clicked.connect(self.remove_movie)

    def populate_movies(self) -> None:
        self.lw_movies.clear()
        for movie in get_movies():
            self.lw_movies.addItem(movie.title)

    def add_movie(self) -> None:
        print("On ajoute un film")

        titre_brut = self.le_movie_title.text().strip()
        if not titre_brut:
            return

        movie = Movie(titre_brut)
        if movie.add_to_movies():
            self.lw_movies.addItem(movie.title)

        self.le_movie_title.clear()

    def remove_movie(self) -> None:
        print("On supprime un film")

        elements_selectionnes = self.lw_movies.selectedItems()
        if not elements_selectionnes:
            return

        for item in elements_selectionnes:
            movie = Movie(item.text())
            movie.remove_from_movies()

            index_ligne = self.lw_movies.row(item)
            self.lw_movies.takeItem(index_ligne)


def main() -> None:
    app = QtWidgets.QApplication(sys.argv)
    fenetre = CineClubApp()
    fenetre.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()