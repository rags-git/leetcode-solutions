# 24. Swap Nodes in Pairs
# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class Solution:
#     def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
#         dummy = ListNode(0, head)
#         prev_first = dummy
#         while prev_first.next is not None and prev_first.next.next is not None:
#             first = prev_first.next
#             second = prev_first.next.next
#             second_next = second.next
#             second.next = first
#             prev_first.next = second
#             first.next = second_next
#             prev_first = prev_first.next.next
#         return dummy.next     
