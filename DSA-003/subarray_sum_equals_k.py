# Subarray Sum Equals K
# Difficulty: Medium

# Given an integer array nums and an integer k, 
# return the total number of contiguous, non-empty subarrays whose sum equals k.

# A subarray is a contiguous sequence of elements within an array.

# nums = [1, 1, 1]
# k = 2

# Output: 2

# nums = [1, 2, 3]
# k = 3

# Output: 2

# nums = [1, -1, 0]
# k = 0

# Output: 3

# nums = [0, 0, 0]
# k = 0

# Output: 6

class Solution:

    # def solve(self, nums: list[int], k: int) -> int:
    #     ans = 0
    #     n = len(nums)

    #     # brute force approach
    #     for i in range(n):
    #         sum = 0
    #         for j in range(i, n):
    #             sum += nums[j]
    #             if sum == k:
    #                 ans += 1

    #     return ans


    def solve(self, nums: list[int], k: int) -> int:
        ans, current_sum = 0, 0
        hash_map = {}
        for index, num in enumerate(nums):
            current_sum += num
            needed = (k - current_sum) * -1
            if needed in hash_map:
                ans += hash_map.get(needed)
            hash_map[current_sum] = hash_map.get(current_sum, 0) + 1
            if current_sum == k:
                ans += 1
        return ans


# solution = Solution()
# nums = [2, 1, -1, 3, 2]
# k = 3
# ans = solution.solve(nums, k)
# print(ans)

test_cases = [
    # Basic cases
    ([1, 2, 3], 5, 1),
    ([1, 1, 1], 2, 2),
    ([1, 2, 3], 3, 2),
    ([1, 2, 3], 6, 1),
    ([1, 2, 3], 10, 0),
    ([2, 3, 4, 1], 7, 1),

    # Single-element cases
    ([5], 5, 1),
    ([5], 3, 0),
    ([0], 0, 1),
    ([-5], -5, 1),
    ([2], 4, 0),
    ([1, 2], 3, 1),

    # Negative numbers
    ([1, -1, 0], 0, 3),
    ([-1, -1, 1], 0, 1),
    ([-1, -2, -3], -3, 2),
    ([-2, 3, 2], 3, 2),
    ([3, -2, 5, -1], 4, 1),
    ([1, -1, 1, -1, 1], 1, 6),
    ([1, -1, 1, -1], 0, 4),

    # Zeros and repeated prefix sums
    ([0, 0, 0], 0, 6),
    ([0, 0, 0, 0], 0, 10),
    ([0, 0, 0], 1, 0),
    ([0, 1, 0], 1, 4),
    ([0, 0, 5, 0, 0], 5, 9),
    ([2, 1, -1, 3, 2], 3, 4),
    ([0, 1, 0, -1, 0], 0, 7),

    # Overlapping subarrays
    ([1, 1, 1, 1], 2, 3),
    ([2, 2, 2, 2], 4, 3),
    ([3, 1, 2], 3, 2),
    ([3, 3, 3], 3, 3),
    ([1, 2, 1, 2, 1], 3, 4),
    ([2, -2, 2, -2], 2, 3),

    # Performance cases
    ([1] * 20000, 1, 20000),
    ([1] * 20000, 10000, 10001),
    ([1] * 20000, 20000, 1),
    ([0] * 20000, 0, 200010000),
    ([1, -1] * 10000, 0, 100000000),
    ([1000] * 20000, 10000000, 10001),
    ([-1000] * 20000, -10000000, 10001),
    ([1] * 20000, -1, 0),
]

solution = Solution()
passed = 0

for i, (nums, k, expected) in enumerate(test_cases, 1):
    actual = solution.solve(nums.copy(), k)

    if actual == expected:
        passed += 1
        print(f"TC{i:02d}: PASS")
    else:
        print(f"TC{i:02d}: FAIL")
        print(f"  nums     = {nums[:20]}")
        print(f"  length   = {len(nums)}")
        print(f"  k        = {k}")
        print(f"  Expected = {expected}")
        print(f"  Actual   = {actual}")

print("-" * 40)
print(f"Passed: {passed}/{len(test_cases)}")
print(f"Failed: {len(test_cases) - passed}")
print(f"Success rate: {passed / len(test_cases):.2%}")
