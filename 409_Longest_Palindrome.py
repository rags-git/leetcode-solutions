# 409. Longest Palindrome
# class Solution:
#     def longestPalindrome(self, s: str) -> int:
#         s_map = {}
#         for char in s:
#             s_map[char] = s_map.get(char, 0) + 1
#         length = 0
#         has_odd = False
#         for char in s_map:
#             count = s_map[char]
#             length += (count // 2) * 2
#             if count % 2 != 0:
#                 has_odd = True            
#         if has_odd:
#             length += 1    
#         return length