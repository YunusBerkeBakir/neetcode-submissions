import string
class Solution:
    def isPalindrome(self, s: str) -> bool:
        t = s.replace(" ","").upper()
        clean = t.translate(str.maketrans("", "", string.punctuation))

        if clean == clean[::-1]:
            return True
        else:
            return False
        