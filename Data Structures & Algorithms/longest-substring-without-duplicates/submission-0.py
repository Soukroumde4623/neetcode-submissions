class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left =0
        deja_visite= set()
        taille_max =0
        taille=0

        for right in range(len(s)):
         
            while left<=right and s[right] in deja_visite:
                  deja_visite.remove(s[left])
                  left+=1
                  taille-=1

            if s[right] not in deja_visite:

                taille+=1
                deja_visite.add(s[right])
                taille_max= max(taille_max, taille)

        return taille_max    
      

        