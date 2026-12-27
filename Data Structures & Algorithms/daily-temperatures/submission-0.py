class Solution:
    def dailyTemperatures(self, temperature: List[int]) -> List[int]:
        n= len (temperature)
        res=[0]*n
        stack=[]
        for i in range (n):
            while stack and temperature[i]>temperature[stack[-1]]:
                prev=stack.pop()
                res[prev]=i-prev
            stack.append(i)
        return res