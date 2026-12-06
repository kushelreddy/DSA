
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        s_len = len(s)
        t_len = len(t)

        if s_len != t_len:
            return False


        sorted_s = "".join(sorted(s))
        sorted_t = "".join(sorted(t))


        for i in range(s_len):
            if sorted_s[i] != sorted_t[i]:
                return False

        return True

sol = Solution()
isAnagram = sol.isAnagram("rat", "cat")
print(isAnagram)