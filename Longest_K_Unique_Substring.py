# Longest K Unique Substring
# class Solution:
#     def longestKSubstr(self, s, k):
#         # code here
#         low = 0
#         high = 0
#         n = len(s)
        
#         char_map = {}  
#         res = -1       
        
#         for high in range(0, n):
#             char_in = s[high]
#             char_map[char_in] = char_map.get(char_in, 0) + 1
            
#             while len(char_map) > k:
#                 char_out = s[low]
#                 char_map[char_out] -= 1
#                 if char_map[char_out] == 0:
#                     del char_map[char_out]  
#                 low += 1
            
#             if len(char_map) == k:
#                 leng = high - low + 1
#                 res = max(res, leng)
                
#         return res