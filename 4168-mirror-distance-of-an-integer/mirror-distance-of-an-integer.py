class Solution:
    def mirrorDistance(self, n: int) -> int:
        m=str(n)
        rev=m[::-1]
        print(rev)
        mm=int(rev)
        return abs(n-mm)
        