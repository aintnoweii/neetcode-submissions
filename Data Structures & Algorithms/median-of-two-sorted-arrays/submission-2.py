class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        lenA, lenB = len(nums1), len(nums2)
        totalLen = lenA + lenB
        left = 0
        right = lenA 
        while left <= right:
            # middle represents the number of elems to choose from nums1
            middle = left + (right - left) // 2
            # number of elems to choose from nums2
            remainingElems = (totalLen // 2) - middle

            if remainingElems > lenB:
                left = middle + 1
                continue
            elif remainingElems < 0:
                right = middle - 1
                continue 

            maxA = float('-inf')
            maxB = float('-inf')
            minA = float('inf')
            minB = float('inf')

            if nums1:
                if middle == 0:
                    minA = nums1[middle]
                elif middle < lenA:
                    maxA = nums1[middle - 1]
                    minA = nums1[middle]
                # choose ALL elements of A
                else:
                    maxA = nums1[-1]

            if nums2:
                if remainingElems == 0:
                    minB = nums2[0]
                elif remainingElems == lenB:
                    maxB = nums2[-1]
                else:
                    maxB = nums2[remainingElems - 1]
                    minB = nums2[remainingElems]

            if max(maxA, maxB) <= min(minA, minB):
                # if even, get average btw max of left and min of right
                if totalLen % 2 == 0: 
                    return (max(maxA, maxB) + min(minA, minB))  / 2
                # else if odd, get min of right partitions
                else:
                    return min(minA, minB)
            if maxA > maxB:
                right = middle - 1
            else:
                left = middle + 1