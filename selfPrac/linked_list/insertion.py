
# Insertion in Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_at_begining(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node #Now new_node will be self.head (the first node).
        print(f"Inserted {self.head.data} at begining")
        
    def insert_after_value(self, target, data):
        new_node = Node(data)
        if self.head.data == target:
            new_node.next = self.head.next
            self.head.next = new_node
            return
                
        temp = self.head
        while temp and temp.data != target:
            temp = temp.next
        if temp is None:
            print(f"Value {target} not found")
            return
        new_node.next = temp.next
        temp.next = new_node
    
    
    def insert_at_posn(self, position, data):
        new_node = Node(data)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            print(f"Inserted {data} at position {position}")
            return
        
        current_pos = 0
        temp = self.head
        while temp and current_pos < position - 1:
            temp = temp.next
            current_pos += 1
            
        if temp is None:
            print("Position out of Range")
            return
        new_node.next = temp.next
        temp.next = new_node
    
    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        print(f"Inserted {temp.next.data} at end")
        
    def display(self):
        if self.head is None:
            print("Nothing to display, list is empty.")
            return
        temp = self.head
    
        while temp:
            print(temp.data, end=' -> ')
            temp = temp.next
        print("None")

ll = LinkedList()
ll.insert_at_begining(10)   # 10 -> None
ll.insert_at_end(20)         # 10 -> 20 -> None
ll.insert_at_end(30)         # 10 -> 20 -> 30 -> None
ll.insert_after_value(20, 25) # 10 -> 20 -> 25 -> 30 -> None
ll.insert_at_posn(2, 15)  # 10 -> 20 -> 15 -> 25 -> 30 -> None
ll.display()