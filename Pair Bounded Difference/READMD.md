# Count Pairs with Sum Less Than Target

## 📘 Problem Statement
Given a 0-indexed integer array `nums` of length `n` and an integer `target`,  
return the number of pairs `(i, j)` where `0 <= i < j < n` and `nums[i] + nums[j] < target`.

---

## 🔹 Examples

### Example 1
**Input:**  
`nums = [-1,1,2,3,1], target = 2`  
**Output:**  
`3`  

**Explanation:** Valid pairs are:  
- (0,1) → -1 + 1 = 0 < 2  
- (0,2) → -1 + 2 = 1 < 2  
- (0,4) → -1 + 1 = 0 < 2  

---

### Example 2
**Input:**  
`nums = [-6,2,5,-2,-7,-1,3], target = -2`  
**Output:**  
`10`  

---

## 🛠️ Approaches

### 1. Brute Force
Check all pairs `(i, j)` with nested loops.

```python
class Solution(object):
    def countPairs_bruteforce(self, nums, target):
        count = 0
        n = len(nums)
        for i in range(n):
            for j in range(i+1, n):
                if nums[i] + nums[j] < target:
                    count += 1
        return count


Time Complexity: O(n²)

Space Complexity: O(1)

### 2. Two Pointer (Optimal Solution)

class Solution(object):
    def countPairs(self, nums, target):
        nums.sort()
        i, j = 0, len(nums) - 1
        count = 0

        while i < j:
            if nums[i] + nums[j] < target:
                count += (j - i)
                i += 1
            else:
                j -= 1
        return count


