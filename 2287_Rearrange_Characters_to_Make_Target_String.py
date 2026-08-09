# 2287. Rearrange Characters to Make Target String
# class Solution:
#     def rearrangeCharacters(self, s: str, target: str) -> int:
#         s_map = {}
#         for char in s:
#             s_map[char] = s_map.get(char, 0) + 1    
#         target_map = {}
#         for char in target:
#             target_map[char] = target_map.get(char, 0) + 1 
#         ans = float('inf')
#         for char in target_map:
#             have = s_map.get(char, 0)
#             need = target_map[char]
#             ans = min(ans, have // need)   
#         return ans