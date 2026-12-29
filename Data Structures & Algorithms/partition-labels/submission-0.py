class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        n = len(s)
        last = {}
        for i in range(n):
            last[s[i]] = i
        res = []
        start = 0
        end = 0
        for i in range(n):
            end = max(end,last[s[i]])
            if i==end:
                res.append(end-start+1)
                start=i+1
        return res