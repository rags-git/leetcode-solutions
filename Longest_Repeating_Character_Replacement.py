# Longest Repeating Character Replacement
# class Solution:
#     def characterReplacement(self, s: str, k: int) -> int:
#         n = len(s)
#         arr = [0] * 256
#         low = 0
#         res = float('-inf')

#         for high in range(n):
        #     arr[ord(s[high])] += 1
        #     maxcnt = max(arr)
        #     length = high - low + 1
        #     diff = length - maxcnt

        #     while diff > k:
        #         arr[ord(s[low])] -= 1
        #         low += 1
        #         maxcnt = max(arr)
        #         length = high - low + 1
        #         diff = length - maxcnt

        #     length = high - low + 1
        #     res = max(res, length)

        # return res