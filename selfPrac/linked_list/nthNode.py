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
        dummy = ListNode(0, self.data)
        fast = dummy
        slow = dummy

        for _ in range(node_to_rem):
            if not fast.next:
                print(f"Cannot remove {node_to_rem}th node: list is too short")
                return
            fast = fast.next

        while fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        self.data = dummy.next
        return self.data

    def display(self):
        if self.data is None:
            print("No data to display")
            return
        temp = self.data
        while temp:
            print(temp.val, end=" -> ")
            temp = temp.next
        print("None")


# --- Normal Testing ---
if __name__ == "__main__":
    ll = NthNode()

    # 1. Test removing from an empty list
    print("--- Test 1: Empty List ---")
    ll.rem_nth_node(1)

    # 2. Populate the list: 10 -> 20 -> 30 -> 40 -> 50 -> None
    print("\n--- Test 2: Adding Nodes ---")
    new_list = [10,20,30,40,50]
    for val in new_list:
        ll.add_val(val)
    ll.display()

    # 3. Test out-of-bounds removal (n > list length)
    print("\n--- Test 3: Out of Bounds (n=6) ---")
    ll.rem_nth_node(6)
    ll.display()

    # 4. Remove middle node (2nd from end -> removes 40)
    print("\n--- Test 4: Remove Middle (n=2) ---")
    ll.rem_nth_node(2)
    ll.display()  # Expected: 10 -> 20 -> 30 -> 50 -> None

    # 5. Remove tail node (1st from end -> removes 50)
    print("\n--- Test 5: Remove Tail (n=1) ---")
    ll.rem_nth_node(1)
    ll.display()  # Expected: 10 -> 20 -> 30 -> None

    # 6. Remove head node (3rd from end -> removes 10)
    print("\n--- Test 6: Remove Head (n=3) ---")
    ll.rem_nth_node(3)
    ll.display()  # Expected: 20 -> 30 -> None

    # 7. Remove remaining nodes until empty
    print("\n--- Test 7: Empty Out Remaining ---")
    ll.rem_nth_node(1)  # removes 30
    ll.rem_nth_node(1)  # removes 20
    ll.display()  # Expected: No data to display
