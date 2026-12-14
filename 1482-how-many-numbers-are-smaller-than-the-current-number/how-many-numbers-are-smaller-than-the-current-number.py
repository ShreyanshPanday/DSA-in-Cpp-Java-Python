class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        n = len(nums)
        smaller = [None] * n
        for i in range(n):
            count = 0
            for j in range(n):
                if i != j and nums[i]> nums[j]:
                    count += 1
            smaller[i] = count
        return smaller