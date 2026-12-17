"""
876. Middle of the Linked List
Easy
Given the head of a singly linked list, return the middle node of the linked list.

If there are two middle nodes, return the second middle node.

Example 1:
Input: head = [1,2,3,4,5]
Output: [3,4,5]
Explanation: The middle node of the list is node 3.

Example 2:
Input: head = [1,2,3,4,5,6]
Output: [4,5,6]
Explanation: Since the list has two middle nodes with values 3 and 4, we return the second one.
 
Constraints:
The number of nodes in the list is in the range [1, 100].
1 <= Node.val <= 100
"""

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def add_value(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        
        temp = self.head 
        while temp.next:
            temp = temp.next
        temp.next = new_node
        print(f"Added {data} in Linked List")
    
    def middlenode(self):
        # to approach with this problem use
        # two pointer's fast and slow algorithm
        
        fast = self.head
        slow = self.head
        
        while fast and fast.next:
            slow = slow.next 
            fast = fast.next.next
        print(slow.data)
        return slow


class_head = LinkedList()
class_head.add_value(10)
class_head.add_value(20)
class_head.add_value(30)
class_head.add_value(40)
class_head.add_value(50)
class_head.middlenode()