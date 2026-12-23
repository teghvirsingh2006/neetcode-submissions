class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count ={}
        for num in nums :
            count[num]=count.get(num,0)+1
        b=[[] for i in range (len(nums)+1)]
        for num , freq in count.items():
            b[freq].append(num)
        r=[]
        for i in range ((len(b))-1,0,-1):
            for num in b[i]:
                r.append(num)

                if len(r)==k:
                    return r
                