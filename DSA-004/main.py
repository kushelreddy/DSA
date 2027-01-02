# DSA-004

# You are given an integer array nums and an integer k.

# Return the maximum value in every contiguous subarray of size k, in their original order.

# nums = [1, 3, -1, -3, 5, 3, 6, 7]
# k = 3

# Output: [3, 3, 5, 5, 6, 7]


import heapq

from collections import deque
from time import perf_counter

class Solution:
    def brute_solve(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        ans = []
        for i in range ((n-k) + 1):
            current_max = nums[i]
            for j in range (i,i+k):
                current_element = nums[j]
                if current_element > curreent_max:
                    current_max = current_element
            ans.append(current_max)
                
        return ans

    # ---------------------------------------------

    def solve(self, nums: list[int], k: int) -> list[int]:
        ans = []
        n = len(nums)
        if n < k:
            return ans
        max_heap = [] # initialize a max heap
        # prep max_heap
        for i in range(0,k):
            heapq.heappush(max_heap, (-nums[i], i))
        # --------------
        start = 0
        for end in range(k,n):
            ans.append(-max_heap[0][0])
            remove_element = nums[start]
            if remove_element == -max_heap[0][0]:
                heapq.heappop(max_heap)
            start += 1
            heapq.heappush(max_heap, (-nums[end], end))

            while max_heap[0][1] < start:
                heapq.heappop(max_heap)

        ans.append(-max_heap[0][0])
        return ans

    def solve_with_deque(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        ans = []
        if k > n:
            return ans

        track_elements = deque()
        current_index = 0
        while current_index < n:
            current_element = nums[current_index]
            while len(track_elements) > 0 and track_elements[-1][0] < current_element:
                track_elements.pop()
            track_elements.append((current_element, current_index))
            
            if current_index >= k-1:
                while track_elements[0][1] < ((current_index - k) + 1):
                    track_elements.popleft()
                ans.append(track_elements[0][0])

            current_index += 1
        return ans




# solution = Solution()
# nums = []
# k = 3
# ans = solution.solve_with_deque(nums, k)
# print(ans)


test_cases = [
    # Basic cases
    ([1,3,-1,-3,5,3,6,7], 3, [3,3,5,5,6,7]),
    ([4,2,12,3,8], 2, [4,12,12,8]),
    ([8,3,5,2,7], 3, [8,5,7]),
    ([4,5,1,2], 2, [5,5,2]),
    ([9,1,2,3,4], 3, [9,3,4]),

    # Boundary conditions
    ([1], 1, [1]),
    ([-1], 1, [-1]),
    ([3,1,5,2], 1, [3,1,5,2]),
    ([3,1,5,2], 4, [5]),
    ([0], 1, [0]),
    ([1,2], 2, [2]),

    # Increasing and decreasing arrays
    ([1,2,3,4,5], 3, [3,4,5]),
    ([5,4,3,2,1], 3, [5,4,3]),
    ([1,2,3,4,5], 2, [2,3,4,5]),
    ([5,4,3,2,1], 2, [5,4,3,2]),

    # Duplicate elements
    ([4,4,4,4], 2, [4,4,4]),
    ([5,5,1,1], 2, [5,5,1]),
    ([1,5,5,1], 2, [5,5,5]),
    ([3,1,3,1,3], 3, [3,3,3]),
    ([7,7,7,1,1,1], 3, [7,7,7,1]),
    ([2,2,3,3,2,2], 2, [2,3,3,3,2]),

    # Negative numbers and zeros
    ([-4,-2,-7,-1], 2, [-2,-2,-1]),
    ([-5,-4,-3,-2,-1], 3, [-3,-2,-1]),
    ([-1,-2,-3,-4,-5], 3, [-1,-2,-3]),
    ([0,0,0,0], 2, [0,0,0]),
    ([-1,0,-2,0,-3], 2, [0,0,0,0]),
    ([-10000,10000,-10000], 2, [10000,10000]),

    # Tricky candidate removal cases
    ([9,1,1,1,1], 3, [9,1,1]),
    ([9,8,7,6,10], 4, [9,10]),
    ([10,1,2,3,4,5], 3, [10,3,4,5]),
    ([1,2,3,4,0,0,0], 3, [3,4,4,4,0]),
    ([8,7,6,5,9,1,2,3], 4, [8,9,9,9,9]),
    ([5,1,4,2,3], 3, [5,4,4]),
    ([1,9,2,8,3,7], 2, [9,9,8,8,7]),
]

solution = Solution()
passed = 0
start = perf_counter()

for i, (nums, k, expected) in enumerate(test_cases, 1):
    try:
        actual = solution.solve_with_deque(nums.copy(), k)

        if actual == expected:
            passed += 1
            print(f"TC{i:02d}: PASS")
        else:
            print(f"TC{i:02d}: FAIL")
            print(f"  nums     = {nums}")
            print(f"  k        = {k}")
            print(f"  Expected = {expected}")
            print(f"  Actual   = {actual}")

    except Exception as e:
        print(f"TC{i:02d}: ERROR")
        print(f"  {type(e).__name__}: {e}")

elapsed = perf_counter() - start

print("-" * 40)
print(f"Passed: {passed}/{len(test_cases)}")
print(f"Failed: {len(test_cases) - passed}")
print(f"Success rate: {passed / len(test_cases):.2%}")
print(f"Execution time: {elapsed:.6f} seconds")