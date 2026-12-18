"""
203. Remove Linked List Elements
Easy

Given the head of a linked list and an integer val, remove all the nodes of the linked list that has Node.val == val, and return the new head.

Example 1:

Input: head = [1,2,6,3,4,5,6], val = 6
Output: [1,2,3,4,5]

Example 2:

Input: head = [], val = 1
Output: []
Example 3:

Input: head = [7,7,7,7], val = 7
Output: []
 

Constraints:

The number of nodes in the list is in the range [0, 104].
1 <= Node.val <= 50
0 <= val <= 50
"""


class ListNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next
    
class Solution:
    def __init__(self):
        self.head = None
    
    def add_at_begining(self, data):
        new_node = ListNode(data)
        new_node.next = self.head
        self.head = new_node
        print(f"Inserted {self.head.value} at beginning")
        
    def remElements(self, val):
        dummy = ListNode(0, self.head)
        fast = dummy
        
        while fast.next:
            if fast.next.value == val:
                fast.next = fast.next.next
                # removing the value
            else:
                fast = fast.next
        self.head =  dummy.next
        return self.head
    
    def display(self):
        if self.head is None:
            print("Nothing to display, list is empty.")
            return
        temp = self.head
            
        while temp:
            print(temp.value, end=' -> ')
            temp = temp.next
        print("None")
    
sol = Solution()
for i in [1,2,6,3,4,5,6]: 
    sol.add_at_begining(i)
sol.display()
sol.remElements(6)
sol.display()


sol2 = Solution()
for i in [7,7,7,7,7]: 
    sol2.add_at_begining(i)
sol2.display()
sol2.remElements(7)
sol2.display()
