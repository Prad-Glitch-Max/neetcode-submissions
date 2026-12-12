class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maximum=[]
        for i in range(len(prices)-1):
            for j in range(i,len(prices)):
                if prices[j]-prices[i]>0:
                    maximum.append(prices[j]-prices[i])
        if maximum:
            return max(maximum)
        else:
            return 0
        