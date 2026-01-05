#responsible for storing information, checking if a move is valid and logging the game

# Note: Squares are named after the following pattern: The first number is for the x axis beginning with 1; the second number is for the y axis beginning with 1 at the top; i.g. the square at the top left corner is (1,1).

class GameState():
    def __init__(self):
        self.board = [
            ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],
            ["bP", "bP", "bP", "bP", "bP", "bP", "bP", "bP"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["wP", "wP", "wP", "wP", "wP", "wP", "wP", "wP"],
            ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"]
        ]
        self.whiteToMove = True
        self.moveLog = []
        self.castleWhiteShortPossible = True
        self.castleWhiteLongPossible = True
        self.castleBlackShortPossible = True
        self.castleBlackLongPossible = True
        
