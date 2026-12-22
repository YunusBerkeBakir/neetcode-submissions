class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list = [ord(x) for x in s]
        t_list = [ord(y) for y in t]
        s_list.sort()
        t_list.sort()
        if s_list == t_list:
            return True
        else:
            return False
        