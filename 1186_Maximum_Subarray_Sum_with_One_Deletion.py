# 1186. Maximum Subarray Sum with One Deletion
#     class Solution:
#     def maximumSum(self, arr: List[int]) -> int:
#         no_delete = arr[0]
#         one_delete = float('-inf')
#         best = arr[0]
#         for i in range(1, len(arr)):
#             one_delete = max(no_delete, one_delete + arr[i])
#             no_delete = max(arr[i], no_delete + arr[i])
#             best = max(best, no_delete, one_delete)    
#         return best