# 974. Subarray Sums Divisible by Kclass Solution:
#     def subarraysDivByK(self, nums: List[int], k: int) -> int:
#         current_sum = 0 
#         res = 0
#         f = {0: 1} 
#         for num in nums:
#             current_sum += num
#             rem = current_sum % k
#             if rem < 0:
#                 rem += k   
#             if rem in f:    
#                 res += f[rem]   
#             f[rem] = f.get(rem, 0) + 1  
#         return res