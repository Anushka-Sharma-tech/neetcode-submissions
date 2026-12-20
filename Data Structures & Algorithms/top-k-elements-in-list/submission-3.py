class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        number={}
        bucket=defaultdict(list)
        res=[]
        for n in nums:
            number[n]=number.get(n,0)+1
        for num,freq in number.items():
            bucket[freq].append(num)
        for freq in range(len(nums),0,-1):
            for num in bucket[freq]:
                res.append(num)
                if len(res)==k:
                    return res
