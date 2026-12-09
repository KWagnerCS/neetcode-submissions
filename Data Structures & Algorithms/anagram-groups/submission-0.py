class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output_list = []


        # make a hash table for each string, then compare them.

        anagram_map = {}
        for string in strs:
            sorted_string = "".join(sorted(string))
            anagram_map.setdefault(sorted_string, []).append(string)

        
        for anagram, string_list in anagram_map.items():
            output_list.append(string_list)
            
        return output_list
            
