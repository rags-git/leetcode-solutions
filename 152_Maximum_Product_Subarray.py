# 152. Maximum Product Subarray
# class Solution:
#     def maxProduct(self, nums: List[int]) -> int:
#         best = nums[0]
#         ans = nums[0]
#         worst = nums[0]
#         for i in range(1,len(nums)):
#             choice1 = best * nums[i]
#             choice2 = nums[i]
#             choice3 = worst * nums[i]
#             best = max(choice1,choice2,choice3)
#             worst = min(choice1,choice2,choice3)
#             ans = max(best,ans,worst)
#         return ans   