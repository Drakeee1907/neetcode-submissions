class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        preEle = {}
        for i,n in enumerate(nums):
            diff = target - n
            if diff in preEle:
                return [preEle[diff],i]
            preEle[n] = i