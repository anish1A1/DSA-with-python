"""
2. Add Two Numbers
Medium

You are given two non-empty linked lists representing two non-negative integers. The digits are stored in reverse order, and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list.

You may assume the two numbers do not contain any leading zero, except the number 0 itself.

 

Example 1:


Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8]
Explanation: 342 + 465 = 807.
Example 2:

Input: l1 = [0], l2 = [0]
Output: [0]
Example 3:

Input: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
Output: [8,9,9,9,0,0,0,1]
 

Constraints:

The number of nodes in each linked list is in the range [1, 100].
0 <= Node.val <= 9
It is guaranteed that the list represents a number that does not have leading zeros.
"""


class ListNode:
    def __init__(self, val = 0, next =None):
        self.val = val
        self.next = next
        
class Solution:
    def __init__(self):
        self.head = None
    
    def insert_beg(self, data):
        new_node = ListNode(data)
        new_node.next = self.head
        self.head =  new_node
        print(f"{self.head.val} added")
    
    def reverse(self):
        if self.head is None:
            print("Head is empty")
            return
        current = self.head
        prev = 0
        
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = current
    
    def add_two_LL(l1, l2):
        pass
    # Watch in Youtube reverse only takes (n) then again 0(n) in this function 
    
    # Will be doen this tommorow
    # Not done yesterday maybe tommorow