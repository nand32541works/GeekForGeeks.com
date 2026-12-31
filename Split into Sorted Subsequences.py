class Solution:
    def minDecreasingSub(self, arr):
        seq=[arr[0]]
        n=len(arr)
        import bisect
        for i in range(1,n):
            idx = bisect.bisect_right(seq, arr[i])
            if idx == len(seq):
                seq.append(arr[i])
            else:
                seq[idx]=arr[i]
        return len(seq)
