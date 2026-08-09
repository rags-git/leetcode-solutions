# 1749. Maximum Absolute Sum of Any Subarray
# class Solution:
#     def maxAbsoluteSum(self, nums: List[int]) -> int:
#         best = nums[0]
#         ans1 = nums[0]
#         ans2 = nums[0]
#         worst = nums[0]
#         ans = max(abs(ans1),abs(ans2))
#         for i in range(1,len(nums)):
#             choice1 = best + nums[i]
#             choice2 = nums[i]
#             best = max(choice1,choice2)
#             choice3 = worst + nums[i]
#             worst = min(choice3,choice2)
#             ans1 = max(best,ans1)
#             ans2 = min(worst,ans2)
#             ans = max(abs(ans1),abs(ans2))
#         return ans