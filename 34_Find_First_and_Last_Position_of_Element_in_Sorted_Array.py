# 34. Find First and Last Position of Element in Sorted Array
# class Solution:
#     def searchRange(self, nums: list[int], target: int) -> list[int]:
#         low = 0
#         high = len(nums) - 1
#         first_pos = -1
#         while low <= high:
#             mid = low + (high - low) // 2
#             if nums[mid] == target:
#                 first_pos = mid
#                 high = mid - 1
#             elif nums[mid] < target:
#                 low = mid + 1
#             else:
#                 high = mid - 1
#         low = 0
#         high = len(nums) - 1
#         last_pos = -1
#         while low <= high:
#             mid = low + (high - low) // 2
#             if nums[mid] == target:
#                 last_pos = mid
#                 low = mid + 1
#             elif nums[mid] < target:
#                 low = mid + 1
#             else:
#                 high = mid - 1   
#         return [first_pos, last_pos]