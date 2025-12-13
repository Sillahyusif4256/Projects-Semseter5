## --- Problem 1: Tower of Hanoi (Recursion) ---

def tower_of_hanoi(n, source, destination, auxiliary):
    """
    Implements the Tower of Hanoi algorithm recursively.
    
    n: The number of disks.
    source: The starting peg (e.g., 'A').
    destination: The target peg (e.g., 'C').
    auxiliary: The spare peg (e.g., 'B').
    """
    
    # Base Case
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    
    # 1. Move n-1 disks from Source to Auxiliary
    tower_of_hanoi(n - 1, source, auxiliary, destination)
    
    # 2. Move the largest disk (n) from Source to Destination
    print(f"Move disk {n} from {source} to {destination}")
    
    # 3. Move the n-1 disks from Auxiliary to Destination
    tower_of_hanoi(n - 1, auxiliary, destination, source)

# Main execution block
if __name__ == "__main__":
    try:
        # Take input for the number of disks
        n_disks = int(input("Enter the number of disks for Tower of Hanoi (n): "))
        if n_disks < 1:
            raise ValueError
            
        print("\n--- Sequence of Moves ---")
        # Call the function with initial pegs A (Source), C (Destination), B (Auxiliary)
        tower_of_hanoi(n_disks, 'A', 'C', 'B')
        print("--- Puzzle Solved ---")
        
    except ValueError:
        print("Please enter a positive integer for the number of disks.")
       