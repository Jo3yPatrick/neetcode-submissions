class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0 

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        
        return k
        
"""
Example run:

nums = [3, 2, 2, 3]
Check if element != val: 2 != 3 is True. Prepare to write 2 at index k = 0.

Assign nums[k] = element: write 2 into nums[0].
List (nums) now becomes: nums = [2, 2, 2, 3]

eventually k will equal 2, so we return the first 2 postion of nums which will be [2, 2]
"""

        
