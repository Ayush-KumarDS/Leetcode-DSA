class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        left = 0  # Tracks the position for the next non-zero element
        
        for right in range(len(nums)):
            if nums[right] != 0:
                # Swap the non-zero element with the element at the 'left' pointer
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
        return nums
        