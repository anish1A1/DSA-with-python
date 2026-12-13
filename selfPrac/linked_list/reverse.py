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
        ##to do
        pass 
    #   THIS WILLL BE done from the real working file of Linked List
        
        # Tommorow it will be donew for sure