"""Struktur data utama: dictionary nama -> matriks koordinat 2 x n."""
from copy import deepcopy
from math import cos, sin, radians

OBJECTS = {
    "Segitiga": [[0, 4, 2], [0, 0, 3]],
    "Persegi": [[0, 3, 3, 0], [0, 0, 3, 3]],
    "Persegi panjang": [[0, 4, 4, 0], [0, 0, 2, 2]],
    "Huruf L": [[0, 4, 4, 1, 1, 0], [0, 0, 1, 1, 5, 5]],
    "Huruf F": [[0, 1, 1, 3, 3, 1, 1, 4, 4, 0],
                [0, 0, 2, 2, 3, 3, 4, 4, 5, 5]],
}


def get_object(name):
    """Salinan independen agar data asli tidak berubah saat diproses."""
    if name not in OBJECTS:
        raise ValueError(f"Objek tidak dikenal: {name}")
    return deepcopy(OBJECTS[name])


def rotation(angle_deg):
    theta = radians(angle_deg)
    c, s = cos(theta), sin(theta)
    return [[c, -s], [s, c]]


def scaling(sx, sy):
    return [[sx, 0], [0, sy]]


def reflection(axis):
    matrices = {
        "x": [[1, 0], [0, -1]],
        "y": [[-1, 0], [0, 1]],
        "origin": [[-1, 0], [0, -1]],
        "y=x": [[0, 1], [1, 0]],
        "y=-x": [[0, -1], [-1, 0]],
    }
    if axis not in matrices:
        raise ValueError("Pilihan refleksi: x, y, origin, y=x, y=-x.")
    return matrices[axis]


def shear(kx=0, ky=0):
    """Matriks shear. Gunakan satu faktor nonnol untuk shear satu sumbu."""
    return [[1, kx], [ky, 1]]
