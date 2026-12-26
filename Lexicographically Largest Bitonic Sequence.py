class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        span = r - l + 1
        if n >= 2 * span:
            return [-1]
        
        dec_len = min(n - 1, span)
        return [*range(r - n + dec_len, r), *range(r, r - dec_len, -1)]
