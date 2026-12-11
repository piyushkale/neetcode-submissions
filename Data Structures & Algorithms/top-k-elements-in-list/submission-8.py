class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        D ={}

        for num in nums:
            if num not in D:
                D[num]=0
            D[num]+=1
        

        l= sorted(D.items(),key =lambda x:x[1],reverse=True)
        res=[]
        for i in range(k):
            res.append(l[i][0])

        return res
        