class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for string in strs:
            sorted_key = tuple(sorted(string))
            if sorted_key in group:
                group[sorted_key].append(string)
            else:
                group[sorted_key] = [string]
        return list(group.values())  
