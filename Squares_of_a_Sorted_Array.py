# Squares of a Sorted Array
# class Solution:
#     def sortedSquares(self, nums: List[int]) -> List[int]:
#         neg = []
#         pos = []
#         for x in nums:
#             if x < 0:
#                 neg.append(x)
#             else:
#                 pos.append(x)
                
#         for l in range(len(neg)):
#             neg[l] = neg[l] ** 2
#         for l in range(len(pos)):
#             pos[l] = pos[l] ** 2
            
#         n = len(neg)
#         m = len(pos)
#         i = n - 1
#         j = 0
#         k = 0
#         arr = [None]*(m+n)
        
#         while i >= 0 and j < m:
#             if neg[i] <= pos[j]:
#                 arr[k] = neg[i]
#                 i -= 1
#                 k += 1
#             else:
#                 arr[k] = pos[j]
#                 j += 1
#                 k += 1
                
#         while j < m:
#             arr[k] = pos[j]
#             j += 1
#             k += 1
            
#         while i >= 0:
#             arr[k] = neg[i]
#             i -= 1
#             k += 1   
            
#         return arr
                      