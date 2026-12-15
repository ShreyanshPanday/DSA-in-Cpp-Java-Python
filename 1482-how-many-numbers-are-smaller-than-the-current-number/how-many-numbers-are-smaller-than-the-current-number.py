class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        sortedNums = sorted(nums)
        ans = {}
        for i, currentValue in enumerate(sortedNums):
            if currentValue not in ans:
                ans[currentValue] = i
        return[ans[currentValue] for currentValue in nums]