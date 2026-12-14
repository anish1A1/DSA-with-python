class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_at_first(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            print("added a node", self.head.data)
            return
        new_node.next = self.head
        self.head = new_node
        print("added a node", self.head.data)
        # This needs to be watched from youtube..
    def reverse(self):
        
        if self.head is None:
            print("No Elements to reverse")
            return
        current = self.head
        prev = None
        while current:
            new_node = current.next
            current.next = prev
            prev = current
            current = new_node
        self.head = prev
        return prev

    def display(self):
        if self.head is None:
            print('Add first to display')
            return
        temp = self.head
        
        while temp:
            print(temp.data, end=' -> ')
            temp = temp.next
        print('None')
            

# Create nodes manually

ll = LinkedList()
ll.insert_at_first(10)
ll.insert_at_first(20)
ll.insert_at_first(30)
ll.insert_at_first(5)

print("Before reversal:")
ll.display()

# Reverse
ll.reverse()

print("After reversal:")
ll.display()

print('\n')

