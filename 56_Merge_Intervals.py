# 56. Merge Intervals
# class Solution:
#     def merge(self, intervals: List[List[int]]) -> List[List[int]]:
#         if not intervals:
#             return []
#         intervals.sort(key=lambda x: x[0])
#         res = []
#         start = intervals[0][0]
#         end = intervals[0][1]
#         for i in range(1, len(intervals)):
#             s = intervals[i][0]
#             e = intervals[i][1]
#             if end >= s:
#                 end = max(end, e)
#             else:
#                 res.append([start, end])
#                 start = s
#                 end = e   
#         res.append([start, end])
#         return res