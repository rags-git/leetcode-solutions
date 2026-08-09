# 560. Subarray Sum Equals Kclass Solution:
#     def subarraySum(self, nums: List[int], k: int) -> int:
        # current_sum = 0 
        # res = 0 
        # f = {0: 1}
        # for num in nums:
        #     current_sum += num
        #     ques = current_sum - k
        #     if ques in f:
        #         res += f[ques]
        #     f[current_sum] = f.get(current_sum, 0) + 1   
        # return res
