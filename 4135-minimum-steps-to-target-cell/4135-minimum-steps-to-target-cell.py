
class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m, n = len(grid), len(grid[0])
        tr, tc = target

        directions = [
            (-1, 0, 1),  # Up
            (0, 1, 2),   # Right
            (1, 0, 4),   # Down
            (0, -1, 8)   # Left
        ]

        q = deque()
        visited = [[False] * n for _ in range(m)]

        for r in range(m):
            for c in range(n):
                if (r == 0 and grid[r][c] & 1) or \
                   (c == n-1 and grid[r][c] & 2) or \
                   (r == m-1 and grid[r][c] & 4) or \
                   (c == 0 and grid[r][c] & 8):

                    q.append((r, c, 1))
                    visited[r][c] = True

        while q:
            r, c, steps = q.popleft()

            if r == tr and c == tc:
                return steps

            for dr, dc, bit in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    if not visited[nr][nc] and (grid[r][c] & bit):
                        visited[nr][nc] = True
                        q.append((nr, nc, steps + 1))

        return -1