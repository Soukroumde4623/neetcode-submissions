class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left =0
        deja_visite= set()
        taille_max =0
    
        for right , char in enumerate(s):
         
            while char in deja_visite:
                  deja_visite.remove(s[left])
                  left+=1
        
            deja_visite.add(char)
            taille_max= max(taille_max, right-left+1)

        return taille_max    
      

        