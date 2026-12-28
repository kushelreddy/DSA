# Problem

# You are given a string s containing lowercase English letters.

# Return the length of the longest contiguous substring that contains no repeating characters.

# Example 1
# Input: s = "abcabcbb"
# Output: 3

# Example 2
# Input: s = "bbbbb"
# Output: 1


import utils.session
class Solution:

    def solve (self, s: str) -> int:
        ans = 0
        n = len(s)
        for i in range(n):
            if ans >= (n - i):
                return ans
            membership_set = set()
            for j in range(i, n):
                letter = s[j]
                if letter in membership_set:
                    length = j - i 
                    if length > ans:
                        ans = length
                    break
                else:
                    membership_set.add(letter)
                    if (j - i + 1) > ans:
                        ans = j - i + 1
        return ans

    def simplified_solution(self, s: str) -> int:
        ans = 0
        index_tracker = {}
        left_point = 0
        for index, letter in enumerate(s):
            if letter not in index_tracker or index_tracker.get(letter) < left_point:
                length = index - left_point + 1
                if length > ans:
                    ans = length
            else:
                left_point = index_tracker.get(letter) + 1
            index_tracker[letter] = index
        return ans

solution = Solution()
s = "pwwkew"
ans = solution.optmised_solution(s)
print(ans)