class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        A=[]
        for i,num in enumerate(nums):
            A.append([num,i])
        l,r=0,len(nums)-1
        A.sort()
        while l<r:
            sum=A[l][0]+A[r][0]
            if sum>target:
                r-=1
            elif sum<target:
                l+=1
            else:
                return [min(A[l][1],A[r][1]),max(A[l][1],A[r][1])]