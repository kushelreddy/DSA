
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hash_set = set()

        for num in nums:
            if (num in hash_set):
                return True
            else:
                hash_set.add(num)
        return False

# Which data structure would you choose and why? 
# I choose has_set, because it provides looksups with amortised O(1) complexity. So it makes it efficient to check if a value already exists or not.




# How does it eliminate the inner loop?
# now we only need to visit an element once as we maintain a record of already visited elements.



# Why is the time complexity O(n) expected rather than guaranteed?
# because of hash_set. the amortisex time complexity for a lookup is O(1) but in asymptotically it could be O(n). Hence O(n) is expected but now guaranteed.


# What trade-off are you making compared with your brute-force solution?
# the main trade off that we are making here is space. we are traing space for time.

    def containsDuplicateBruteForce(self, nums: list[int]) -> bool:

        # time complexity = O(n²) as we will be looping through every element for each element
        # space complexity = O(1) as we won't be using any axuiliary space
        n = len(nums)
        if n < 2:
            return False
        
        for i, num in enumerate(nums):
            for j in range(i+1, n):
                if num == nums[j]:
                    return True
        return False




sol = Solution()
duplicatesExists = sol.containsDuplicateBruteForce([1, 3, 4])

print(duplicatesExists)

print(list(enumerate([1,2,3])))
