class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
         if len(nums1)>len(nums2):
            nums1, nums2 = nums2, nums1

         n, m = len(nums1),len(nums2)
         left, right = 0, n
         mid = (n+m+1) >> 1 
         inf_i =  float('-inf')
         inf= float('inf')
         while left <= right:

            i = ( left + right ) //2
            j = mid - i

            Aleft = inf_i if i==0 else nums1[i-1]
            Aright = inf if i==n else nums1[i]

            Bleft = inf_i if j==0 else nums2[j-1]
            Bright = inf if j==m else nums2[j]

            if Aleft <= Bright and Aright >= Bleft:
                if (n+m) & 1:
                    return float(max(Aleft, Bleft))
                return ( max(Aleft, Bleft)+ min(Aright,Bright))* 0.5  

            elif Aleft> Bright:
                    right = i-1
            else:
                    left= i+1    


