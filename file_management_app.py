import os

# 1. Function to create a fresh file using exclusive creation mode ('x')
def create_file(filename):
    try:
        # 'x' mode creates a file, failing if the file already exists
        with open(filename, 'x') as f:
            print(f"File '{filename}' created successfully!")
    except FileExistsError:
        print(f"Error: The file '{filename}' already exists!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# 2. Function to list all files and directories inside the current workspace folder
def view_all_files():
    files = os.listdir('.')
    if not files:
        print("No files found in the current directory.")
    else:
        print("\n--- Files in Directory ---")
        for file in files:
            print(file)

# 3. Function to delete/remove a specific file from disk storage 
def delete_file(filename):
    try:
        os.remove(filename)
        print(f"File '{filename}' has been deleted successfully!")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# 4. Function to open and read out full text data contents from a file
def read_file(filename):
    try:
        with open(filename, 'r') as f:
            content = f.read()
            print(f"\n--- Content of '{filename}' ---")
            print(content)
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# 5. Function to edit an existing file by appending new text content to the end
def edit_file(filename):
    try:
        # 'a' mode appends content to the end of the file without overwriting
        with open(filename, 'a') as f:
            content_to_add = input("Enter data to add = ")
            f.write(content_to_add + "\n")
            print(f"Content successfully added to '{filename}'!")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# 6. Main processing function driving the loop menu control interface
def main():
    while True:
        print("\n====================")
        print("FILE MANAGEMENT APP")
        print("====================")
        print("1 - Create a File")
        print("2 - View All Files")
        print("3 - Delete a File")
        print("4 - Read a File")
        print("5 - Edit a File")
        print("6 - Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            filename = input("Enter the file name to create = ")
            create_file(filename)
            
        elif choice == '2':
            view_all_files()
            
        elif choice == '3':
            filename = input("Enter the name of file you want to delete = ")
            delete_file(filename)
            
        elif choice == '4':
            filename = input("Enter file name to read = ")
            read_file(filename)
            
        elif choice == '5':
            filename = input("Enter file name to edit = ")
            edit_file(filename)
            
        elif choice == '6':
            print("Closing the app....")
            break
            
        else:
            print("Invalid Choice! Please enter a choice between 1 and 6.")

if __name__ == "__main__":
    main()
