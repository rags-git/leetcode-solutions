# Aggressive Cows
# class Solution:
#     def canWePlace(self, arr, dist, cows):
#         count = 1
#         last_position = arr[0]
#         for i in range(1, len(arr)):
#             if arr[i] - last_position >= dist:
#                 count += 1
#                 last_position = arr[i]
#             if count >= cows:
#                 return True
#         return False

#     def aggressiveCows(self, arr, k):
#         arr.sort()
#         if k > len(arr):
#             return -1
#         low = 1
#         high = arr[-1] - arr[0]
#         ans = 0
#         while low <= high:
#             mid = low + (high - low) // 2
            
#             if self.canWePlace(arr, mid, k):
#                 ans = mid      
#                 low = mid + 1
#             else:
#                 high = mid - 1 
#         return ans