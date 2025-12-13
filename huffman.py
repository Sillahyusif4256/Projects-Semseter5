import heapq

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # Custom comparison for the Min-Heap (based on frequency)
    def __lt__(self, other):
        return self.freq < other.freq

def huffman_encoding(frequencies):
    # Create leaf nodes and push to a Min-Heap
    min_heap = [Node(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(min_heap)
    
    # Step 2: Build the Huffman Tree
    while len(min_heap) > 1:
        # Extract the two nodes with the lowest frequency
        left = heapq.heappop(min_heap)
        right = heapq.heappop(min_heap)
        
        # Create a new internal node
        merged_freq = left.freq + right.freq
        merged_node = Node(None, merged_freq)
        merged_node.left = left
        merged_node.right = right
        
        # Push the new node back into the heap
        heapq.heappush(min_heap, merged_node)

    # The root of the final tree is the only node left in the heap
    root = min_heap[0]
    
    # Step 3: Generate the codes
    codes = {}
    def generate_codes(node, current_code=""):
        if node is None:
            return
        
        # If it's a leaf node, store the code
        if node.char is not None:
            codes[node.char] = current_code
            return
            
        # Recurse left (0) and right (1)
        generate_codes(node.left, current_code + "0")
        generate_codes(node.right, current_code + "1")

    generate_codes(root)
    return codes

if __name__ == "__main__":
    frequencies = {'a': 2, 'b': 4, 'c': 8, 'd': 16, 'e': 16}
    huffman_codes = huffman_encoding(frequencies)
    
    print("--- Huffman Codes ---")
    
    total_encoded_length = 0
    for char, code in huffman_codes.items():
        freq = frequencies[char]
        length = len(code)
        cost = freq * length
        total_encoded_length += cost
        print(f"Symbol '{char}': Code='{code}', Length={length}, Frequency={freq}, Cost={cost}")
        
    print("\nTotal Length of Encoded File:", total_encoded_length, "bits")