class Solution:

    def encode(self, strs: List[str]) -> str:
        enc = ""
        for val in strs:
            enc += str(len(val))
            enc += "-"
            enc += val
        return enc     

    def decode(self, s: str) -> List[str]:
        l = 0
        j = 0
        dec = []
        while l < len(s):
            j = l
            while s[j] != "-":
                j += 1
            lent = int(s[l : j])
            start = j + 1
            end = start + lent
            l = end
            dec.append(s[start : end])
    
            
        return dec

            

