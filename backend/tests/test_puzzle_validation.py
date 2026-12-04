import unittest

from puzzle_validation import FACE_ORDER, cube_facelets, validate_sudoku


class PuzzleValidationTest(unittest.TestCase):
    def test_round_trips_complete_cube(self):
        faces = {face: [color] * 9 for face, color in zip(FACE_ORDER, "WRGYOB")}
        self.assertEqual(cube_facelets(faces), "".join(face * 9 for face in FACE_ORDER))

    def test_rejects_bad_center_and_sticker_counts(self):
        faces = {face: [color] * 9 for face, color in zip(FACE_ORDER, "WRGYOB")}
        faces["U"][4] = "R"
        with self.assertRaisesRegex(ValueError, "Centers"):
            cube_facelets(faces)
        faces["U"][4] = "W"
        faces["U"][0] = "R"
        with self.assertRaisesRegex(ValueError, "nine stickers"):
            cube_facelets(faces)

    def test_checks_sudoku_shape_range_and_conflicts(self):
        board = [[0] * 9 for _ in range(9)]
        validate_sudoku(board)
        with self.assertRaisesRegex(ValueError, "nine rows"):
            validate_sudoku(board[:8])
        board[0][0] = 10
        with self.assertRaisesRegex(ValueError, "between"):
            validate_sudoku(board)
        board[0][0] = board[1][1] = 4
        with self.assertRaisesRegex(ValueError, "conflicting"):
            validate_sudoku(board)
