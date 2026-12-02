class Solution:
    def replaceElements(self, nums: List[int]) -> List[int]:
        maxLeft = -float('inf')
        i = len(nums)-1
        while i >= 0 :
            if i == len(nums)-1:
                maxLeft = max(maxLeft, nums[i])
                nums[i]=-1
            else:
                nums[i], maxLeft = maxLeft, max(maxLeft, nums[i])
            i -= 1
        return nums

        