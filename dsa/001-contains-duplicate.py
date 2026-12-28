# Pattern: hashing
# Idea: set remembers seen numbers
# Time: O(n)  Space: O(n)
# Edge cases: duplicate / no duplicate / empty
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checknum = set()
        for i in nums:
            if i in checknum:
                return True
            else:
                checknum.add(i)
        return False