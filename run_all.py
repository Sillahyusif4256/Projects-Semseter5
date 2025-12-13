import subprocess
import os
import sys 

# Define the order in which the scripts should run
# NOTE: The file for Problem 4 is now named 'dijkstra.py'
SCRIPTS_TO_RUN = [
    'hanoi.py', 
    'tree_traversals.py', 
    'huffman.py',        # File for Problem 3: Huffman Coding
    'dijkstra.py'        # Corrected file name for Problem 4: Dijkstra's Algorithm
]

OUTPUT_FILE = "project_output.txt"

def run_script(script_name):
    """
    Executes a single Python script using the subprocess module.
    It uses the same Python interpreter that is running this script.
    """
    print(f"\n--- Running {script_name} ---")
    
    try:
        # Use sys.executable to ensure we run the script with the correct Python interpreter
        command = [sys.executable, script_name]
        
        # subprocess.run executes the script
        result = subprocess.run(command, 
                                check=True, 
                                text=True, 
                                capture_output=False) 
        
        print(f"--- {script_name} finished successfully. ---")
        
    except subprocess.CalledProcessError as e:
        # Catches errors if the script itself fails 
        print(f"Error running {script_name}:")
        if e.stderr:
            # Print standard error output from the script
            print(e.stderr) 
        else:
            print(f"Script failed with return code {e.returncode}")
    except FileNotFoundError:
        # Catches error if Python interpreter is not found or the script file doesn't exist
        print(f"Error: Script file '{script_name}' not found. Check the file name and path.")
    except Exception as e:
        # Catches any other unexpected errors
        print(f" An unexpected error occurred while running {script_name}: {e}")

def main_runner():
    """
    Coordinates the execution of all project scripts and manages the output file.
    """
    # 1. Clear the old output file before starting
    if os.path.exists(OUTPUT_FILE):
        os.remove(OUTPUT_FILE)
        print(f"--- Cleared existing {OUTPUT_FILE}.")
    else:
        print(f"--- Starting fresh. {OUTPUT_FILE} will be created.")

    # 2. Run all scripts in sequence
    for script in SCRIPTS_TO_RUN:  
        run_script(script)
    
    print("\n\n")
    print(f"All scripts completed. Check '{OUTPUT_FILE}' for the final project output.")
    print("")


if __name__ == "__main__":
    main_runner()