class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for i in range(len(board)):
            for j in range(len(board)):
                if not board[i][j] == ".":
                    # add to appropriate row
                    if board[i][j] in rows[i]:
                        return False
                    rows[i].add(board[i][j])

                    # add to appropriate col
                    if board[i][j] in cols[j]:
                        return False
                    cols[j].add(board[i][j])

                    # add to appropriate box
                    row = i//3
                    col = j//3
                    if board[i][j] in boxes[(row, col)]:
                        return False
                    boxes[(row, col)].add(board[i][j])

        return True