class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        check_list = []
        for i in nums:
            if i in check_list:
                return True
            else:
                check_list.append(i)
        return False
            
            