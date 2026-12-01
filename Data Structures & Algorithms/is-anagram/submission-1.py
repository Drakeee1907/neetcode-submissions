class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False
        map = [0] * 26
        for i in range(0,len(s)):
            map[ord(s[i]) - ord('a')] += 1;
            map[ord(t[i]) - ord('a')] -= 1;
        for i in range(0,len(map)):
            if(map[i] != 0):
                return False
        return True