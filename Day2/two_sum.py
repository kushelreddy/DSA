# Problem 3 — Two Sum II

# 15 min

# LeetCode 167 · Medium · Two pointers
# Given a sorted array and a target, return the one-based indices of two elements whose sum equals the target.

# Examples

# [2, 7, 11, 15], target 9 → [1, 2]

# [-1, 0], target -1 → [1, 2]

# Requirements: O(n) time and O(1) auxiliary space. Explain why each pointer movement safely eliminates candidates.

class TwoPointers:

    def solve(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        left_pointer, right_pointer = 0, n-1
        while left_pointer < right_pointer:
            left_value = nums[left_pointer]
            right_value = nums[right_pointer]

            current_sum = left_value + right_value
            if (current_sum) == target:
                return [left_pointer+1, right_pointer+1]
            else:
                if current_sum > target:
                    # decrease right 
                    right_pointer -= 1
                else:
                    left_pointer += 1
                
        return [-1, -1]


two_pointer = TwoPointers()
ans = two_pointer.solve([0,0,1,0,0], 1)
print(ans)