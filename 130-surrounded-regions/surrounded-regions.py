class Solution:
    def solve(self, board: list[list[str]]) -> None:
        n,m = len(board), len(board[0])
        seen = set()
        def mark(i, j):
            if not (
                0 <= i < n and \
                0 <= j < m and \
                (i, j) not in seen and \
                board[i][j] == "O"
            ):  return
            seen.add((i, j))
            mark(i + 1, j)
            mark(i - 1, j)
            mark(i, j + 1)
            mark(i, j - 1)
        for i in range(n):
            mark(i, 0)
            mark(i, m-1)
        for i in range(m):
            mark(0, i)
            mark(n-1, i)
        for i in range(1, n):
            for j in range(1, m):
                if board[i][j] == "O" and (i, j) not in seen:
                    board[i][j] = "X"