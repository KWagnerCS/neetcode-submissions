class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # hashtable for character counts for one string

        s_dict = {}
        for ch in s:
            if ch not in s_dict: s_dict[ch] = 0
            s_dict[ch] += 1
            

        t_dict = {}
        for ch in t:
            if ch in s_dict:
                if ch not in t_dict: t_dict[ch] = 0
                t_dict[ch] += 1
            else:
                return False
        
        return t_dict == s_dict