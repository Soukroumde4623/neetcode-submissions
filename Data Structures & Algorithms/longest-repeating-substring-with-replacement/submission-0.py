class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_len = 0
        left = 0
        count = {}
        max_freq = 0
        
        for right in range(len(s)):

            char= s[right]
            count[char] = count.get(char, 0)+ 1
            max_freq = max(max_freq, count[char])
            
            #retrecir la fenettre
            if (right-left+1) - max_freq>k:
                count[s[left]]-=1
                left+=1

            max_len = max(max_len, right-left+1)
        return max_len


  
               


        