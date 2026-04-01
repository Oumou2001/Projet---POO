from point import Point
import math

class Point3D(Point):
    def __init__(self, x=0, y=0, z=0):
        super().__init__(x, y)
        self.__z = z

    def afficher(self):
        print(f"({self.get_x()}, {self.get_y()}, {self.__z})")

    def distance3D(self, p):
        return math.sqrt(
            (self.get_x() - p.get_x())**2 +
            (self.get_y() - p.get_y())**2 +
            (self.__z - p.__z)**2
        )