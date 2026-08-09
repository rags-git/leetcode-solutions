# 1189. Maximum Number of Balloons
# class Solution:
#     def maxNumberOfBalloons(self, text: str) -> int:
#         s_map = {}
#         for char in text:
#             s_map[char] = s_map.get(char, 0) + 1        
#         target_map = {}
#         for char in "balloon":
#             target_map[char] = target_map.get(char, 0) + 1    
#         ans = float('inf')
#         for char in target_map:
#             have = s_map.get(char, 0)
#             need = target_map[char]
#             ans = min(ans, have // need)       
#         return ans