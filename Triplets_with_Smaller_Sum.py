# Triplets with Smaller Sum
# class Solution:
#     def countTriplets(self, sum, arr):
#         arr.sort()
#         count=0
#         i=0
#         n=len(arr)
#         for i in range(n-2):
#             j=i+1
#             k=n-1
#             while j<k:
#                 sum1=arr[i]+arr[j]+arr[k]
#                 if sum > sum1:
#                     count+=k-j
#                     j+=1
#                 else:
#                     k-=1
#         return count        