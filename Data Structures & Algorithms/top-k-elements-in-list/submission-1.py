class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freq = [[]for i in range(len(nums) + 1)]
        count = {}
        for i in nums: 
            count[i] = 1 + count.get(i,0)
        for n,c in count.items():
            freq[c].append(n)
        for i in range(len(nums),0,-1):
            for j in freq[i]:
                res.append(j)
                if len(res) == k:
                    return res