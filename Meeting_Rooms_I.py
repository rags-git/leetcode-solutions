# Meeting Rooms I
# class Solution:
#     def minMeetingRooms(self, start: list[int], end: list[int]) -> int:
#         start.sort()
#         end.sort()
#         rooms = 0
#         max_rooms = 0
        
#         s_ptr = 0
#         e_ptr = 0
#         n = len(start)
#         while s_ptr < n:
#             if start[s_ptr] < end[e_ptr]:
#                 rooms += 1
#                 s_ptr += 1
#             else:
#                 rooms -= 1
#                 e_ptr += 1
#             max_rooms = max(max_rooms, rooms)
            
#         return max_rooms