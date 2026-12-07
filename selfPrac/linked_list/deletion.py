
# deletion of Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        print(f"Added {temp.next.data} in LinkedList")
    
    def delete_at_end(self):
        if self.head is None:
            print("No element to remove!")
            return
        if self.head.next is None:
            print(f"Deleted {self.head.data} from Linked List")
            self.head.data = None
            return
        
        temp = self.head
        while temp.next.next:
            temp = temp.next
        print(f"Deleted {temp.next.data} from end.")
        temp.next = None

    def delete_at_begining(self):
        if self.head is None:
            print("List is empty, nothing to delete")
            return
        print(f'Deleted {self.head.data} from begining')
        
        self.head = self.head.next
    
    def delete_with_value(self, value):
        if self.head is None:
            print("List is empty, nothing to delete")
            return
        if self.head == value:
            self.head = self.head.next
            print(f'Deleted {self.head.data} after value')
            return
        temp = self.head
        while temp.next and temp.next.data != value:
            temp = temp.next
        if temp.next is None:
            print("Value not found in LL.")
            return
        temp.next = temp.next.next
        print(f"Deleted {value} from List")

    
    def display(self):
        if self.head is None:
            print("Nothing to display, list is empty.")
            return
        temp = self.head
        
        while temp:
            print(temp.data, end=' -> ')
            temp = temp.next
        print('None')   
        

ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)
ll.display()          # 10 -> 20 -> 30 -> 40 -> None

ll.delete_at_begining()  # Deleted 10
ll.display()              # 20 -> 30 -> 40 -> None

ll.delete_at_end()        # Deleted 40
ll.display()              # 20 -> 30 -> None

ll.delete_with_value(30)    # Deleted 30
ll.display()              # 20 -> None
