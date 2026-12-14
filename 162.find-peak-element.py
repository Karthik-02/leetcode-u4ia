#
# @lc app=leetcode id=162 lang=python3
#
# [162] Find Peak Element
#

# @lc code=start
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        start = 0
        end = len(nums) - 1
        while start<end:
            mid = int((start+end)/2)
            if nums[mid] > nums[mid+1]:
                end = mid
            else:
                start = mid + 1
        return start
# @lc code=end

