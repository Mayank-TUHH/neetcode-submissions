class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        fr = {}
        for i in nums:
            fr[i] = fr.get(i,0) + 1
        res = sorted(fr.items(),key = lambda x: x[1],reverse = True)
        res = res[:k]
        return list(map(lambda x:x[0],res))