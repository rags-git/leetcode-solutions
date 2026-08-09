# 383. Ransom Note
# class Solution:
#     def canConstruct(self, ransomNote: str, magazine: str) -> bool:
#         mag_map = {}
#         for char in magazine:
#             mag_map[char] = mag_map.get(char, 0) + 1    
#         note_map = {}
#         for char in ransomNote:
#             note_map[char] = note_map.get(char, 0) + 1 
#         for char in note_map:
#             have = mag_map.get(char, 0)
#             need = note_map[char]
#             if have < need:
#                 return False               
#         return True