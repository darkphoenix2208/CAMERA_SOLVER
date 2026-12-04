"""Validate puzzle inputs before handing them to the solving algorithms."""
from collections import Counter

FACE_ORDER = "URFDLB"
STICKER_COLORS = set("WYROGB")


def cube_facelets(faces):
    """Map camera colors to solver faces using the six distinct centers."""
    for face in FACE_ORDER:
        if face not in faces:
            raise ValueError(f"Missing face {face}")
        if len(faces[face]) != 9:
            raise ValueError(f"Face {face} must have 9 stickers")
    if set(faces) != set(FACE_ORDER):
        raise ValueError("Use only the six cube face labels")
    centers = {faces[face][4]: face for face in FACE_ORDER}
    if set(centers) != STICKER_COLORS:
        raise ValueError("Centers must contain each sticker color exactly once")
    stickers = [sticker for face in FACE_ORDER for sticker in faces[face]]
    counts = Counter(stickers)
    if set(counts) != STICKER_COLORS or any(count != 9 for count in counts.values()):
        raise ValueError("The cube must contain exactly nine stickers of each color")
    return "".join(centers[sticker] for sticker in stickers)


def validate_sudoku(board):
    if len(board) != 9 or any(len(row) != 9 for row in board):
        raise ValueError("Sudoku requires nine rows of nine cells")
    if any(not 0 <= value <= 9 for row in board for value in row):
        raise ValueError("Sudoku cells must be between 0 and 9")
    columns = zip(*board)
    boxes = (
        [board[i][j] for i in range(row, row + 3) for j in range(col, col + 3)]
        for row in range(0, 9, 3) for col in range(0, 9, 3)
    )
    for group in (*board, *columns, *boxes):
        filled = [value for value in group if value]
        if len(set(filled)) != len(filled):
            raise ValueError("Sudoku contains conflicting clues")
