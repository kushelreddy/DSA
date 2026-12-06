
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hash_map = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in hash_map:
                return [hash_map.get(diff), i]
            else:
                hash_map[num] = i

        return [-1, -1]

sol = Solution()
twoSum = sol.twoSum([3, 3], 6)
print(twoSum)