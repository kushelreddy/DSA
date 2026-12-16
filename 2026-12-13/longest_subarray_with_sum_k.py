
# Problem statement

# Given an integer array nums of size n and an integer k, 
# return the length of the longest contiguous subarray whose sum equals k.

# If no such subarray exists, return 0.

# The array can contain positive integers, negative integers, and zeros.

# Input: nums = [10, 5, 2, 7, 1, 9], k = 15
# Output: 4

class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
    
        ans, left_point, right_point = 0, 0, 0

        sum = 0

        for i, num in enumerate(nums):
            sum += num
            if sum == k:
                ans = right_point - left_point + 1
                left_point = i
            if sum <= 0:
                # reset the points
                left_point = i
                right_point = i
            else:
                right_point += 1
            print(sum)


        return ans

solution = Solution()

nums = [10, 5, 2, 7, 1, 9]
k = 15
ans = solution.longestSubarray(nums, k)

print(ans)