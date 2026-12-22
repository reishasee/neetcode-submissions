class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count_ones = 0
        max_count = 0

        for n in nums:
            if n == 1:
                count_ones += 1
            else:
                if max_count < count_ones:
                    max_count = count_ones
                count_ones = 0

        if max_count < count_ones:
            max_count = count_ones
            
        return max_count
        