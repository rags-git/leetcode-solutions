# Overlapping Intervals
# class Solution:
#     def isIntersect(self, intervals):
#         if not intervals:
#             return False
            
        # intervals.sort(key=lambda x: x[0])
        # end = intervals[0][1]
        
        # for i in range(1, len(intervals)):
        #     s = intervals[i][0]
        #     e = intervals[i][1]
            
        #     if end >= s: 
        #         return True  
        #     end = max(end, e)
            
        # return False