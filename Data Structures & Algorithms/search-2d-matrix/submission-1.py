class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row ,col = len(matrix) , len(matrix[0])
        top ,bot = 0 , row - 1
        while top <= bot:
            tar = (top + bot) // 2
            if target > matrix[tar][-1]:
                top = tar + 1
            elif target < matrix[tar][0]:
                bot = tar - 1
            else:
                break
        l , r = 0 , len(matrix[0]) - 1
        while l <= r:
            mid = l + ((r - l) // 2)
            if matrix[tar][mid] == target:
                return True
            elif matrix[tar][mid] > target:
                r = mid - 1
            else:
                l = mid + 1
        return False