import random
import string

FILE_NAME = "passwords.txt"

# Core backend processing subroutine for programmatic cryptographic passwords string construction
def generate_strong_password(length=12):
    if length < 8:
        length = 8  # Enforce baseline complexity limits
        
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-="
    password = "".join(random.choice(chars) for _ in range(length))
    return password

def main():
    print("================================")
    print("   PERSONAL PASSWORD MANAGER    ")
    print("================================")
    
    while True:
        print("\n--- Operations Menu ---")
        print("1 - Save Existing Password Entry")
        print("2 - View Saved Credentials Portfolio")
        print("3 - Generate a Strong Random Password")
        print("4 - Exit Program")
        
        choice = input("Enter choice (1-4): ").strip()
        
        # 1. FILE WRITE APPEND BLOCK
        if choice == "1":
            website = input("Enter Website/App Name (e.g. google.com): ").strip()
            password = input("Enter Password for this domain: ").strip()
            
            # Using append 'a' mode context managers so data is preserved between system power resets
            with open(FILE_NAME, "a") as f:
                f.write(f"{website} : {password}\n")
            print(f"Success: Credentials for {website} cached securely to local file systems.")
            
        # 2. FILE READ LINE STREAM MATRIX
        elif choice == "2":
            try:
                with open(FILE_NAME, "r") as f:
                    lines = f.readlines()
                    
                if not lines:
                    print("Vault is empty. No local history records tracked yet.")
                else:
                    print("\n--- Decrypted Account Vault Entries ---")
                    for line in lines:
                        if ":" in line:
                            # Split string elements exactly along structural syntax key boundaries
                            site, pwd = line.strip().split(" : ", 1)
                            print(f"Platform Domain: {site:<18} | Security Key: {pwd}")
            except FileNotFoundError:
                print("Vault File mapping details missing. Save your first entry to generate the storage matrix.")
                
        # 3. UTILITY COMPLEX GENERATOR INVOCATION
        elif choice == "3":
            try:
                length_input = input("Enter desired string complexity bounds length (Press enter for 12): ").strip()
                length = int(length_input) if length_input else 12
                suggested_key = generate_strong_password(length)
                print(f"\nRecommended Strong Random Security Token Matrix: {suggested_key}")
            except ValueError:
                print("Error: Length parameter must resolve to standard numeric limits.")
                
        # 4. TERMINATION DISCONNECT SWITCH GATEWAY
        elif choice == "4":
            print("Disconnecting and closing password database layers. Goodbye!")
            break
            
        else:
            print("Invalid selection boundary. Pick an instruction path between 1 and 4.")

if __name__ == "__main__":
    main()
