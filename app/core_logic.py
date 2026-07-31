# app/core_logic.py
import random
import time
from app.config_manager import ConfigManager

class MinesweeperEngine:
    def __init__(self, difficulty="easy", shape="default"):
        config = ConfigManager.load_config()

        settings = {
            "easy": {"rows": 10, "cols": 10, "mines_count": 12},
            "medium": {"rows": 14, "cols": 14, "mines_count": 30},
            "hard": {"rows": 18, "cols": 18, "mines_count": 60},
            "custom": {
                "rows": config.get("height", 10), 
                "cols": config.get("width", 10), 
                "mines_count": config.get("mines", 10)
            }
        }
        cfg = settings.get(difficulty, settings["easy"])

        self.first_move = True
        
        self.rows = cfg["rows"]
        self.cols = cfg["cols"]
        self.mines_count = cfg["mines_count"]
        self.shape = shape
        self.difficulty = difficulty
        
        self.board = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.state = [['hidden' for _ in range(self.cols)] for _ in range(self.rows)]
        self.game_over = False
        self.won = False

        self.start_time = None
        self.total_time = 0

        self._apply_shape_mask()

    def generate_random_board(self):
        mines_placed = 0
        while mines_placed < self.mines_count:
            r = random.randint(0, self.rows - 1)
            c = random.randint(0, self.cols - 1)
            if self.board[r][c] != -1:
                self.board[r][c] = -1
                mines_placed += 1
        self._calculate_numbers()

    def generate_board(self, start_r: int, start_c: int):
        """Losuje miny tylko na aktywnych polach (wewnątrz kształtu)"""
        active_cells = [
            (r, c) for r in range(self.rows) for c in range(self.cols) 
            if self.board[r][c] != -2 and (r, c) != (start_r, start_c)
        ]
        actual_mines = min(self.mines_count, len(active_cells) - 1)
        mine_positions = random.sample(active_cells, actual_mines)
        
        for r, c in mine_positions:
            self.board[r][c] = -1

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
                if self.board[r][c] == -1 or self.board[r][c] == -2:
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

        if self.first_move:
            self.first_move = False
            self.generate_board(r, c)
            self.start_time = time.time()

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
        if self.state[r][c] != 'hidden' or self.board[r][c] == -1 or self.board[r][c] == -2:
            return

        self.state[r][c] = 'revealed'

        if self.board[r][c] == 0:
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    self._flood_fill(r + dr, c + dc)

    def _check_win_condition(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] != -1 and self.board[r][c] != -2:
                    if self.state[r][c] != 'revealed':
                        return
                    
        self.won = True
        if self.start_time:
            self.total_time = int(time.time() - self.start_time)

    def _apply_shape_mask(self):
        center_r = self.rows / 2 - 0.5
        center_c = self.cols / 2 - 0.5

        for r in range(self.rows):
            for c in range(self.cols):
                if self.shape == "circle":
                    if ((c - center_c)**2 / (center_c**2)) + ((r - center_r)**2 / (center_r**2)) > 1.0:
                        self.board[r][c] = -2
                        self.state[r][c] = 'disabled'

                elif self.shape == "cross":
                    mid_r = self.rows // 3
                    mid_c = self.cols // 3
                    if not (mid_r <= r < self.rows - mid_r or mid_c <= c < self.cols - mid_c):
                        self.board[r][c] = -2
                        self.state[r][c] = 'disabled'

    def confirm_custom_shape_and_start(self, masked_board: list[list[int]]):
        self.board = [row[:] for row in masked_board]
        
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] == -2:
                    self.state[r][c] = 'disabled'
                else:
                    self.state[r][c] = 'hidden'
                    