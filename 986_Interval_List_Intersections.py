# 986. Interval List Intersections
# class Solution:
#     def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
#         if firstList and secondList:
#             i , j , m , n = 0 , 0 , len(firstList) , len(secondList)
#             res = []
#             while i<m and j<n:
#                 s1,e1 = firstList[i]
#                 s2,e2 = secondList[j]
#                 st = max(s1,s2)
#                 ed = min(e1,e2)
#                 if st<=ed:   
#                     res.append([st,ed])
#                 if e1<=e2:
#                     i+=1
#                 else:
#                     j+=1
#             return res
#         return []