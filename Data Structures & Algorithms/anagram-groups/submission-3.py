class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = {}
        for string in strs:
            key = "".join(sorted(string))
            anagram_map.setdefault(key, []).append(string)
        return list(anagram_map.values())
            
