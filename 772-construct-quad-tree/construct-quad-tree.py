class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':

        def dfs(r, c, n):
            same = True

            for i in range(r, r + n):
                for j in range(c, c + n):
                    if grid[i][j] != grid[r][c]:
                        same = False
                        break
                if not same:
                    break

            if same:
                return Node(grid[r][c] == 1, True, None, None, None, None)

            half = n // 2

            topLeft = dfs(r, c, half)
            topRight = dfs(r, c + half, half)
            bottomLeft = dfs(r + half, c, half)
            bottomRight = dfs(r + half, c + half, half)

            return Node(
                True,
                False,
                topLeft,
                topRight,
                bottomLeft,
                bottomRight
            )

        return dfs(0, 0, len(grid))