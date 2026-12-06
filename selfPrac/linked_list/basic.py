# basic Linked List
class Linked_List:
    def __init__(self, value = 0, next=None):
        self.value = value
        self.next =  next

a = Linked_List(10)
b = Linked_List(20)
c = Linked_List(30)

a.next = b
b.next = c

print(a.next.value)
print(b.next.value)
print(c.next)

print('\n')
class Node:
    def __init__(self, data):
        self.data = data  #store the value
        self.next = None   #pointer to the next node
    
class LinkedList:
    def __init__(self):
        self.head = None
    
    # insert at last
    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            print(f"New Node is: {self.head.data}")
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        print(f"Next Node is: {temp.next.data}")
        # print(temp.next.data)
        
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end= ' -> ')
            temp = temp.next
        print("None")

ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.display() 
        