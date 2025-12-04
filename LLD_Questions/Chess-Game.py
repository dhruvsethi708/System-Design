
from abc import ABC, abstractmethod


class Player:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        
class Piece(ABC):
    def __init__(self, color):
        self.color = color
        self.alive = True
        
    @abstractmethod
    def can_move(self, start, end):
        pass
    
    def __str__(self):
        return f"{self.__class__.__name__[0]}({self.color[0].upper()})"
        
class King(Piece):
    def can_move(self, start, end):
        row_diff = abs(start[0] - end[0])
        col_diff = abs(start[1] - end[1])
        return max(row_diff, col_diff) == 1
        
class Queen(Piece):
    def can_move(self, start, end):
        return (
            start[0] == end[0] or
            start[1] == end[1] or
            abs(start[0] - end[0]) == abs(start[1] - end[1])
        )

class Rook(Piece):
    def can_move(self, start, end):
        return start[0] == end[0] or start[1] == end[1]

class Bishop(Piece):
    def can_move(self, start, end):
        return abs(start[0] - end[0]) == abs(start[1] - end[1])
        
    
class Knight(Piece):
    def can_move(self, start, end):
        row_diff = abs(start[0] - end[0])
        col_diff = abs(start[1] - end[1])
        return (row_diff, col_diff) in [(2, 1), (1, 2)]
        

class Pawn(Piece):
    def can_move(self, start, end):
        direction = 1 if self.color == "white" else -1
        return start[1] == end[1] and (end[0] - start[0]) == direction
        

class Cell:
    def __init__(self, x, y, piece=None):
        self.x = x
        self.y = y
        self.piece = piece
    
    def is_empty(self):
        return self.piece == None
        
    def __str__(self):
        return str(self.piece) if self.piece else "____"
        
class Board:
    def __init__(self):
        self.cells = [[Cell(i, j) for j in range(8)] for i in range(8)]
        
        self.initialize_pieces()
        
    def initialize_pieces(self):
        for j in range(8):
            self.cells[1][j].piece = Pawn("black")
            self.cells[6][j].piece = Pawn("white")
            
        self.cells[0][4].piece = King("black")
        self.cells[7][4].piece = King("white")
        self.cells[0][3].piece = Queen("black")
        self.cells[7][3].piece = Queen("white")
        
        self.cells[7][0].piece = Rook("black")
        self.cells[7][7].piece = Rook("black")
        self.cells[0][0].piece = Rook("white")
        self.cells[0][7].piece = Rook("white")
        
        self.cells[7][1].piece = Knight("black")
        self.cells[7][6].piece = Knight("black")
        self.cells[0][1].piece = Knight("white")
        self.cells[0][6].piece = Knight("white")
        
        self.cells[7][2].piece = Bishop("black")
        self.cells[7][5].piece = Bishop("black")
        self.cells[0][2].piece = Bishop("white")
        self.cells[0][5].piece = Bishop("white")
        
        
    def get_piece(self, x, y):
        return self.cells[x][y].piece
        
    def move_piece(self, start, end):
        sx, sy = start
        ex, ey = end
        piece = self.get_piece(sx, sy)
        
        if piece and piece.can_move(start, end):
            print(f"✅ Moving {piece} from {start} → {end}")
            self.cells[ex][ey].piece = piece 
            self.cells[sx][sy].piece = None
        else:
            print("❌ Invalid move")
            
    def display(self):
        print("\n   ♜ CHESS BOARD ♜")
        
        for row in self.cells:
            print(" ".join(str(c) for c in row))
        
        print()
        
class ChessGame:
    def __init__(self):
        self.board = Board()
        self.players = [
            Player("Player A", "white"),    
            Player("Player B", "black")
        ]
        
        self.turn = 0

    def start_game(self):
        print("♟️  Chess Game Started ♟️")
        self.board.display()
        
    def play_turn(self, start, end):
        player = self.players[self.turn]
        print(f"\n🎯 {player.name}'s ({player.color}) turn")

        start_piece = self.board.get_piece(*start)
        if not start_piece or start_piece.color != player.color:
            print("❌ Invalid piece selection")
            return

        self.board.move_piece(start, end)
        self.turn = 1 - self.turn  # switch turn
        self.board.display()
        
if __name__ == "__main__":
    game = ChessGame()
    game.start_game()

    # Example moves
    game.play_turn((6, 4), (5, 4))  # White pawn
    game.play_turn((1, 4), (2, 4))  # Black pawn
    game.play_turn((7, 3), (3, 7))  # Invalid Queen move
    
        