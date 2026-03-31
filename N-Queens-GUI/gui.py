import tkinter as tk
from solver import solve_nqueens

class NQueensGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("N-Queens Solver")

        self.n = 8
        self.board = []
        self.buttons = []

        self.top_frame = tk.Frame(root)
        self.top_frame.pack()

        tk.Label(self.top_frame, text="Board Size:").pack(side=tk.LEFT)
        self.size_entry = tk.Entry(self.top_frame, width=5)
        self.size_entry.insert(0, "8")
        self.size_entry.pack(side=tk.LEFT)

        tk.Button(self.top_frame, text="Create Board", command=self.create_new_board).pack(side=tk.LEFT)
        tk.Button(self.top_frame, text="Solve", command=self.solve).pack(side=tk.LEFT)
        tk.Button(self.top_frame, text="Reset", command=self.reset_board).pack(side=tk.LEFT)

        self.board_frame = tk.Frame(root)
        self.board_frame.pack()

        self.create_new_board()

    def create_new_board(self):
        for widget in self.board_frame.winfo_children():
            widget.destroy()

        self.n = int(self.size_entry.get())
        self.board = [[0]*self.n for _ in range(self.n)]
        self.buttons = []

        for i in range(self.n):
            row_buttons = []
            for j in range(self.n):
                btn = tk.Button(self.board_frame, width=3, height=1)
                btn.grid(row=i, column=j)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

    def solve(self):
        if solve_nqueens(self.board, 0, self.n):
            for i in range(self.n):
                for j in range(self.n):
                    if self.board[i][j] == 1:
                        self.buttons[i][j].config(text="Q", bg="yellow")

    def reset_board(self):
        for i in range(self.n):
            for j in range(self.n):
                self.board[i][j] = 0
                self.buttons[i][j].config(text="", bg="SystemButtonFace")