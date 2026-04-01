import math

class Point:
    def __init__(self, x=0, y=0):
        self.__x = x
        self.__y = y

    def __del__(self):
        print("Point supprimé")

    # Accesseurs
    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y

    # Mutateurs
    def set_x(self, x):
        self.__x = x

    def set_y(self, y):
        self.__y = y

    # Affichage
    def afficher(self):
        print(f"({self.__x}, {self.__y})")

    # Déplacement
    def deplacer(self, dx, dy):
        self.__x += dx
        self.__y += dy

    # Distance entre deux points
    def distance(self, p):
        return math.sqrt(
            (self.__x - p.get_x())**2 +
            (self.__y - p.get_y())**2
        )