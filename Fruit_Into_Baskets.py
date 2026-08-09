#Fruit Into Baskets
#  class Solution:
#     def totalFruit(self, fruits: List[int]) -> int:
#         low = 0
#         inte_map = {}
#         res = 0
        
#         for high in range(len(fruits)):
            
#             inte_in = fruits[high]
#             inte_map[inte_in] = inte_map.get(inte_in, 0) + 1
            
            
#             while len(inte_map) > 2:
#                 left_fruit = fruits[low]
#                 inte_map[left_fruit] -= 1
                
                
#                 if inte_map[left_fruit] == 0:
#                     del inte_map[left_fruit]
                
#                 low += 1
            
            
#             res = max(res, high - low + 1)
            
#         return res