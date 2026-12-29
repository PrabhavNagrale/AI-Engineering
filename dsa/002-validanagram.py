# Pattern: sorting
# Idea: sort and compare
# Time: O(n log n)  Space: O(n)
# # Edge cases: different lengths / empty strings
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = s.strip()
        t = t.strip()
        if len(s) != len(t):
            return False
        return sorted(s) == sorted(t)
sol = Solution()
print(sol)
       
    