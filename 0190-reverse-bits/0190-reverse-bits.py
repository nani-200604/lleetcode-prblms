class Solution:
    def reverseBits(self, n: int) -> int:
        l=31
        r=0
        res=0
        while l>=r:
            if(n&(1<<r))!=0:
                res=res|(1<<l)
            if(n&(1<<l))!=0:
                res=res|(1<<r)
            l-=1
            r+=1
        return res
                          