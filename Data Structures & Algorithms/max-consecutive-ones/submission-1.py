class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxCon = 0
        tempCons= 0
        for num in nums:
            if num == 0:
                tempCons = 0
            else:
                tempCons += 1

            maxCon = max(maxCon, tempCons)


        return maxCon


        