class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # put both into 1 array
        # if odd:
        #  return array[len(array) / 2] 
        # else:
        #  array[len(array) / 2] + array[len(array) / 2] - 1 / 2

        array = nums1 + nums2
        array.sort()
        if len(array) % 2 != 0: # if odd
            print("1: ", array[len(array) // 2])
            return array[len(array) // 2]
        else:
            print("2: ", array[len(array) // 2], (array[len(array) // 2] + array[(len(array) // 2) - 1]) / 2)
            return (array[len(array) // 2] + array[(len(array) // 2) - 1]) / 2