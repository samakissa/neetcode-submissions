class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [0] * 2 * len(nums)

        for i in range(len(ans)):
            if i > len(nums)-1:
                n = i - len(nums)
                ans[i] = nums[n]
            else:
                ans[i] = nums[i]

        return ans
        