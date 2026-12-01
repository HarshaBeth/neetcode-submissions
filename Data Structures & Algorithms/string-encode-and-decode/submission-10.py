class Solution:

    def encode(self, strs: List[str]) -> str:
        # Have the length of the word and a hash delimiter to show end of the number
        res = ""
        for word in strs:
            res += str(len(word)) + "#" + word
        
        return res

    def decode(self, s: str) -> List[str]:

        # e.g. 5#Hello5#World
        res = []
        l = 0
        r = 0

        while r < len(s):
            if s[r] == "#":
                length = int(s[l:r])
                word = s[r+1: r+1+length]
                res.append(word)
                l = r+1+length
                r = r+1+length
                continue
            
            r += 1
        
        return res
