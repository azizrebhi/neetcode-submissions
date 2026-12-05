class Solution:
    def countBits(self, n: int) -> List[int]:
        L=[0]
        for i in range(1,n+1):
            count=0
            temp=i
            while temp>0:
                if 1&temp==1:
                    count+=1
                temp=temp >> 1
            L.append(count)
        return L

