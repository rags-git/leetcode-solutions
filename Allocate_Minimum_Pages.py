# Allocate Minimum Pages
# class Solution:
#     def findPages(self, arr: list[int], k: int) -> int:
#         if len(arr) < k:
#             return -1
#         def canAllocate(max_pages: int) -> bool:
#             students = 1
#             current_pages = 0
#             for pages in arr:
#                 if current_pages + pages <= max_pages:
#                     current_pages += pages
#                 else:
#                     students += 1
#                     current_pages = pages
#             return students <= k

#         low = max(arr)
#         high = sum(arr)
#         ans = -1
#         while low <= high:
#             mid = low + (high - low) // 2
#             if canAllocate(mid):
#                 ans = mid
#                 high = mid - 1
#             else:
#                 low = mid + 1
#         return ans