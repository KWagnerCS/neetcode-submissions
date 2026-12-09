class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        


        # make a hash table for each string, then compare them.

        anagram_map = {}
        for string in strs:
            sorted_string = "".join(sorted(string))
            anagram_map.setdefault(sorted_string, []).append(string)

        
        return list(anagram_map.values())
            
