class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        for i,num in enumerate(nums):
            if i > 0 and num == nums[i-1]:
                continue
            l, r = i+1, len(nums)-1
            while l < r:
                sumArray = nums[l] + nums[r] + nums[i]
                if sumArray > 0:
                    r -= 1
                elif sumArray < 0:
                    l += 1 
                else:
                    result.append([nums[l], nums[i], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
        return result
        