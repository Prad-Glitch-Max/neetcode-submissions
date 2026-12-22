class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        matrix_1d=[]
        for sub_arr in matrix:
            matrix_1d.extend(sub_arr)
        l,r=0,len(matrix_1d)-1
        while l<=r:
            mid=(l+r)//2
            if matrix_1d[mid]==target:
                return True
            elif matrix_1d[mid]<target:
                l=mid+1
            else:
                r=mid-1
        return False