#  3Sum Closest
# class Solution:
    # def threeSumClosest(self, nums: list[int], target: int) -> int:
    #     nums.sort()
    #     n = len(nums)
    #     max_diff = float('inf')
    #     result_sum = 0
        
    #     for i in range(n - 2):
    #         # Optional: Skip duplicate anchor values to save execution time
    #         if i > 0 and nums[i] == nums[i - 1]:
    #             continue
                
    #         j = i + 1
    #         k = n - 1
            
    #         while j < k:
    #             sum1 = nums[i] + nums[j] + nums[k]
    #             diff = abs(target - sum1)
                
    #             if diff < max_diff:
    #                 max_diff = diff
    #                 result_sum = sum1
                    
    #             if sum1 == target:
    #                 return sum1  
    #             elif sum1 < target:
    #                 j += 1
    #             else:
    #                 k -= 1        
    #     return result_sum 
