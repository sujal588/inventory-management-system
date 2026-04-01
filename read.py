# read.py

def load_products(file_path):
    """
    Reads product data from a file and loads it into a list of dictionaries.
    Each line in the file represents a product with its details separated by commas.
    
    Args:
        file_path (str): The path to the file containing product data.
    
    Returns:
        list: A list of dictionaries, where each dictionary represents a product.
    """
    products = []  # Initialize an empty list to store product details

    # Open the file in read mode
    with open(file_path, "r") as file:
        for line in file:
            # Split each line into parts based on commas
            parts = line.strip().split(",")
            
            # Ensure the line has exactly 5 parts (valid product data)
            if len(parts) == 5:
                # Create a dictionary for the product with its details
                product = {
                    "Product Name": parts[0],  # Name of the product
                    "Brand": parts[1],         # Brand of the product
                    "Quantity": int(parts[2]), # Quantity available (converted to integer)
                    "Cost Price": float(parts[3]),  # Cost price (converted to float)
                    "Country": parts[4],       # Country of origin
                    "Selling Price": round(float(parts[3]) * 2) # Selling price with 200% markup
                }
                # Add the product dictionary to the list
                products.append(product)
    
    # Return the list of products
    return products