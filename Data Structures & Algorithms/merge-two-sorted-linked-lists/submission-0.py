# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        one = list1
        two = list2
        result = ListNode(0)
        dummy = result
        

        while one and two:
            if one.val <= two.val:
                dummy.next = one
                one = one.next
                dummy = dummy.next
            elif one.val >= two.val:
                dummy.next = two
                two = two.next
                dummy = dummy.next
        if one:
            dummy.next = one
        else:
            dummy.next = two

        return result.next
                