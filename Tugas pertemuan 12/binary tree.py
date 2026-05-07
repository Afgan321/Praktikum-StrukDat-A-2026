class Node:
    def __init__(self,data):
        self.data= data
        self.left= None
        self.right= None

class BinaryTree:
    def __init__(self):
        self.root = None

    def insert_root(self, data):
        self.root = Node(data)

    def insert_left(self, parent_node, data):
        if parent_node.left is None:
            parent_node.left = Node(data)
        else:
            new_node = Node(data)
            new_node.left = parent_node.left
            parent_node.left = new_node

    def insert_right(self, parent_node, data):
        if parent_node.right is None:
            parent_node.right = Node(data)
        else:
            new_node = Node(data)
            new_node.right = parent_node.right
            parent_node.right = new_node


def traverse_inorder(node):
    if node is not None:
        traverse_inorder(node.left)
        print(node.data, end=" - ")
        traverse_inorder(node.right)

def traverse_preorder(node):
    if node is not None :
        print(node.data, end=" - ")
        traverse_preorder(node.left)
        traverse_preorder(node.right)
        

def traverse_postorder(node):
    if node is not None:
        traverse_postorder(node.left)
        traverse_postorder(node.right)
        print(node.data, end=" - ")

def get_leaf_nodes(node):
    if node is None:
        return
    
    if node.left is None and node.right is None:
        print(node.data, end=" - ")
        return
    
    get_leaf_nodes(node.left)
    get_leaf_nodes(node.right)


tree = BinaryTree()

tree.insert_root('A')


#Left
tree.insert_left(tree.root, 'B')
tree.insert_left(tree.root.left, 'D')
tree.insert_right(tree.root.left, 'E')


#Right
tree.insert_right(tree.root, 'C')
tree.insert_right(tree.root.right, 'F')




print('SISTEM AUDIT DISTRIBUSI "CEPAT SAMPAI"')
print("======================================")
print("[INFO] Membangun Struktur Gudang...")
print("[INFO] Struktur berhasil dibuat.\n")

print("Hasil Audit")
print("1. Pre-Order:")
traverse_preorder(tree.root)

print("")
print("2. In-Order:")
traverse_inorder(tree.root)

print("")
print("3. Post-Order:")
traverse_postorder(tree.root)

print("")
print("[DATA] Gudang Ujung (Leaf Nodes):")
get_leaf_nodes(tree.root)
print("")
print("======================================")
print("Audit Selesai!")