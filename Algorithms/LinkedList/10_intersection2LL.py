"""
160. Intersection of Two Linked Lists
Solved
Easy
Topics
premium lock icon
Companies
Given the heads of two singly linked-lists headA and headB, return the node at which the two lists intersect. If the two linked lists have no intersection at all, return null.

For example, the following two linked lists begin to intersect at node c1:


The test cases are generated such that there are no cycles anywhere in the entire linked structure.

Note that the linked lists must retain their original structure after the function returns.

Custom Judge:

The inputs to the judge are given as follows (your program is not given these inputs):

intersectVal - The value of the node where the intersection occurs. This is 0 if there is no intersected node.
listA - The first linked list.
listB - The second linked list.
skipA - The number of nodes to skip ahead in listA (starting from the head) to get to the intersected node.
skipB - The number of nodes to skip ahead in listB (starting from the head) to get to the intersected node.
The judge will then create the linked structure based on these inputs and pass the two heads, headA and headB to your program. If you correctly return the intersected node, then your solution will be accepted.

 

Example 1:


Input: intersectVal = 8, listA = [4,1,8,4,5], listB = [5,6,1,8,4,5], skipA = 2, skipB = 3
Output: Intersected at '8'
Explanation: The intersected node's value is 8 (note that this must not be 0 if the two lists intersect).
From the head of A, it reads as [4,1,8,4,5]. From the head of B, it reads as [5,6,1,8,4,5]. There are 2 nodes before the intersected node in A; There are 3 nodes before the intersected node in B.
- Note that the intersected node's value is not 1 because the nodes with value 1 in A and B (2nd node in A and 3rd node in B) are different node references. In other words, they point to two different locations in memory, while the nodes with value 8 in A and B (3rd node in A and 4th node in B) point to the same location in memory.
Example 2:


Input: intersectVal = 2, listA = [1,9,1,2,4], listB = [3,2,4], skipA = 3, skipB = 1
Output: Intersected at '2'
Explanation: The intersected node's value is 2 (note that this must not be 0 if the two lists intersect).
From the head of A, it reads as [1,9,1,2,4]. From the head of B, it reads as [3,2,4]. There are 3 nodes before the intersected node in A; There are 1 node before the intersected node in B.
Example 3:


Input: intersectVal = 0, listA = [2,6,4], listB = [1,5], skipA = 3, skipB = 2
Output: No intersection
Explanation: From the head of A, it reads as [2,6,4]. From the head of B, it reads as [1,5]. Since the two lists do not intersect, intersectVal must be 0, while skipA and skipB can be arbitrary values.
Explanation: The two lists do not intersect, so return null.
 

Constraints:

The number of nodes of listA is in the m.
The number of nodes of listB is in the n.
1 <= m, n <= 3 * 104
1 <= Node.val <= 105
0 <= skipA <= m
0 <= skipB <= n
intersectVal is 0 if listA and listB do not intersect.
intersectVal == listA[skipA] == listB[skipB] if listA and listB intersect.
 

Follow up: Could you write a solution that runs in O(m + n) time and use only O(1) memory?
"""



from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next: Optional["ListNode"] = None


class LinkedList:
    def __init__(self):
        self.head: Optional[ListNode] = None

    def add_node(self, val: int) -> ListNode:
        new_node = ListNode(val)
        if self.head is None:
            self.head = new_node
            return new_node

        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        return new_node



class Solution:
    def __init__(self):
        self.head: Optional[ListNode] = None
        
        
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        if not headA or not headB:
            print("No headA or headB given")
            return
        
        pA = headA
        pB = headB
        
        while pA != pB:
            pA = headB if pA is None else pA.next
            pB = headA if pB is None else pB.next
        return pA
    


if __name__ == "__main__":
    solver = Solution()

    # --- Test Case 1: Intersecting Lists ---
    # Shared tail: 8 -> 4 -> 5
    shared = LinkedList()
    intersection_node = shared.add_node(8)
    shared.add_node(4)
    shared.add_node(5)

    # List A: 4 -> 1 -> (connects to shared 8)
    listA = LinkedList()
    listA.add_node(4)
    tailA = listA.add_node(1)
    tailA.next = intersection_node

    # List B: 5 -> 6 -> 1 -> (connects to shared 8)
    listB = LinkedList()
    listB.add_node(5)
    listB.add_node(6)
    tailB = listB.add_node(1)
    tailB.next = intersection_node

    result = solver.getIntersectionNode(listA.head, listB.head)
    print("Test 1 (Intersecting):", result.val if result else None)  # Output: 8
    print("Same object in memory?:", result is intersection_node)      # Output: True

    # --- Test Case 2: Non-Intersecting Lists ---
    listC = LinkedList()
    listC.add_node(2)
    listC.add_node(6)

    listD = LinkedList()
    listD.add_node(1)
    listD.add_node(5)

    result_none = solver.getIntersectionNode(listC.head, listD.head)
    print("Test 2 (No intersection):", result_none)                    # Output: None
    
    
"""
The while loop makes pA and pB swap tracks once they hit the end, which cancels out the length difference between the two lists so they land on the intersection at the exact same step.

What Those Two Lines Actually Do

python
pA = headB if pA is None else pA.next
pB = headA if pB is None else pB.next

This is just shorthand for an if / else block:
• If pA is still on a valid node: move one step forward (pA = pA.next).
• If pA just stepped off the end (pA is None): jump to the start of the other list (pA = headB).
(Notice it checks pA is None, NOT pA.next is None. That means pA actually lands on None for one step before jumping to headB.)

Step-by-Step Trace

Suppose List A has 2 unique nodes and List B has 3 unique nodes, and they join at node 8:
• List A: 4 -> 1 -> 8 -> 4 -> 5 -> None (length 5)
• List B: 5 -> 6 -> 1 -> 8 -> 4 -> 5 -> None (length 6)
Watch what happens at each step:

Step  pA position	pB position	What happened?
Start	4 (A)	5 (B)	Both start at their own heads
1	1 (A)	    6 (B)	Both move .next
2	8 (shared)	1 (B)	Both move .next
3	4 (shared)	8 (shared)	Both move .next
4	5 (shared)	4 (shared)	Both move .next
5	None	    5 (shared)	pA hits None; pB moves .next
6	5 (B)	    None	pA jumps to headB; pB hits None
7	6 (B)	    4 (A)	pA moves .next; pB jumps to headA
8	1 (B)	    1 (A)	Both are now 1 step away from 8!
9	8 (shared)	8 (shared)	pA is pB -> Loop stops!

Step-by-Step TraceExport to Sheets

Why It Always Aligns

• By Step 6, pA was 1 step ahead because List A was 1 node shorter.
• Jumping to the longer list (List B) forced pA to walk that extra node (5 -> 6 -> 1), letting pB catch up.
• If the lists never intersect, both pointers walk List A + None + List B + None—the exact same total steps—so they both hit None together on the final step and the loop exits cleanly.

"""
