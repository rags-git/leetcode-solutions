# Max Sum Subarray of size K
# class Solution:
#     def maxSubarraySum(self, arr, k):
#         n = len(arr)
#         if n < k:
#             return 0
            
#         max_sum = 0
#         for i in range(k):
#             max_sum += arr[i]
            
#         current_window_sum = max_sum
#         low = 0
#         high = k
        
#         while high < n:
#             current_window_sum = current_window_sum - arr[low] + arr[high]
#             if current_window_sum > max_sum:
#                 max_sum = current_window_sum
#             low += 1
#             high += 1
            
#         return max_sum