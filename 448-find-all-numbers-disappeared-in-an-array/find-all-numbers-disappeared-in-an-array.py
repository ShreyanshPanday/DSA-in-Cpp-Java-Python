class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        count = [0] * (n + 1)
        for i in nums:
            count[i] = 1
        ans = []
        for i in range (1, n + 1):
            if(count[i] == 0):
                ans.append(i)
        return ans