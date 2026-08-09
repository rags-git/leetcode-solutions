# 202. Happy Number
# class Solution:
#     def get_next(self, number: int) -> int:
#         total_sum = 0
#         while number > 0:
#             digit = number % 10
#             total_sum += digit ** 2
#             number //= 10
#         return total_sum  

#     def isHappy(self, n: int) -> bool:       
#         slow = n 
#         fast = self.get_next(n)
        
#         while fast != 1 and slow != fast:
#             slow = self.get_next(slow)
#             fast = self.get_next(self.get_next(fast))
            
#         return fast == 1
