# 525. Contiguous Arrayclass Solution:
#     def findMaxLength(self, nums: List[int]) -> int:
#         count_0 = 0
#         count_1 = 0
#         ans = 0
#         diff_map = {}
#         for i in range(len(nums)):
#             if nums[i] == 0:
#                 count_0 += 1
#             else:
#                 count_1 += 1  
#             diff = count_0 - count_1
#             if diff == 0:
#                 ans = max(ans, i + 1)
#             if diff in diff_map:
#                 idx = diff_map[diff]
#                 length = i - idx
#                 ans = max(length, ans)
#             else:
#                 diff_map[diff] = i
#         return ans
        