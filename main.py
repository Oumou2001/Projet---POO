from point import Point
from point_colore import PointColore
from point3d import Point3D

def main():
    # Point simple
    p1 = Point(2, 3)
    print("Point simple :")
    p1.afficher()

    p1.deplacer(1, 1)
    print("Après déplacement :")
    p1.afficher()

    # Point coloré
    pc = PointColore(4, 5, "rouge")
    print("\nPoint coloré :")
    pc.afficher()

    pc.changerCouleur("bleu")
    print("Après changement de couleur :")
    pc.afficher()

    # Point 3D
    p3d1 = Point3D(1, 2, 3)
    p3d2 = Point3D(4, 5, 6)

    print("\nPoint 3D :")
    p3d1.afficher()
    p3d2.afficher()

    # Distances
    print("\nDistance 2D :", p1.distance(pc))
    print("Distance 3D :", p3d1.distance3D(p3d2))


if __name__ == "__main__":
    main()