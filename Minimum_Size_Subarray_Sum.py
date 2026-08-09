# Minimum Size Subarray Sum
# class Solution:
#     def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # low = 0
        # high = 0
        # n = len(nums)
        # sum1 = 0
        # min_len = float('inf')  
        
        # while high < n:
        #     sum1 += nums[high]
        #     high += 1
        #     while sum1 >= target:
        #         min_len = min(min_len, high - low)  
        #         sum1 -= nums[low]
        #         low += 1
                
        # return min_len if min_len != float('inf') else 0