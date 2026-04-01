# Import necessary functions from other modules
from read import load_products  # Function to load products from a file
from operations import perform_sale, perform_restock  # Functions to handle sales and restocking
from operations import display_products  # Function to display products

# Load products from the specified file
file_path = "data.txt"  # Path to the file containing product data
products = load_products(file_path)  # Load products into a list of dictionaries

# Function to display the menu and handle user choices
def menu():
    """
    Displays a menu for the user to choose an action and performs the corresponding operation.
    The menu runs in a loop until the user chooses to exit.
    """
    while True:
        # Display menu options
        print("\n--- WeCare Store ---")
        print("1. Display Products")  # Option to display all available products
        print("2. Perform Sale")  # Option to handle a sale
        print("3. Perform Restock")  # Option to restock products
        print("4. Exit")  # Option to exit the program
        
        # Get user input for the menu choice
        choice = input("Choose an option: ")

        # Perform actions based on the user's choice
        if choice == "1":
            display_products(products)  # Call function to display products
        elif choice == "2":
            perform_sale(products, file_path)  # Call function to handle a sale
        elif choice == "3":
            perform_restock(products, file_path)  # Call function to restock products
        elif choice == "4":
            print("Exiting program...")  # Exit message
            break  # Exit the loop and terminate the program
        else:
            print("Invalid choice. Try again.")  # Handle invalid input

# Run the menu function to start the program
menu()