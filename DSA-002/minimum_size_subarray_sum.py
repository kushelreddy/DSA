

# Minimum Size Subarray Sum
# Given an array of positive integers nums and a positive integer target, 
# return the minimum length of a contiguous subarray whose sum is greater than or equal to target.

# If no such subarray exists, return 0.

class Solution():
    # time complexity: O(n²)
    # axilary space complexity: O(1)
    def solve_brute (self, nums: list[int], target: int) -> int :
        n = len(nums)
        ans = n+1

        for i in range(n):
            sum = 0
            for j in range(i, n):
                sum += nums[j]
                if sum >= target:
                    length = j - i + 1
                    if ans > length:
                        ans = length
                        break

        if ans > n:
            ans = 0
        return ans

    def solve_optimized(self, nums: list[int], target: int) -> int:
        n = len(nums)
        ans = n + 1

        left_point = 0

        current_sum = 0 
        for i, num in enumerate(nums):
            current_sum += num
            valid_window = (current_sum) >= target
            while valid_window and left_point <= i:
                # valid window
                length = i - left_point + 1
                # print(i, left_point)
                if ans > length:
                    ans = length
                left_point += 1
                current_sum -= nums[left_point-1]
                valid_window = current_sum >= target

        
        if ans > n:
            ans = 0
        return ans
        




solution = Solution()
nums = []
target = 11
brute_force = solution.solve_brute(nums, target)
optimized = solution.solve_optimized(nums, target)
print(brute_force, optimized)
