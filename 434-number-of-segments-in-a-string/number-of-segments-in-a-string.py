class Solution:
    def countSegments(self, s: str) -> int:
        ss=s.split()
        c=0
        tt=[]
        for i in ss:
            tt.append(i)
        for i in tt:
            c+=1

        print(tt)
        return c