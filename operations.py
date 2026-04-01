import datetime
from write import save_products  # Ensure write.py exists with save_products function


def display_products(products):
    """
    Displays the list of products in a table format.
    If no products are available, it prints a message indicating so.

   
        products (list): A list of dictionaries where each dictionary represents a product.
    """
    if not products:
        print("No products available.")
        return

    headers = ["Product Name", "Brand", "Quantity", "Cost Price", "Selling Price", "Country"]
    table_data = [
        [
            p["Product Name"],
            p["Brand"],
            str(p["Quantity"]),
            f"Rs. {p['Cost Price']:.2f}",
            f"Rs. {p['Selling Price']:.2f}",
            p["Country"]
        ] for p in products
    ]

    cols = list(zip(*([headers] + table_data)))
    col_widths = [max(len(str(item)) for item in col) for col in cols]

    def format_row(row):
        return "| " + " | ".join(str(item).ljust(width) for item, width in zip(row, col_widths)) + " |"

    def separator():
        return "+-" + "-+-".join("-" * width for width in col_widths) + "-+"

    print("\nAvailable Products:\n")
    print(separator())
    print(format_row(headers))
    print(separator())
    for row in table_data:
        print(format_row(row))
    print(separator())


def perform_sale(products, file_path):
    """
    Handles the sale of products to a customer. Updates the stock and generates an invoice.

    
        products (list): A list of dictionaries where each dictionary represents a product.
        file_path (str): The file path to save the updated product stock.
    """
    customer_name = input("Enter customer name: ").strip()
    cart = []

    while True:
        product_name = input("\nEnter product name to buy (or 'done' to finish): ").strip()
        if product_name.lower() == "done":
            break

        product = next((p for p in products if p["Product Name"].lower() == product_name.lower()), None)
        if not product:
            print("Product not found.")
            continue

        try:
            quantity = int(input(f"Enter quantity to buy for {product['Product Name']}: "))
        except ValueError:
            print("Invalid quantity.")
            continue

        free_qty = quantity // 3  # Calculate free quantity (buy 3, get 1 free)
        total_deduct = quantity + free_qty

        if total_deduct > product["Quantity"]:
            print(f"Not enough stock. Available: {product['Quantity']}, Required (with free): {total_deduct}")
            continue

        product["Quantity"] -= total_deduct

        cart.append({
            "Product Name": product["Product Name"],
            "Brand": product["Brand"],
            "Quantity": quantity,
            "Free Quantity": free_qty,
            "Selling Price": product["Selling Price"],
            "Total Price": round(quantity * product["Selling Price"], 2)
        })

    if not cart:
        print("No products purchased.")
        print("\nThank you for visiting WeCare Store. Have a good day! 🌸\n")
        return

    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    invoice_name = f"sales_invoice_{customer_name.replace(' ', '_')}_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}.txt"

    with open(invoice_name, "w") as f:
        f.write(f"Customer: {customer_name}\nDate: {date}\n\n")
        f.write(f"{'Product':20}{'Brand':15}{'Qty':>5}{'Free':>6}{'Price':>10}{'Total':>10}\n")
        f.write("-" * 70 + "\n")
        total_amount = 0
        for item in cart:
            f.write(f"{item['Product Name']:20}{item['Brand']:15}{item['Quantity']:>5}"
                    f"{item['Free Quantity']:>6}{item['Selling Price']:>10.2f}{item['Total Price']:>10.2f}\n")
            total_amount += item["Total Price"]
        f.write("-" * 70 + "\n")
        f.write(f"{'TOTAL AMOUNT':>62} Rs. {total_amount:.2f}\n")

    print(f"\nInvoice generated: {invoice_name}")
    save_products(file_path, products)
    print("Stock updated.")
    print("\nThank you for visiting WeCare Store. Have a good day! 🌸\n")


def perform_restock(products, file_path):
    """
    Handles the restocking of products by a vendor. Updates the stock and generates a restock invoice.

    Args:
        products (list): A list of dictionaries where each dictionary represents a product.
        file_path (str): The file path to save the updated product stock.
    """
    vendor_name = input("Enter vendor/supplier name: ").strip()
    restock_items = []

    while True:
        product_name = input("\nEnter product name to restock (or 'done' to finish): ").strip()
        if product_name.lower() == "done":
            break

        try:
            quantity = int(input("Enter quantity to add: "))
            new_price = float(input("Enter cost price (enter same price if unchanged): "))
        except ValueError:
            print("Invalid input. Try again.")
            continue

        product = next((p for p in products if p["Product Name"].lower() == product_name.lower()), None)

        if product:
            product["Quantity"] += quantity
            product["Cost Price"] = new_price
            product["Selling Price"] = round(new_price * 2, 2)
        else:
            brand = input("Enter brand: ").strip()
            country = input("Enter country of origin: ").strip()
            product = {
                "Product Name": product_name,
                "Brand": brand,
                "Quantity": quantity,
                "Cost Price": new_price,
                "Country": country,
                "Selling Price": round(new_price * 2, 2)
            }
            products.append(product)

        restock_items.append({
            "Product Name": product_name,
            "Brand": product["Brand"],
            "Quantity": quantity,
            "Cost Price": new_price,
            "Total Price": round(quantity * new_price, 2)
        })

    if not restock_items:
        print("No products restocked.")
        return

    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    invoice_name = f"restock_invoice_{vendor_name.replace(' ', '_')}_{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}.txt"

    with open(invoice_name, "w") as f:
        f.write(f"Vendor: {vendor_name}\nDate: {date}\n\n")
        f.write(f"{'Product':20}{'Brand':15}{'Qty':>5}{'Cost Price':>15}{'Total':>12}\n")
        f.write("-" * 70 + "\n")
        total_cost = 0
        for item in restock_items:
            f.write(f"{item['Product Name']:20}{item['Brand']:15}{item['Quantity']:>5}"
                    f"{item['Cost Price']:>15.2f}{item['Total Price']:>12.2f}\n")
            total_cost += item["Total Price"]
        f.write("-" * 70 + "\n")
        f.write(f"{'TOTAL COST':>62} Rs. {total_cost:.2f}\n")

    print(f"\nRestock invoice generated: {invoice_name}")
    save_products(file_path, products)
    print("Stock updated.")
    print("Restock has been successful.")