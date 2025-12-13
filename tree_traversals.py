from collections import deque

## --- Node Class to Build the Tree ---
class Node:
    """A single node in a binary tree."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

## --- Traversal Implementations ---

# a. Pre-order: Root -> Left -> Right
def pre_order(node):
    if node:
        print(node.key, end=" ") 
        pre_order(node.left)
        pre_order(node.right)

# b. In-order: Left -> Root -> Right
def in_order(node):
    if node:
        in_order(node.left)
        print(node.key, end=" ") 
        in_order(node.right)

# c. Post-order: Left -> Right -> Root
def post_order(node):
    if node:
        post_order(node.left)
        post_order(node.right)
        print(node.key, end=" ") 

# d. Level-order (BFS)
def level_order(root):
    if root is None:
        return
    
    queue = deque([root]) 
    
    while queue:
        node = queue.popleft()
        print(node.key, end=" ")
        
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

# Main execution block
if __name__ == "__main__":
    
    # --- STEP 1: Define the Tree Structure ---
    # **NOTE:** Modify this structure to match the tree provided in your project image.
    # (Example Structure: 1-2, 1-3, 2-4, 2-5, 3-6, 3-7)
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.left.left = Node(8)
    root.left.right = Node(5)
    root.right.left = Node(6)
    root.right.right = Node(7)
    
    # --- STEP 2: Perform and Display Traversals ---
    
    print("--- Binary Tree Traversals ---")
    
    print("\na. Pre-order Traversal (Root -> Left -> Right):")
    pre_order(root)
    
    print("\nb. In-order Traversal (Left -> Root -> Right):")
    in_order(root)
    
    print("\nc. Post-order Traversal (Left -> Right -> Root):")
    post_order(root)
    
    print("\nd. Level-order Traversal (Breadth-First Search):")
    level_order(root)
    print() 