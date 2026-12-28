# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        ans=None

        while(head!=None):
            temp=head
            head=head.next
            temp.next=ans
            ans=temp

        return ans

    def reorderList(self, head: Optional[ListNode]) -> None:
        if(head==None or head.next==None):
            return

        slow=head
        fast=head.next

        while(fast!=None and fast.next!=None):
            slow=slow.next
            fast=fast.next.next

        first=head
        second=slow.next
        slow.next=None
        second=self.reverseList(second)

        p1=first
        p2=second

        while p1 and p2:
        # Save the next nodes for both lists
            next_p1 = p1.next
            next_p2 = p2.next
            
            # Insert p2's node after p1
            p1.next = p2
            
            # Link p2's node to the rest of the first list
            if next_p1:
                p2.next = next_p1
            
            # Move pointers to the next pair of nodes
            p1 = next_p1
            p2 = next_p2



        
        



        