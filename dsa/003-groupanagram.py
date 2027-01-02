from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        sortedwords =["".join(sorted(word))for word in strs]
        print(sortedwords)
        for word, key in zip(strs, sortedwords):
            if key not in group:
                group[key] = []
            group[key].append(word)  

        print(list(group.values()))
        
            

Solution().groupAnagrams(["car", "rac", "ease","esae"])
        