# app/core_logic.py
import random

class MinesweeperEngine:
    def __init__(self, rows: int = 10, cols: int = 10, mines_count: int = 10):
        self.rows = rows
        self.cols = cols
        self.mines_count = mines_count
        
        self.board = [[0 for _ in range(cols)] for _ in range(rows)]
        self.state = [['hidden' for _ in range(cols)] for _ in range(rows)]
        self.game_over = False
        self.won = False

        self.generate_random_board()

    def generate_random_board(self):
        mines_placed = 0
        while mines_placed < self.mines_count:
            r = random.randint(0, self.rows - 1)
            c = random.randint(0, self.cols - 1)
            if self.board[r][c] != -1:
                self.board[r][c] = -1
                mines_placed += 1
        self._calculate_numbers()

    def load_custom_board(self, custom_matrix: list[list[int]]):
        self.rows = len(custom_matrix)
        self.cols = len(custom_matrix[0])
        self.board = [row[:] for row in custom_matrix]
        self.state = [['hidden' for _ in range(self.cols)] for _ in range(self.rows)]
        self.mines_count = sum(row.count(-1) for row in self.board)
        self.game_over = False
        self.won = False
        self._calculate_numbers()

    def _calculate_numbers(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] == -1:
                    continue
                
                count = 0
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < self.rows and 0 <= nc < self.cols:
                            if self.board[nr][nc] == -1:
                                count += 1
                self.board[r][c] = count

    def reveal_cell(self, r: int, c: int) -> bool:
        if self.game_over or self.won or self.state[r][c] != 'hidden':
            return True

        if self.board[r][c] == -1:
            self.state[r][c] = 'revealed'
            self.game_over = True
            return False

        self._flood_fill(r, c)
        self._check_win_condition()
        return True

    def toggle_flag(self, r: int, c: int):
        if self.state[r][c] == 'hidden':
            self.state[r][c] = 'flagged'
        elif self.state[r][c] == 'flagged':
            self.state[r][c] = 'hidden'

    def _flood_fill(self, r: int, c: int):
        if not (0 <= r < self.rows and 0 <= c < self.cols):
            return
        if self.state[r][c] != 'hidden' or self.board[r][c] == -1:
            return

        self.state[r][c] = 'revealed'

        if self.board[r][c] == 0:
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    self._flood_fill(r + dr, c + dc)

    def _check_win_condition(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] != -1 and self.state[r][c] != 'revealed':
                    return
        self.won = True