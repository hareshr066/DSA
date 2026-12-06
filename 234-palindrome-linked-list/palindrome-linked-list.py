# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        last =head
        rr=[]
        while last:
            rr.append(last.val)
            last=last.next
        i,j=0,len(rr)-1
        print(rr)
        while i<j:
            if rr[i]!=rr[j]:
                 return False
            i+=1
            j-=1
        return True
        
        