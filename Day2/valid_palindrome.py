# Problem 2 — Valid Palindrome

# 12 min

# LeetCode 125 · Easy · Two pointers

# Determine whether a string is a palindrome after ignoring non-alphanumeric characters and letter case.

# Examples

# "A man, a plan, a canal: Panama" → True

# "race a car" → False

# Requirements: O(n) time and O(1) auxiliary space under the problem's ASCII input constraints. 
#   Avoid constructing a cleaned or reversed copy of the entire string.

class ValidPalindromeSolution:

    @staticmethod
    def format_letter (s: str) -> str:
        return s.lower()

    @staticmethod
    def is_letter_invalid (s: str) -> bool:
        if (ord(s) > 96 and ord(s) < (96+27)):
            return False
        return True

    def solve (self, s:str) -> bool:
        ans, n = True, len(s)
        if n < 2: return ans
        left_pointer, right_pointer = 0, n-1
        while left_pointer <= right_pointer:
            current_left_letter = self.format_letter(s[left_pointer])
            while ((self.is_letter_invalid(current_left_letter) is True) and (left_pointer < right_pointer)):
                left_pointer += 1
                current_left_letter = self.format_letter(s[left_pointer])

            current_right_letter = self.format_letter(s[right_pointer])
            while ((self.is_letter_invalid(current_right_letter) is True) and (right_pointer > left_pointer)):
                right_pointer -= 1
                current_right_letter = self.format_letter(s[right_pointer])
            
            if current_left_letter != current_right_letter:
                return False

            left_pointer += 1
            right_pointer -= 1

        return True


solution = ValidPalindromeSolution()
ans = solution.solve("zaz")
print(ans)