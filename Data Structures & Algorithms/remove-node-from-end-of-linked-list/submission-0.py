# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        temp=head

        while(n>=0):
            if(n==0 and temp==None):
                return head.next
            temp=temp.next
            n-=1

        ans=head

        while(temp!=None):
            ans=ans.next
            temp=temp.next

        temp=ans.next.next
        ans.next=temp

        return head