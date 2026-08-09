# 875. Koko Eating Bananas
# class Solution:
#     def minEatingSpeed(self, piles: List[int], h: int) -> int:
#         left, right = 1, max(piles)
#         ans = right
#         while left <= right:
#             mid = left + (right - left) // 2
#             total_hours = 0
#             for pile in piles:
#                 total_hours += (pile + mid - 1) // mid
#             if total_hours <= h:
#                 ans = mid
#                 right = mid - 1
#             else:
#                 left = mid + 1    
#         return ans
