class Solution:
    def addBinary(self, a: str, b: str) -> str:
        la=len(a)-1
        lb=len(b)-1
        carry=0
        output=[]
        while la>=0 or lb>=0 or carry:
            res=carry
            if la >= 0:
                res += int(a[la])
                la -= 1
            if lb >= 0:
                res += int(b[lb])
                lb -= 1
            output.append(str(res % 2))
            carry = res // 2

        return "".join(output[::-1])

            


