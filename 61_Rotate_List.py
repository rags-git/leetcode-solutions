# 61. Rotate List
# class Solution:
#     def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
#         if not head or not head.next or k == 0:
#             return head
#         n = 1
#         last = head
#         while last.next:
#             last = last.next
#             n += 1
#         k = k % n
#         if k == 0:
#             return head
#         last.next = head
#         steps_to_new_tail = n - k
#         new_tail = head
#         for _ in range(steps_to_new_tail - 1):
#             new_tail = new_tail.next
#         new_head = new_tail.next
#         new_tail.next = None
#         return new_head