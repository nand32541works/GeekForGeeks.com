class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        result = []
        for num in arr:
            if not result or num >= result[0]:
                result.insert(0, num)
            else:
                result.append(num)

        return result
