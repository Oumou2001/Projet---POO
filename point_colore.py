from point import Point

class PointColore(Point):
    def __init__(self, x=0, y=0, couleur="noir"):
        super().__init__(x, y)
        self.__couleur = couleur

    def afficher(self):
        print(f"({self.get_x()}, {self.get_y()}) - {self.__couleur}")

    def changerCouleur(self, couleur):
        self.__couleur = couleur