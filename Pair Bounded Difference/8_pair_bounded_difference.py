class Solution(object):
    def countPairsWithDiff(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        i, j = 0, 1
        count = 0
        n = len(nums)

        while i < n and j < n:
            if i == j:
                j += 1
                continue

            if nums[j] - nums[i] <= k:
                count += 1
                j += 1
            else:
                i += 1
        return count

# Example test
print(Solution().countPairsWithDiff([1,3,5,6,8,9,12], 3))  # Output: 4
