#
# @lc app=leetcode id=33 lang=python3
#
# [33] Search in Rotated Sorted Array
#

# @lc code=start
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        start = 0
        end = len(nums) - 1
        while start < end:
            mid = int((start+end)/2)
            if nums[mid] > nums[end]:
                start = mid + 1
            else:
                end = mid
        peak_index = start
        if target == nums[peak_index]:
            return peak_index
        result = self.binary_search(nums, target, 0, peak_index-1)
        if result != -1:
            return result
        return self.binary_search(nums, target, peak_index+1, len(nums)-1)


    def binary_search(self, arr, target, start, end):
        while start <= end:
            mid = int((start+end)/2)
            if arr[mid] == target:
                return mid
            if arr[mid] > target:
                end = mid - 1
            else:
                start = mid + 1
        return -1
        
# @lc code=end

