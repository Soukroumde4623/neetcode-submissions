class Solution:
    def findMin(self, nums: List[int]) -> int:
        min = nums[0]
        for  k in range(len(nums)):
             if min> nums[k]:
                min= nums[k]
        return min        