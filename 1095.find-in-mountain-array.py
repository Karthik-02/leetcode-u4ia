#
# @lc app=leetcode id=1095 lang=python3
#
# [1095] Find in Mountain Array
#

# @lc code=start
# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        peak_index = self.find_peak(mountainArr, 0, mountainArr.length()-1)
        find_first_half = self.binary_search(mountainArr, 0, peak_index, target)
        if find_first_half != -1:
            return find_first_half
        return self.binary_search(mountainArr, peak_index, mountainArr.length()-1, target)

    
    def find_peak(self, arr, start, end):
        while start < end:
            mid = int((start+end)/2)
            if arr.get(mid) > arr.get(mid+1):
                end = mid
            else:
                start = mid + 1
        return start
    
    def binary_search(self, arr, start, end, target):
        is_descending = arr.get(start) > arr.get(end)
        while start <= end:
            mid = int((start+end)/2)
            arr_mid = arr.get(mid)
            if arr_mid == target:
                return mid

            if is_descending:
                if arr_mid > target:
                    start = mid + 1
                else:
                    end = mid - 1
            else:
                if arr_mid > target:
                    end = mid - 1
                else:
                    start = mid + 1

        return -1 
                
# @lc code=end

