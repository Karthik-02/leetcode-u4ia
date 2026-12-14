#
# @lc app=leetcode id=852 lang=python3
#
# [852] Peak Index in a Mountain Array
#

# @lc code=start
class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        start = 0
        end = len(arr) - 1
        while start < end:
            mid = int((start+end)/2)
            if arr[mid] > arr[mid+1]:
                end = mid
            else:
                start = mid + 1
        return start
# @lc code=end

