"""Uji otomatis: python -m unittest -v (tanpa instalasi paket)."""
import json
from pathlib import Path
import unittest
from copy import deepcopy

from algorithms import (matrix_multiply, determinant_2x2, gauss_jordan,
                        matrix_rank, apply_transformation, polygon_area)
from objects import OBJECTS, get_object, rotation, scaling, reflection, shear

DATA = json.loads((Path(__file__).parent / "data" / "test_cases.json").read_text(encoding="utf-8"))


class GeoMatrixTests(unittest.TestCase):
    def assert_matrix_close(self, actual, expected):
        self.assertEqual(len(actual), len(expected))
        for a, e in zip(actual, expected):
            self.assertEqual(len(a), len(e))
            for v, w in zip(a, e):
                self.assertAlmostEqual(v, w, places=9)

    def test_dataset_transformations(self):
        for case in DATA["transformations"]:
            with self.subTest(id=case["id"]):
                P, T = get_object(case["object"]), case["T"]
                Q = apply_transformation(T, P)
                self.assert_matrix_close(Q, case["expected_P"])
                self.assertAlmostEqual(determinant_2x2(T), case["expected_det"])
                self.assertEqual(matrix_rank(T), case["expected_rank"])
                self.assertAlmostEqual(polygon_area(Q), case["expected_area"])
                self.assertAlmostEqual(polygon_area(Q), abs(determinant_2x2(T)) * polygon_area(P))

    def test_dataset_obe(self):
        for case in DATA["obe"]:
            with self.subTest(id=case["id"]):
                rref, _ = gauss_jordan(case["matrix"])
                self.assert_matrix_close(rref, case["expected_rref"])
                self.assertEqual(matrix_rank(case["matrix"]), case["expected_rank"])

    def test_rectangular_multiplication(self):
        self.assertEqual(matrix_multiply([[1,2,3],[4,5,6]], [[1,2],[3,4],[5,6]]), [[22,28],[49,64]])

    def test_rotation_factory(self):
        self.assert_matrix_close(rotation(90), [[0,-1],[1,0]])

    def test_scaling_factory(self):
        self.assertEqual(scaling(2,3), [[2,0],[0,3]])

    def test_reflection_factory(self):
        expected = {"x":[[1,0],[0,-1]],"y":[[-1,0],[0,1]],"origin":[[-1,0],[0,-1]],"y=x":[[0,1],[1,0]],"y=-x":[[0,-1],[-1,0]]}
        for axis, matrix in expected.items():
            with self.subTest(axis=axis):
                self.assertEqual(reflection(axis), matrix)

    def test_shear_factory(self):
        self.assertEqual(shear(kx=1), [[1,1],[0,1]])
        self.assertEqual(shear(ky=2), [[1,0],[2,1]])

    def test_input_unchanged(self):
        A = [[1,2],[2,4]]
        original = deepcopy(A)
        rref, steps = gauss_jordan(A)
        self.assertEqual(A, original)
        self.assertTrue(steps)
        last = deepcopy(steps[-1][1])
        rref[0][0] = 999
        self.assertEqual(steps[-1][1], last)

    def test_object_copy(self):
        P = get_object("Huruf L")
        P[0][0] = 999
        self.assertEqual(OBJECTS["Huruf L"][0][0], 0)

    def test_row_swap_logged(self):
        _, steps = gauss_jordan([[0,1],[1,2]])
        self.assertIn("<->", steps[0][0])

    def test_noncommutative(self):
        A, B = scaling(2,1), shear(kx=1)
        self.assertNotEqual(matrix_multiply(A,B), matrix_multiply(B,A))

    def test_bad_dimensions(self):
        with self.assertRaises(ValueError):
            matrix_multiply([[1,2]], [[1,2]])
        with self.assertRaises(ValueError):
            determinant_2x2([[1,2,3],[4,5,6]])
        with self.assertRaises(ValueError):
            apply_transformation([[1,0],[0,1]], [[1,2]])

    def test_invalid_matrix(self):
        for A in [[], [[]], [[1,2],[3]], [[float("inf")]], [["a"]], [[True]]]:
            with self.subTest(A=A):
                with self.assertRaises(ValueError):
                    gauss_jordan(A)

    def test_invalid_object_and_reflection(self):
        with self.assertRaises(ValueError):
            get_object("Tidak ada")
        with self.assertRaises(ValueError):
            reflection("z")

    def test_invalid_area(self):
        with self.assertRaises(ValueError):
            polygon_area([[0,1],[0,1]])

    def test_tolerance(self):
        self.assertEqual(matrix_rank([[1,0],[0,1e-12]]), 1)
        with self.assertRaises(ValueError):
            gauss_jordan([[1]], eps=0)

    def test_all_objects_have_positive_area(self):
        for name in OBJECTS:
            with self.subTest(name=name):
                self.assertGreater(polygon_area(get_object(name)), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
