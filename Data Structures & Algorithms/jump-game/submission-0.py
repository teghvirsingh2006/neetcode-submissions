class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n= len(nums)
        maxr=0
        for i in range (n):
            if i >maxr:
                return False
            maxr=max(maxr,i+nums[i])
            if maxr>=n-1:
                return True
        