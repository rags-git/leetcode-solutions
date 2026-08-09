# Find Kth Rotation
# class Solution:
#     def findKRotation(self, arr):
#         left, right = 0, len(arr) - 1
#         if arr[left] <= arr[right]:
#             return 0
#         while left <= right:
#             mid = left + (right - left) // 2
#             if mid + 1 < len(arr) and arr[mid] > arr[mid + 1]:
#                 return mid + 1
#             if mid - 1 >= 0 and arr[mid - 1] > arr[mid]:
#                 return mid
#             if arr[mid] >= arr[left]:
#                 left = mid + 1
#             else:
#                 right = mid - 1
#         return 0