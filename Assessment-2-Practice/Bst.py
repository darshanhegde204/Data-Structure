class Node:
    def __init__(self,val):
        self.data=val
        self.right=None
        self.left=None

class Bst:
    def __init__(self):
        self.root=None

    def insert(self,new_node):
        new_node=Node(new_node)
        if self.root is None:
            self.root=new_node
            return
        temp=self.root
        while True:
            if new_node < temp.data:
                if temp.left is None:
                    temp.left=new_node
                    return
                temp=temp.left
            elif new_node> temp.data:
                if temp.right is None:
                    temp.right=new_node
                    return
                temp=temp.right
            else:
                print("Duplicate value not allowed")

    def search(self,val):
        temp=self.root
        while temp is not None:
            if temp.data==val:
                return True
            elif temp.data>val:
                temp=temp.left
            else:
                temp=temp.right
        return False


        
btree=Bst()
btree.insert(20)
print(btree.root)

