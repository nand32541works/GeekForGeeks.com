class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        diff = [0] * (n + 1)
        for l, r, count in intervals:
            diff[l] += count
            diff[r + 1] -= count
        result = [0] * n
        current = 0
        for i in range(n):
            current += diff[i]
            result[i] = current
        return result
