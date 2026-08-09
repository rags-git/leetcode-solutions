# 53. Maximum Subarray
# class Solution:
#     def maxSubArray(self, nums: List[int]) -> int:
        # best = nums[0]
        # ans = nums[0]
        # for i in range(1,len(nums)):
        #     choice1 = best + nums[i]
        #     choice2 = nums[i]
        #     best = max(choice1,choice2)
        #     ans = max(best,ans)
        # return ans   