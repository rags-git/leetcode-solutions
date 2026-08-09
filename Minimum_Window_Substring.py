# Minimum Window Substring
# class Solution:

#   def minWindow(self, s: str, t: str) -> str:
#     if not t or not s or len(s) < len(t):
#       return ""

#     # Count frequencies of characters in t
#     need = {}
#     for char in t:
#       need[char] = need.get(char, 0) + 1

#     required = len(need)
#     formed = 0
#     window = {}

#     # Track the minimum window: (length, left_index, right_index)
#     min_len = float("inf")
#     start_idx = 0
#     end_idx = 0

#     left = 0
#     for right, char in enumerate(s):
#       # Add character to the current window
#       window[char] = window.get(char, 0) + 1

#       # Check if frequency of current character matches target requirement
#       if char in need and window[char] == need[char]:
#         formed += 1

#       # Contract the window from the left while it still covers all of t
#       while left <= right and formed == required:
#         current_len = right - left + 1

#         # Update minimum window if a smaller one is found
#         if current_len < min_len:
#           min_len = current_len
#           start_idx = left
#           end_idx = right

#         # Remove the leftmost character from the window
#         left_char = s[left]
#         window[left_char] -= 1
#         if left_char in need and window[left_char] < need[left_char]:
#           formed -= 1

#         left += 1

#     return "" if min_len == float("inf") else s[start_idx : end_idx + 1]