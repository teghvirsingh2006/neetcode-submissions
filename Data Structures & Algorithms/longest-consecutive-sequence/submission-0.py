class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num = set(nums)
        l = 0
        for nu in num:
            if nu - 1 not in num:           
                length = 1
                while nu + length in num:   
                    length += 1
                l = max(l, length)          
        return l