class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def is_valid_unit(unit):
            # Filter out the empty cells ('.') and check for duplicates
            unit = [num for num in unit if num != '.']
            return len(unit) == len(set(unit))
        
        def is_valid_row(board):
            for row in board:
                if not is_valid_unit(row):
                    return False
            return True
        
        def is_valid_col(board):
            for col in range(9):
                if not is_valid_unit([board[row][col] for row in range(9)]):
                    return False
            return True
        
        def is_valid_sub_boxes(board):
            for box_row in range(3):
                for box_col in range(3):
                    sub_box = [
                        board[row][col]
                        for row in range(box_row * 3, (box_row + 1) * 3)
                        for col in range(box_col * 3, (box_col + 1) * 3)
                    ]
                    if not is_valid_unit(sub_box):
                        return False
            return True
        
        return is_valid_row(board) and is_valid_col(board) and is_valid_sub_boxes(board)
        