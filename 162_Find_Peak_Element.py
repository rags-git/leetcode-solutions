# 162. Find Peak Element
# class Solution:
#     def findPeakElement(self, nums: list[int]) -> int:
#         low = 0
#         high = len(nums) - 1
#         while low <= high:
#             mid = low + (high - low) // 2
#             left_ok = (mid == 0) or (nums[mid] > nums[mid - 1])
#             right_ok = (mid == len(nums) - 1) or (nums[mid] > nums[mid + 1])
#             if left_ok and right_ok:
#                 return mid
#             elif mid < len(nums) - 1 and nums[mid] < nums[mid + 1]:
#                 low = mid + 1
#             else:
#                 high = mid - 1        
#         return -1