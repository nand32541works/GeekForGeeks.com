class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        arr = [presum[0]]
        for i in range(1, len(presum)):
            arr.append(presum[i] - presum[i - 1])
        return arr
