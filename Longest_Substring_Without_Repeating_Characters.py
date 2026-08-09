#  Longest Substring Without Repeating Characters
# class Solution:
#     def lengthOfLongestSubstring(self, s: str) -> int:
#         left=0
#         right=0
#         n=len(s)
#         char_map={}
#         res= 0
#         for right in range(0,n):
#             char_in=s[right]
#             char_map[char_in]=char_map.get(char_in, 0) + 1
#             while len(char_map) < right-left+1 :
#                 char_out = s[left]
#                 char_map[char_out] -= 1
#                 if char_map[char_out] == 0:
#                      del char_map[char_out]  
#                 left += 1
#             if len(char_map) == right-left+1 :
#                 res = max(res,right-left+1)   
#         return res  