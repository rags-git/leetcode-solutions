# 25. Reverse Nodes in k-Group
# class Solution:
#     def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
#         dummy = ListNode(0, head)
#         prev_group = dummy
#         while True:
#             group_end = prev_group
#             for _ in range(k):
#                 group_end = group_end.next
#                 if group_end is None:
#                     return dummy.next
#             next_group_start = group_end.next
#             curr = prev_group.next
#             prev = next_group_start  
#             for _ in range(k):
#                 nex = curr.next
#                 curr.next = prev
#                 prev = curr
#                 curr = nex
#             tail = prev_group.next
#             prev_group.next = prev
#             prev_group = tail
#         return dummy.next