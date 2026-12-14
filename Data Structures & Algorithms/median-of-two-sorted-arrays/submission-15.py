class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        n, m = len(nums1), len(nums2)
        left, right = 0, n
        half = (n + m + 1) >> 1  # Décalage binaire plus rapide que // 2
        inf = float('inf')       # Évite de recréer les floats dans la boucle
        n_inf = float('-inf')

        while left <= right:
            i = (left + right) >> 1
            j = half - i
            
            Aleft = nums1[i - 1] if i else n_inf
            Aright = nums1[i] if i < n else inf
            Bleft = nums2[j - 1] if j else n_inf
            Bright = nums2[j] if j < m else inf

            if Aleft <= Bright and Bleft <= Aright:
                max_left = Aleft if Aleft > Bleft else Bleft  # Évite l'appel à max()
                if (n + m) & 1:  # Opération bit à bit plus rapide que % 2
                    return float(max_left)
                min_right = Aright if Aright < Bright else Bright  # Évite l'appel à min()
                return (max_left + min_right) * 0.5  # Multiplication plus rapide que / 2
            
            elif Aleft > Bright:
                right = i - 1
            else:
                left = i + 1
