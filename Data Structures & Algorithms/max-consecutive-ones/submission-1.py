class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        current_count = 0
        max_streak = 0
        for i in nums:
            if i == 1:
                current_count += 1
                max_streak = max(max_streak, current_count)
            else:
                current_count = 0
        return max_streak