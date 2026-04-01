# write.py

def save_products(file_path, products):
    """
    Saves a list of product dictionaries to a file.
    Each product's details are written as a comma-separated line.

    Args:
        file_path (str): The path to the file where product data will be saved.
        products (list): A list of dictionaries, where each dictionary represents a product.
    """
    # Open the file in write mode
    with open(file_path, "w") as file:
        for product in products:
            # Write each product's details as a comma-separated line
            file.write(f"{product['Product Name']},{product['Brand']},{product['Quantity']},{product['Cost Price']},{product['Country']}\n")