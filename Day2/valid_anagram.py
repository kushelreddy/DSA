# Problem 1 — Valid Anagram

# 8 min

# LeetCode 242 · Easy · Frequency counting

# Determine whether two strings contain exactly the same characters with the same frequencies.

# Examples

# s = "anagram", t = "nagaram" → True

# s = "aab", t = "abb" → False

# Requirements: Improve yesterday's sorting solution to expected O(n) time. 
# Implement the frequency counting manually before using Counter.


class ValidAnagramSolution:

    def solve(self, s: str, t: str) -> bool:
        
        s_len, t_len = len(s), len(t)
        # fail fast
        if s_len != t_len:
            return False
        
        ans = True

        frequency_map = {}
        
        for i in range(s_len):
            letter = s[i]
            frequency_map[letter] = frequency_map.get(letter, 0) + 1

        for i in range(t_len):
            letter = t[i]
            frequency_map[letter] = frequency_map.get(letter, 0) + 1

        for key in frequency_map:
            value = frequency_map.get(key)
            isOdd = (value % 2 != 0)
            if value is isOdd:
                return False

        return ans

sol = ValidAnagramSolution()
ans = sol.solve("madam", "adam")
print(ans)