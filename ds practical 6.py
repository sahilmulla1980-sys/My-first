Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> class CNode:
...     def __init__(self, data):
...         self.data = data
...         self.next = None
... 
... 
... class CircularLinkedList:
...     def __init__(self):
...         self.head = None
... 
...     def insert_at_end(self, data):
...         new_node = CNode(data)
...         if self.head is None:
...             self.head = new_node
...             new_node.next = self.head
...             return
...         temp = self.head
...         while temp.next != self.head:
...             temp = temp.next
...         temp.next = new_node
...         new_node.next = self.head
... 
...     def insert_at_beginning(self, data):
...         new_node = CNode(data)
...         if self.head is None:
...             self.head = new_node
...             new_node.next = self.head
...             return
...         temp = self.head
...         while temp.next != self.head:
...             temp = temp.next
...         temp.next = new_node
...         new_node.next = self.head
...         self.head = new_node
... 
...     def delete(self, key):
...         if self.head is None:
...             return
...         temp = self.head
...         prev = None
...         while True:
...             if temp.data == key:
...                 if prev:
...                     prev.next = temp.next
...                 else:
...                     # deleting head node
...                     last = self.head
...                     while last.next != self.head:
                        last = last.next
                    if self.head == self.head.next:  # only one node
                        self.head = None
                        return
                    last.next = self.head.next
                    self.head = self.head.next
                return
            prev = temp
            temp = temp.next
            if temp == self.head:
                break

    def display(self):
        if self.head is None:
            print("List is empty")
            return
        temp = self.head
        while True:
            print(temp.data, end=" -> ")
            temp = temp.next
            if temp == self.head:
                break
        print("(head)")


# Example usage:
cll = CircularLinkedList()
cll.insert_at_end(10)
cll.insert_at_end(20)
cll.insert_at_beginning(5)
cll.display()  # 5 -> 10 -> 20 -> (head)
cll.delete(10)
