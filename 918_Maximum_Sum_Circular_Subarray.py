# 918. Maximum Sum Circular Subarrayclass Solution:
#     def maxSubarraySumCircular(self, nums: List[int]) -> int:
#         best = nums[0]
#         ans1 = nums[0]
#         ans = nums[0]
#         worst = nums[0]
#         for i in range(1,len(nums)):
#             choice1 = best + nums[i]
#             choice2 = nums[i]
#             choice3 = worst + nums[i]
#             best = max(choice1,choice2)
#             worst = min(choice3,choice2)
#             ans1 = max(best,ans1)
#             ans = min(worst,ans)
#         ans2 = sum(nums) - ans
#         if ans1 <0 :
#             return ans1
#         return max(ans1,ans2)    