# 1482. Minimum Number of Days to Make m Bouquets
# class Solution:
#     def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
#         if len(bloomDay) < m * k:
#             return -1  
#         def canMake(days: int) -> bool:
#             bouquets = 0
#             consecutive = 0
#             for bloom in bloomDay:
#                 if bloom <= days:
#                     consecutive += 1
#                     if consecutive == k:
#                         bouquets += 1
#                         consecutive = 0
#                 else:
#                     consecutive = 0
#             return bouquets >= m
#         left, right = min(bloomDay), max(bloomDay)
#         ans = -1
#         while left <= right:
#             mid = left + (right - left) // 2
#             if canMake(mid):
#                 ans = mid
#                 right = mid - 1
#             else:
#                 left = mid + 1    
#         return ans