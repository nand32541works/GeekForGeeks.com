class Solution:
    def rotation(self, n: int) -> list[int]:
        tree = [0] * (n + 1)

        def update(i):
            while i <= n:
                tree[i] += 1
                i += i & -i

        def query(i):
            s = 0
            while i > 0:
                s += tree[i]
                i -= i & -i
            return s
        def kth(k):
            idx = 0
            bit = 1 << (n.bit_length() - 1)
            while bit:
                nxt = idx + bit
                if nxt <= n and tree[nxt] < k:
                    idx = nxt
                    k -= tree[nxt]
                bit >>= 1
            return idx + 1
        for i in range(1, n + 1):
            update(i)
        ans = [0] * n
        pos = 0
        for k in range(1, n + 1):
            remaining = n - k + 1
            pos = (pos + k) % remaining
            idx = kth(pos + 1)
            ans[idx - 1] = k
            update_remove = idx
            while update_remove <= n:
                tree[update_remove] -= 1
                update_remove += update_remove & -update_remove
            pos %= remaining - 1 if remaining > 1 else 1
        return ans
