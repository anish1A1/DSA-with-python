"""
19. Remove Nth Node From End of List
Medium

Given the head of a linked list, remove the nth node from the end of the list and return its head.

Example 1:


Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]
Example 2:

Input: head = [1], n = 1
Output: []
Example 3:

Input: head = [1,2], n = 1
Output: [1]
 

Constraints:

The number of nodes in the list is sz.
1 <= sz <= 30
0 <= Node.val <= 100
1 <= n <= sz
 

Follow up: Could you do this in one pass?
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class NthNode:
    def __init__(self):
        self.data = None
    
    def add_val(self, value):
        new_data = ListNode(value)
        if self.data is None:
            self.data = new_data
            print(f"Inserted {self.data.val} as head (list was empty)")
            
            return
        temp = self.data
        while temp.next:
            temp = temp.next
        temp.next = new_data
        print(f"Inserted {temp.next.val} at end")
        

    def rem_nth_node(self, node_to_rem):
        if self.data is None:
            print("No data to remove, insert first")
            return
        # create a dummy node
        dummy = ListNode(0, self.data)
        fast = dummy
        slow = dummy
        
        for _ in range(node_to_rem):
            if not fast.next:  #Edge case, node_to_rem is > current LL
                print(f"Cannot remove {node_to_rem}th node: list is too short")
                return
            fast = fast.next
        
        while fast.next:
            slow = slow.next
            fast = fast.next
      
        slow.next = slow.next.next 
        self.data = dummy.next
        return self.data
        # since dummy.next points from start head.

    def display(self):
        if self.data is None:
            print("No data to display")
            return
        temp = self.data
        while temp:
            print(temp.val, end=' -> ')
            temp = temp.next
        print('None')

dumm = NthNode()
dumm.add_val(10)
dumm.add_val(20)
dumm.add_val(30)
dumm.display()
dumm.rem_nth_node(3)
dumm.display()




"""
def remove_nth_with_dummy(head, n):
    dummy = ListNode(0, head)  # dummy -> 10 -> 20 -> 30 -> None
    slow = dummy
    fast = dummy
    
    # Step 1: Move fast n steps ahead
    # n = 3: dummy -> 10 -> 20 -> 30 (fast lands on 30, NOT None!)
    for _ in range(n):
        fast = fast.next
        
    # Step 2: Move both until fast is at the last node (30)
    # Since fast is ALREADY at 30, fast.next is None, so this loop skips safely!
    while fast.next:
        slow = slow.next
        fast = fast.next
        
    # Step 3: Delete the target node
    # slow is still at dummy!
    # dummy.next (10) becomes dummy.next.next (20)
    slow.next = slow.next.next
    
    # Step 4: Return the new head (20)
    return dummy.next

"""
