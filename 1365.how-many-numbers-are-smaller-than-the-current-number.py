#
# @lc app=leetcode id=1365 lang=python3
#
# [1365] How Many Numbers Are Smaller Than the Current Number
#

# @lc code=start
class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        res_arr = []
        for i in range(len(nums)):
            smaller_count = 0
            for j in range(len(nums)):
                if j != i and nums[j] < nums[i]:
                    smaller_count+=1
            res_arr.append(smaller_count)
        return res_arr

# @lc code=end

