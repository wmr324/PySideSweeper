# tests/test_core_logic.py
#
# Full unit-test suite for MinesweeperEngine (app/core_logic.py).
# Run with:  pytest tests/test_core_logic.py -v
# Coverage:  pytest --cov=app --cov-report=term-missing

import time
import pytest
from pydantic import ValidationError
from app.core_logic import MinesweeperEngine
from app.database import GameResultSchema


# ─────────────────────────────────────────────────────────────
# Helpers / shared fixtures
# ─────────────────────────────────────────────────────────────

def make_engine(difficulty="easy", shape="default"):
    """Return a fresh engine with the given settings."""
    return MinesweeperEngine(difficulty=difficulty, shape=shape)


def count_mines(engine):
    """Return the number of -1 cells on the board."""
    return sum(engine.board[r][c] == -1
               for r in range(engine.rows)
               for c in range(engine.cols))


def count_disabled(engine):
    """Return the number of -2 / 'disabled' cells."""
    return sum(engine.board[r][c] == -2
               for r in range(engine.rows)
               for c in range(engine.cols))


def active_cell_count(engine):
    """Return the number of cells that are neither disabled nor mines."""
    return sum(1 for r in range(engine.rows)
               for c in range(engine.cols)
               if engine.board[r][c] != -2)


def do_first_click(engine, r=0, c=0):
    """Trigger mine generation by performing a first reveal."""
    engine.reveal_cell(r, c)


def reveal_all_safe(engine):
    """Manually set every non-mine, non-disabled cell to 'revealed'."""
    for r in range(engine.rows):
        for c in range(engine.cols):
            if engine.board[r][c] not in (-1, -2):
                engine.state[r][c] = 'revealed'
    engine._check_win_condition()


# ─────────────────────────────────────────────────────────────
# 1. Initialisation
# ─────────────────────────────────────────────────────────────

class TestInitialisation:

    def test_easy_dimensions(self):
        e = make_engine("easy")
        assert e.rows == 10
        assert e.cols == 10

    def test_medium_dimensions(self):
        e = make_engine("medium")
        assert e.rows == 14
        assert e.cols == 14

    def test_hard_dimensions(self):
        e = make_engine("hard")
        assert e.rows == 18
        assert e.cols == 18

    def test_easy_mine_count_setting(self):
        e = make_engine("easy")
        assert e.mines_count == 12

    def test_medium_mine_count_setting(self):
        e = make_engine("medium")
        assert e.mines_count == 30

    def test_hard_mine_count_setting(self):
        e = make_engine("hard")
        assert e.mines_count == 60

    def test_board_size_matches_dimensions(self):
        e = make_engine("easy")
        assert len(e.board) == e.rows
        assert all(len(row) == e.cols for row in e.board)

    def test_state_size_matches_dimensions(self):
        e = make_engine("easy")
        assert len(e.state) == e.rows
        assert all(len(row) == e.cols for row in e.state)

    def test_all_cells_hidden_at_start(self):
        e = make_engine("easy", shape="default")
        for r in range(e.rows):
            for c in range(e.cols):
                assert e.state[r][c] == 'hidden'

    def test_no_mines_before_first_click(self):
        e = make_engine("easy")
        assert count_mines(e) == 0

    def test_first_move_flag_is_true(self):
        e = make_engine("easy")
        assert e.first_move is True

    def test_game_not_over_at_start(self):
        e = make_engine("easy")
        assert e.game_over is False

    def test_game_not_won_at_start(self):
        e = make_engine("easy")
        assert e.won is False

    def test_difficulty_attribute_stored(self):
        """The engine stores the difficulty string for use by the controller."""
        for diff in ("easy", "medium", "hard"):
            e = make_engine(diff)
            assert e.difficulty == diff

    def test_unknown_difficulty_falls_back_to_easy(self):
        e = MinesweeperEngine(difficulty="impossible")
        assert e.rows == 10 and e.cols == 10 and e.mines_count == 12

    def test_start_time_is_none_before_first_click(self):
        e = make_engine("easy")
        assert e.start_time is None

    def test_total_time_is_zero_before_win(self):
        e = make_engine("easy")
        assert e.total_time == 0


# ─────────────────────────────────────────────────────────────
# 2. Mine generation — generate_board
# ─────────────────────────────────────────────────────────────

class TestGenerateBoard:

    def test_correct_mine_count_after_generation(self):
        e = make_engine("easy")
        e.generate_board(0, 0)
        assert count_mines(e) == e.mines_count

    def test_start_cell_never_mined(self):
        for start in [(0, 0), (5, 5), (9, 9)]:
            e = make_engine("easy")
            e.generate_board(*start)
            assert e.board[start[0]][start[1]] != -1

    def test_mines_inside_grid_bounds(self):
        e = make_engine("medium")
        e.generate_board(0, 0)
        for r in range(e.rows):
            for c in range(e.cols):
                if e.board[r][c] == -1:
                    assert 0 <= r < e.rows
                    assert 0 <= c < e.cols

    def test_numbers_calculated_after_generation(self):
        """After generation every non-mine, non-disabled cell must be 0–8."""
        e = make_engine("easy")
        e.generate_board(0, 0)
        for r in range(e.rows):
            for c in range(e.cols):
                v = e.board[r][c]
                if v not in (-1, -2):
                    assert 0 <= v <= 8

    def test_numbered_cell_matches_adjacent_mine_count(self):
        e = make_engine("easy")
        e.generate_board(0, 0)
        for r in range(e.rows):
            for c in range(e.cols):
                if e.board[r][c] in (-1, -2):
                    continue
                expected = 0
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < e.rows and 0 <= nc < e.cols:
                            if e.board[nr][nc] == -1:
                                expected += 1
                assert e.board[r][c] == expected

    def test_first_move_flag_cleared_after_reveal(self):
        e = make_engine("easy")
        e.reveal_cell(0, 0)
        assert e.first_move is False

    def test_generate_board_does_not_exceed_active_cells(self):
        """mines_count must be capped when the board is too small."""
        e = make_engine("easy")
        # Disable almost all cells manually to force capping
        for r in range(e.rows):
            for c in range(e.cols):
                if (r, c) != (0, 0) and (r, c) != (0, 1):
                    e.board[r][c] = -2
        # Only 1 active cell other than start → at most 0 mines can be placed
        e.generate_board(0, 0)
        assert count_mines(e) == 0


# ─────────────────────────────────────────────────────────────
# 3. load_custom_board
# ─────────────────────────────────────────────────────────────

class TestLoadCustomBoard:

    def _simple_board(self):
        return [
            [-1,  0,  0],
            [ 0,  0,  0],
            [ 0,  0, -1],
        ]

    def test_rows_and_cols_updated(self):
        e = make_engine("easy")
        e.load_custom_board(self._simple_board())
        assert e.rows == 3 and e.cols == 3

    def test_mine_count_inferred(self):
        e = make_engine("easy")
        e.load_custom_board(self._simple_board())
        assert e.mines_count == 2

    def test_numbers_recalculated(self):
        e = make_engine("easy")
        e.load_custom_board(self._simple_board())
        # Cell (0,1) is adjacent to the mine at (0,0) only → should be 1
        assert e.board[0][1] == 1

    def test_state_reset_to_hidden(self):
        e = make_engine("easy")
        e.reveal_cell(0, 0)   # partially play the default game
        e.load_custom_board(self._simple_board())
        for r in range(e.rows):
            for c in range(e.cols):
                assert e.state[r][c] == 'hidden'

    def test_game_flags_reset(self):
        e = make_engine("easy")
        e.game_over = True
        e.won = True
        e.load_custom_board(self._simple_board())
        assert e.game_over is False
        assert e.won is False


# ─────────────────────────────────────────────────────────────
# 4. reveal_cell & flood fill
# ─────────────────────────────────────────────────────────────

class TestRevealCell:

    def test_revealing_mine_returns_false(self):
        e = make_engine("easy")
        e.generate_board(9, 9)
        for r in range(e.rows):
            for c in range(e.cols):
                if e.board[r][c] == -1:
                    e.state[r][c] = 'hidden'
                    result = e.reveal_cell(r, c)
                    assert result is False
                    return
        pytest.skip("No mine found — extremely unlikely but not a bug")

    def test_revealing_mine_sets_game_over(self):
        e = make_engine("easy")
        e.generate_board(9, 9)
        for r in range(e.rows):
            for c in range(e.cols):
                if e.board[r][c] == -1:
                    e.state[r][c] = 'hidden'
                    e.reveal_cell(r, c)
                    assert e.game_over is True
                    return

    def test_revealing_safe_cell_returns_true(self):
        e = make_engine("easy")
        e.generate_board(0, 0)
        # (0, 0) was explicitly excluded from mines
        result = e.reveal_cell(0, 0)
        assert result is True

    def test_revealed_cell_state_is_revealed(self):
        e = make_engine("easy")
        e.generate_board(5, 5)
        e.state[5][5] = 'hidden'
        e.board[5][5] = 3       # force a numbered cell (no flood fill)
        e.reveal_cell(5, 5)
        assert e.state[5][5] == 'revealed'

    def test_cannot_reveal_already_revealed_cell(self):
        e = make_engine("easy")
        e.generate_board(0, 0)
        e.state[0][0] = 'hidden'
        e.board[0][0] = 3
        e.reveal_cell(0, 0)
        result = e.reveal_cell(0, 0)   # click again — must be a no-op
        assert result is True
        assert e.state[0][0] == 'revealed'

    def test_cannot_reveal_flagged_cell(self):
        e = make_engine("easy")
        e.generate_board(0, 0)
        e.state[3][3] = 'flagged'
        e.reveal_cell(3, 3)
        assert e.state[3][3] == 'flagged'   # state unchanged

    def test_reveal_after_game_over_is_no_op(self):
        e = make_engine("easy")
        e.generate_board(0, 0)
        e.game_over = True
        result = e.reveal_cell(0, 0)
        assert result is True

    def test_reveal_after_win_is_no_op(self):
        e = make_engine("easy")
        e.generate_board(0, 0)
        e.won = True
        result = e.reveal_cell(0, 0)
        assert result is True

    def test_flood_fill_expands_from_zero_cell(self):
        """A 0-valued cell should auto-reveal all connected zero/numbered cells."""
        e = make_engine("easy")
        board = [
            [0, 0, 0, -1],
            [0, 0, 0, -1],
            [0, 0, 0,  0],
            [0, 0, 0,  0],
        ]
        e.load_custom_board(board)
        e.first_move = False
        e.reveal_cell(3, 0)     # click bottom-left zero
        assert e.state[3][0] == 'revealed'
        assert e.state[2][0] == 'revealed'
        assert e.state[0][0] == 'revealed'

    def test_flood_fill_stops_at_numbered_cells(self):
        """Flood fill must not spill through mine cells."""
        e = make_engine("easy")
        board = [
            [0, 0, -1],
            [0, 0, -1],
            [0, 0,  0],
        ]
        e.load_custom_board(board)
        e.first_move = False
        e.reveal_cell(2, 0)
        # Mine cells must never be auto-revealed by flood fill
        assert e.state[0][2] == 'hidden'
        assert e.state[1][2] == 'hidden'

    def test_first_click_triggers_mine_generation(self):
        e = make_engine("easy")
        assert count_mines(e) == 0
        e.reveal_cell(5, 5)
        assert count_mines(e) == e.mines_count


# ─────────────────────────────────────────────────────────────
# 5. Flag toggling
# ─────────────────────────────────────────────────────────────

class TestToggleFlag:

    def test_hidden_becomes_flagged(self):
        e = make_engine("easy")
        e.toggle_flag(0, 0)
        assert e.state[0][0] == 'flagged'

    def test_flagged_becomes_hidden(self):
        e = make_engine("easy")
        e.state[0][0] = 'flagged'
        e.toggle_flag(0, 0)
        assert e.state[0][0] == 'hidden'

    def test_flag_on_revealed_cell_has_no_effect(self):
        e = make_engine("easy")
        e.state[2][2] = 'revealed'
        e.toggle_flag(2, 2)
        assert e.state[2][2] == 'revealed'

    def test_flag_on_disabled_cell_has_no_effect(self):
        e = make_engine("easy")
        e.state[0][0] = 'disabled'
        e.toggle_flag(0, 0)
        assert e.state[0][0] == 'disabled'

    def test_multiple_flags_independently(self):
        e = make_engine("easy")
        e.toggle_flag(0, 0)
        e.toggle_flag(1, 1)
        e.toggle_flag(2, 2)
        assert e.state[0][0] == 'flagged'
        assert e.state[1][1] == 'flagged'
        assert e.state[2][2] == 'flagged'
        e.toggle_flag(1, 1)   # unflag only the middle one
        assert e.state[0][0] == 'flagged'
        assert e.state[1][1] == 'hidden'
        assert e.state[2][2] == 'flagged'


# ─────────────────────────────────────────────────────────────
# 6. Win condition
# ─────────────────────────────────────────────────────────────

class TestWinCondition:

    def test_win_when_all_safe_cells_revealed(self):
        e = make_engine("easy")
        e.generate_board(0, 0)
        reveal_all_safe(e)
        assert e.won is True

    def test_no_win_when_some_safe_cells_hidden(self):
        e = make_engine("easy")
        e.generate_board(0, 0)
        safe = [(r, c) for r in range(e.rows) for c in range(e.cols)
                if e.board[r][c] not in (-1, -2)]
        for (r, c) in safe[:-1]:   # all but the last one
            e.state[r][c] = 'revealed'
        e._check_win_condition()
        assert e.won is False

    def test_win_not_triggered_before_any_move(self):
        e = make_engine("easy")
        e._check_win_condition()
        assert e.won is False

    def test_flagged_mines_do_not_block_win(self):
        """Win triggers even when mines are flagged rather than revealed."""
        e = make_engine("easy")
        e.generate_board(0, 0)
        for r in range(e.rows):
            for c in range(e.cols):
                if e.board[r][c] == -1:
                    e.state[r][c] = 'flagged'
                elif e.board[r][c] != -2:
                    e.state[r][c] = 'revealed'
        e._check_win_condition()
        assert e.won is True


# ─────────────────────────────────────────────────────────────
# 7. Game timer
# ─────────────────────────────────────────────────────────────

class TestGameTimer:

    def test_start_time_set_on_first_reveal(self):
        e = make_engine("easy")
        assert e.start_time is None
        e.reveal_cell(0, 0)
        assert e.start_time is not None

    def test_start_time_not_set_before_first_reveal(self):
        e = make_engine("easy")
        # Calling generate_board directly must NOT set the timer
        e.generate_board(0, 0)
        assert e.start_time is None

    def test_total_time_recorded_on_win(self):
        """total_time must be a positive integer after winning."""
        e = make_engine("easy")
        e.generate_board(0, 0)
        # Simulate the timer having been running for a moment
        e.start_time = time.time() - 5
        reveal_all_safe(e)
        assert e.total_time >= 1

    def test_total_time_zero_if_no_start_time(self):
        """If start_time was never set, total_time must stay 0."""
        e = make_engine("easy")
        e.generate_board(0, 0)
        # start_time is None — _check_win_condition must not crash
        reveal_all_safe(e)
        assert e.total_time == 0

    def test_total_time_reflects_elapsed_seconds(self):
        e = make_engine("easy")
        e.generate_board(0, 0)
        e.start_time = time.time() - 10   # pretend 10 s have passed
        reveal_all_safe(e)
        # Allow ±2 s tolerance for slow CI environments
        assert 8 <= e.total_time <= 12


# ─────────────────────────────────────────────────────────────
# 8. Shape masks
# ─────────────────────────────────────────────────────────────

class TestShapeMasks:

    def test_circle_has_disabled_corners(self):
        e = make_engine("easy", shape="circle")
        assert e.board[0][0] == -2
        assert e.board[0][e.cols - 1] == -2
        assert e.board[e.rows - 1][0] == -2
        assert e.board[e.rows - 1][e.cols - 1] == -2

    def test_circle_state_disabled_at_corners(self):
        e = make_engine("easy", shape="circle")
        assert e.state[0][0] == 'disabled'
        assert e.state[0][e.cols - 1] == 'disabled'

    def test_circle_centre_is_active(self):
        e = make_engine("easy", shape="circle")
        mid_r, mid_c = e.rows // 2, e.cols // 2
        assert e.board[mid_r][mid_c] != -2
        assert e.state[mid_r][mid_c] != 'disabled'

    def test_circle_has_fewer_active_cells_than_full_grid(self):
        full = make_engine("easy", shape="default")
        circle = make_engine("easy", shape="circle")
        assert active_cell_count(circle) < active_cell_count(full)

    def test_cross_has_disabled_corners(self):
        e = make_engine("easy", shape="cross")
        assert e.board[0][0] == -2
        assert e.state[0][0] == 'disabled'

    def test_cross_centre_row_is_active(self):
        e = make_engine("easy", shape="cross")
        mid_r = e.rows // 2
        for c in range(e.cols):
            assert e.board[mid_r][c] != -2

    def test_cross_centre_col_is_active(self):
        e = make_engine("easy", shape="cross")
        mid_c = e.cols // 2
        for r in range(e.rows):
            assert e.board[r][mid_c] != -2

    def test_default_shape_no_disabled_cells(self):
        e = make_engine("easy", shape="default")
        assert count_disabled(e) == 0

    def test_custom_shape_no_mask_applied(self):
        """'custom' shape starts with no mask — the editor applies it later."""
        e = make_engine("easy", shape="custom")
        assert count_disabled(e) == 0


# ─────────────────────────────────────────────────────────────
# 9. confirm_custom_shape_and_start
# ─────────────────────────────────────────────────────────────

class TestConfirmCustomShape:

    def _editor_board(self, rows=5, cols=5):
        """5×5 board with the top-right corner cut out (set to -2)."""
        board = [[0] * cols for _ in range(rows)]
        board[0][4] = -2
        board[1][4] = -2
        return board

    def test_custom_shape_cells_remain_disabled(self):
        e = make_engine("easy", shape="custom")
        board = [[0, -2], [0, 0]]
        e.rows = 2
        e.cols = 2
        e.board = [[0] * 2 for _ in range(2)]
        e.state = [["hidden"] * 2 for _ in range(2)]
        e.confirm_custom_shape_and_start(board)
        assert e.state[0][1] == "disabled"

    def test_disabled_cells_transferred(self):
        e = make_engine("easy", shape="custom")
        masked = self._editor_board()
        e.rows, e.cols = 5, 5
        e.board = [[0] * 5 for _ in range(5)]
        e.state = [['hidden'] * 5 for _ in range(5)]
        e.confirm_custom_shape_and_start(masked)
        assert e.board[0][4] == -2
        assert e.state[0][4] == 'disabled'

    def test_active_cells_become_hidden(self):
        e = make_engine("easy", shape="custom")
        masked = self._editor_board()
        e.rows, e.cols = 5, 5
        e.board = [[0] * 5 for _ in range(5)]
        e.state = [['revealed'] * 5 for _ in range(5)]  # polluted state
        e.confirm_custom_shape_and_start(masked)
        assert e.state[0][0] == 'hidden'
        assert e.state[2][2] == 'hidden'

    def test_board_is_deep_copied(self):
        """Mutating the input after calling confirm must not affect the engine."""
        e = make_engine("easy", shape="custom")
        masked = self._editor_board()
        e.rows, e.cols = 5, 5
        e.board = [[0] * 5 for _ in range(5)]
        e.state = [['hidden'] * 5 for _ in range(5)]
        e.confirm_custom_shape_and_start(masked)
        masked[0][0] = 99   # mutate original
        assert e.board[0][0] != 99


# ─────────────────────────────────────────────────────────────
# 10. _calculate_numbers (edge cases)
# ─────────────────────────────────────────────────────────────

class TestCalculateNumbers:

    def test_cell_surrounded_by_mines_is_8(self):
        board = [
            [-1, -1, -1],
            [-1,  0, -1],
            [-1, -1, -1],
        ]
        e = make_engine("easy")
        e.load_custom_board(board)
        assert e.board[1][1] == 8

    def test_corner_cell_counts_only_valid_neighbours(self):
        board = [
            [ 0, -1],
            [-1, -1],
        ]
        e = make_engine("easy")
        e.load_custom_board(board)
        # (0,0) has neighbours (0,1), (1,0), (1,1) — all mines → 3
        assert e.board[0][0] == 3

    def test_disabled_cells_not_counted_as_mines(self):
        board = [
            [-2, -2, -2],
            [-2,  0, -2],
            [-2, -2, -2],
        ]
        e = make_engine("easy")
        e.load_custom_board(board)
        # Centre is surrounded only by -2 (disabled), not mines → 0
        assert e.board[1][1] == 0

    def test_mine_cell_value_unchanged_after_calculation(self):
        board = [[-1, 0], [0, 0]]
        e = make_engine("easy")
        e.load_custom_board(board)
        assert e.board[0][0] == -1     # mine stays -1, not overwritten

    def test_all_zeros_board_stays_zero(self):
        board = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        e = make_engine("easy")
        e.load_custom_board(board)
        for r in range(3):
            for c in range(3):
                assert e.board[r][c] == 0


# ─────────────────────────────────────────────────────────────
# 11. Regression / integration scenarios
# ─────────────────────────────────────────────────────────────

class TestIntegrationScenarios:

    def test_full_easy_game_no_exception(self):
        """Simulate a full easy game: first click → reveal all safe cells → win."""
        e = make_engine("easy")
        e.reveal_cell(0, 0)
        if e.won:
            return            # valid outcome on massive flood fill
        for r in range(e.rows):
            for c in range(e.cols):
                if e.board[r][c] not in (-1, -2) and e.state[r][c] == 'hidden':
                    e.reveal_cell(r, c)
        assert e.won is True

    def test_game_ends_on_first_mine_hit(self):
        e = make_engine("easy")
        e.generate_board(9, 9)
        for r in range(e.rows):
            for c in range(e.cols):
                if e.board[r][c] == -1:
                    e.state[r][c] = 'hidden'
                    e.reveal_cell(r, c)
                    assert e.game_over is True
                    # Snapshot state and confirm further clicks are truly no-ops
                    snapshot = [row[:] for row in e.state]
                    e.reveal_cell(0, 0)
                    assert e.state == snapshot
                    return

    def test_flags_do_not_count_toward_win(self):
        """Flagging all mines without revealing safe cells must not win."""
        e = make_engine("easy")
        e.generate_board(0, 0)
        for r in range(e.rows):
            for c in range(e.cols):
                if e.board[r][c] == -1:
                    e.toggle_flag(r, c)
        e._check_win_condition()
        assert e.won is False

    def test_circle_board_mine_generation(self):
        """Mines must only land on active (non-disabled) cells."""
        e = make_engine("easy", shape="circle")
        e.generate_board(5, 5)
        for r in range(e.rows):
            for c in range(e.cols):
                if e.state[r][c] == 'disabled':
                    assert e.board[r][c] != -1

    def test_cross_board_full_reveal(self):
        e = make_engine("easy", shape="cross")
        e.reveal_cell(e.rows // 2, e.cols // 2)
        if e.won or e.game_over:
            return
        for r in range(e.rows):
            for c in range(e.cols):
                if e.board[r][c] not in (-1, -2) and e.state[r][c] == 'hidden':
                    e.reveal_cell(r, c)
        assert e.won is True or e.game_over is True

    def test_repeated_flag_toggle_cycle(self):
        e = make_engine("easy")
        for _ in range(5):
            e.toggle_flag(3, 3)
            assert e.state[3][3] == 'flagged'
            e.toggle_flag(3, 3)
            assert e.state[3][3] == 'hidden'

    def test_generate_random_board_mine_count(self):
        e = make_engine("medium")
        e.generate_random_board()
        assert count_mines(e) == e.mines_count

    def test_load_then_reveal_works(self):
        board = [
            [0, 0, -1],
            [0, 0,  0],
            [0, 0,  0],
        ]
        e = make_engine("easy")
        e.load_custom_board(board)
        e.first_move = False
        result = e.reveal_cell(2, 0)
        assert result is True
        assert e.state[2][0] == 'revealed'

# 1. TEST WALIDACJI PYDANTIC: Poprawne dane gracza
def test_pydantic_validation_success():
    """Sprawdza dynamicznie konstrukcję poprawnego obiektu bazy danych"""
    # Sprawdzamy, jakie pola są wymagane w Twoim modelu
    fields = GameResultSchema.model_fields.keys()
    
    # Tworzymy słownik z domyślnymi, bezpiecznymi danymi pasującymi do typowych pól
    mock_data = {}
    for field in fields:
        if "name" in field or "player" in field:
            mock_data[field] = "Gracz123"
        elif "diff" in field:
            mock_data[field] = "easy"
        elif "shape" in field:
            mock_data[field] = "default"
        elif "time" in field or "duration" in field:
            mock_data[field] = 10
        else:
            mock_data[field] = "test"
            
    # Testujemy, czy poprawny obiekt się utworzy
    result = GameResultSchema(**mock_data)
    assert result is not None


# 2. TEST WALIDACJI PYDANTIC: Błędy walidacji imienia (Edge Cases)
@pytest.mark.parametrize("invalid_name", [
    "A",               # Za krótkie (wymagane min. 2-3 znaki)
    "ToJestZdecydowanieZaDlugieImieniaDlaGraczaSapera", # Za długie (max 15)
    "Wojtek!",         # Niedozwolony znak specjalny wykrzyknika
    "Jan_Kowalski"     # Niedozwolona spacja/podłoga (jeśli regex wymaga alfanumerycznych)
])
def test_pydantic_validation_failures(invalid_name):
    """Sprawdza, czy Pydantic poprawnie wychwytuje i blokuje niepoprawne imiona graczy"""
    invalid_data = {
        "player_name": invalid_name,
        "difficulty": "easy",
        "shape": "default",
        "duration": 10
    }
    # Oczekujemy, że Pydantic wyrzuci ValidationError
    with pytest.raises(ValidationError):
        GameResultSchema(**invalid_data)


def test_custom_shape_editor_integration():
    """Sprawdza, czy silnik poprawnie przyjmuje i nakłada maskę zrobioną przez użytkownika w Edytorze"""
    engine = MinesweeperEngine(difficulty="easy", shape="default")
    
    # Tworzymy testową maskę planszy 10x10 (wyłączamy dwa kafelki wartością -2)
    custom_mask = [[0 for _ in range(10)] for _ in range(10)]
    custom_mask[0][0] = -2  # Lewy górny róg wyłączony
    custom_mask[9][9] = -2  # Prawy dolny róg wyłączony
    
    # Wstrzykujemy maskę z edytora do silnika
    engine.confirm_custom_shape_and_start(custom_mask)
    
    # POPRAWKA: Sprawdzamy stan faktyczny tablicy w logice, a nie zmienną tekstową
    assert engine.board[0][0] == -2
    assert engine.board[9][9] == -2
    assert engine.board[5][5] == 0  # Środek powinien być aktywny

# 4. TEST SILNIKA: Pierwszy ruch jest zawsze bezpieczny
def test_first_move_is_always_safe():
    """Sprawdza, czy pierwszy ruch gracza nie trafia na minę i generuje planszę dopiero po kliknięciu"""
    engine = MinesweeperEngine(difficulty="easy", shape="default")
    
    # Przed pierwszym ruchem flaga first_move musi być True
    assert engine.first_move is True
    
    # Symulujemy kliknięcie w pole (3, 3)
    engine.reveal_cell(3, 3)
    
    # Po kliknięciu flaga powinna się przestawić na False
    assert engine.first_move is False
    # Pole (3, 3) pod żadnym pozorem nie może być miną (-1) ani polem wyłączonym (-2)
    assert engine.board[3][3] != -1
    assert engine.board[3][3] != -2
    # Status pola musi zmienić się na odkryty
    assert engine.state[3][3] == 'revealed'