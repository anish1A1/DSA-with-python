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