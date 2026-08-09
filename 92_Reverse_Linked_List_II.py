# 92. Reverse Linked List II
# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class Solution:
#     def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
#         dummy = ListNode(0, head)
#         prev_start = dummy
#         for _ in range(left - 1):
#             prev_start = prev_start.next
#         curr = prev_start.next
#         prev = None
#         for _ in range(right - left + 1):
#             nex = curr.next
#             curr.next = prev
#             prev = curr
#             curr = nex
#         tail = prev_start.next
#         prev_start.next = prev
#         tail.next = curr
#         return dummy.next   
