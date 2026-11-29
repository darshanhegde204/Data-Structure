class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class stack:
    def __init__(self):
        self.top=None

    def isempty(self):
        return self.top is None

    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp=self.top
            print("Poped Node is ", temp.data)
            self.top=self.top.next
            temp=None

    def display(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp=self.top
            print("Stack Element")
            while temp:
                print(temp.data)
                temp=temp.next

    def revers(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp=self.top
            while temp:
                s1.push(Node(temp.data))
                temp=temp.next

s=stack()
s1=stack()
s.push(Node(10))
s.push(Node(20))
s.push(Node(30))
s.push(Node(40))
s.pop()
s.display()
s.revers()
print("\nAfter reverse")
s1.display()