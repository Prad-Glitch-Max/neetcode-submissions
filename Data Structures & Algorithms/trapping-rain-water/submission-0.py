class Solution:
    def trap(self, height: List[int]) -> int:
        max_left,max_right=[0],[0]
        maximum=height[0]
        total=0
        for i in range(1,len(height)):
            max_left.append(maximum)
            if height[i]>maximum:
                maximum=height[i]
        maximum=height[len(height)-1]
        for i in range(len(height)-2,-1,-1):
            max_right.append(maximum)
            if height[i]>maximum:
                maximum=height[i]
        max_right=max_right[::-1]
        for i in range(len(height)):
            minimum=(min(max_left[i],max_right[i]))-height[i]
            if minimum>0:
                total+=minimum
        return total
        