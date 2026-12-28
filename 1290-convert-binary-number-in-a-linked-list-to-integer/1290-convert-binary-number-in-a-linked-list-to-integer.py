# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def getDecimalValue(self, head):
        t1 = head 
        ans = 0
        while (t1 != None):
            ans = ans*2 + t1.val
            t1 = t1.next
        return ans
        


        


        