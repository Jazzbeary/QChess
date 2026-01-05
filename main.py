import pygame as p
import ChessEngine
import math


# Note: Squares are named after the following pattern: The first number is for the x axis beginning with 1; the second number is for the y axis beginning with 1 at the top; i.g. the square at the top left corner is (1,1).
WIDTH = HEIGHT = 512
DIMENSION = 8
SQUARE_SIZE = WIDTH / DIMENSION
MAX_FPS = 15
IMAGES = {}
pickedSquare = ()
pickedSquareX = 9
pickedSquareY = 9

def loadImages():
    pieces = ["bB", "bK", "bN", "bP", "bQ", "bR", "wB", "wK", "wN", "wP", "wQ", "wR"]
    for piece in pieces:
        IMAGES[piece] = p.transform.scale(p.image.load("Images/drive-download-20260103T225221Z-3-001/" + piece + ".png"), (SQUARE_SIZE, SQUARE_SIZE))

        # Note: We can access an image by saying "IMAGES["wP"]"

def main():
    global pickedSquareX, pickedSquareY
    p.init()
    screen = p.display.set_mode((WIDTH, HEIGHT))
    clock = p.time.Clock()
    screen.fill((255,255,255))
    gameState = ChessEngine.GameState()
    loadImages()
    running = True
    while running:
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
            elif e.type == p.MOUSEBUTTONDOWN:
                x, y = e.pos
                # convert to 0-based row, col indices
                #col = math.ceil(y / SQUARE_SIZE)
                #row = math.ceil(x / SQUARE_SIZE)
                col = int(x // SQUARE_SIZE)
                row = int(y // SQUARE_SIZE)
                # avoid appending the same square twice in a row

                if e.button == 1:
                    pickedSquareX = row
                    pickedSquareY = col
                elif e.button == 3 and pickedSquareX == row and pickedSquareY == col:
                    pickedSquareX = 9
                    pickedSquareY = 9
                print(pickedSquareX, pickedSquareY)

        drawGameState(screen, gameState)
        clock.tick(MAX_FPS)
        p.display.flip()


def drawGameState(screen, gameState):
    drawBoard(screen)
    markSquares(screen, pickedSquareX, pickedSquareY)
    drawPieces(screen, gameState.board)

def drawBoard(screen):
    colors = [(255,255,255), (119, 149, 86)]
    for row in range(DIMENSION):
        for column in range(DIMENSION):
            color = colors[((row+column)%2)]
            p.draw.rect(screen, color, p.Rect(column * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def drawPieces(screen, board):
    for row in range(DIMENSION):
        for column in range(DIMENSION):
            piece = board[row][column]
            if piece != "--":
                screen.blit(IMAGES[piece], p.Rect(column * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def markSquares(screen, x, y):
    if x != 9:
        print("drawing at:", x, y)
        p.draw.rect(screen, (235, 125, 106), p.Rect(y * SQUARE_SIZE, x* SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))


def unmarkSquare(square):
    print("unmark square ", square)

print("test1")
main()
print("test2")