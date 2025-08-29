import tkinter as tk

PIECES = {
    "white": {"K": "♔", "Q": "♕", "R": "♖", "B": "♗", "N": "♘", "P": "♙"},
    "black": {"K": "♚", "Q": "♛", "R": "♜", "B": "♝", "N": "♞", "P": "♟"},
}

class ChessGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Simple Chess Game")

        self.squares = [[None for _ in range(8)] for _ in range(8)]
        self.board = [['' for _ in range(8)] for _ in range(8)]

        self.selected_piece = None
        self.selected_pos = None
        self.turn = "white"

        self.create_board_widgets()
        self.setup_pieces()
        self.draw_pieces()

    def create_board_widgets(self):
        for row in range(8):
            for col in range(8):
                color = 'white' if (row + col) % 2 == 0 else 'gray'
                square = tk.Label(self.master, text='', width=4, height=2, bg=color, font=('Arial', 24))
                square.grid(row=row, column=col)
                square.bind('<Button-1>', lambda event, r=row, c=col: self.square_clicked(r, c))
                self.squares[row][col] = square

    def setup_pieces(self):
        for i in range(8):
            self.board[1][i] = ("black", "P")
            self.board[6][i] = ("white", "P")
        
        order = ["R", "N", "B", "Q", "K", "B", "N", "R"]
        for i, piece_type in enumerate(order):
            self.board[0][i] = ("black", piece_type)
            self.board[7][i] = ("white", piece_type)

    def draw_pieces(self):
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece:
                    color, piece_type = piece
                    self.squares[row][col].config(text=PIECES[color][piece_type])
                else:
                    self.squares[row][col].config(text='')

    def square_clicked(self, row, col):
        if self.selected_piece:
            start_row, start_col = self.selected_pos
            
            self.board[row][col] = self.selected_piece
            self.board[start_row][start_col] = ''
            
            self.selected_piece = None
            self.selected_pos = None

            self.turn = "black" if self.turn == "white" else "white"
            
        else:
            piece = self.board[row][col]
            if piece and piece[0] == self.turn:
                self.selected_piece = piece
                self.selected_pos = (row, col)
        
        self.draw_pieces()

if __name__ == "__main__":
    root = tk.Tk()
    chess_game = ChessGame(root)
    root.mainloop()
