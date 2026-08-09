# Max Consecutive Ones III
# class Solution:
#     def longestOnes(self, nums: List[int], k: int) -> int:
#         n = len(nums)
#         low = 0
#         res = 0  
#         zero_count = 0

#         for high in range(n):
#             # If the current element is 0, increment our zero count
#             if nums[high] == 0:
#                 zero_count += 1

#             # If zeros exceed k, shrink the window from the left
#             while zero_count > k:
#                 if nums[low] == 0:
#                     zero_count -= 1
#                 low += 1

#             # Calculate current valid window length and update max result
#             length = high - low + 1
#             res = max(res, length)