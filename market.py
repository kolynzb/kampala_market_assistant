# Kampala Market Assistant
# Week 1 Assignment: Python & Git Foundations

# Part 1: Store Item Information using Variables and a Dictionary
produce = {
    "mango": {
        "price": 2500,
        "stock": 15
    },
    "orange": {
        "price": 1800,
        "stock": 20
    },
    "banana": {
        "price": 1200,
        "stock": 25
    }
}

# Store a Shopping List using a List
shopping_list = ["mango", "banana", "apple", "orange"]

# Part 2: Using Control Flow to Process the Shopping List
print("=== Processing Shopping List (Part 2) ===")

# Initialize a Total Cost Variable
total_cost = 0

# Loop Through the Shopping List
for item in shopping_list:
    # Check Stock and Calculate Cost
    if item in produce:
        print(f"Adding {item} to the cart.")
        total_cost += produce[item]["price"]
    else:
        print(f"Sorry, we are out of stock for {item}.")

# Print the Final Bill
print(f"Your total bill is: UGX {total_cost}")

print("\n" + "="*50 + "\n")

# Part 3: Creating a Reusable Function
def calculate_bill(produce_items, customer_list):
    """
    Calculate the total bill for items in the customer's shopping list.
    
    Args:
        produce_items (dict): Dictionary containing produce information
        customer_list (list): List of items the customer wants to buy
    
    Returns:
        int: Total cost of available items
    """
    total_cost = 0
    
    # Loop through the customer's shopping list
    for item in customer_list:
        # Check if item exists in produce
        if item in produce_items:
            print(f"Adding {item} to the cart.")
            total_cost += produce_items[item]["price"]
        else:
            print(f"Sorry, we are out of stock for {item}.")
    
    return total_cost

# Call the Function
print("=== Using Function (Part 3) ===")
final_bill = calculate_bill(produce, shopping_list)
print(f"Your total bill is: UGX {final_bill}")

print("\n" + "="*50 + "\n")

# Bonus Challenge: Enhanced function with stock checking
def calculate_bill_with_stock(produce_items, customer_list):
    """
    Calculate the total bill with stock checking.
    
    Args:
        produce_items (dict): Dictionary containing produce information
        customer_list (list): List of items the customer wants to buy
    
    Returns:
        int: Total cost of available items in stock
    """
    total_cost = 0
    
    for item in customer_list:
        if item in produce_items:
            # Check if item is in stock
            if produce_items[item]["stock"] > 0:
                print(f"Adding {item} to the cart.")
                total_cost += produce_items[item]["price"]
            else:
                print(f"Sorry, {item} is currently out of stock.")
        else:
            print(f"Sorry, we are out of stock for {item}.")
    
    return total_cost

# Test with an item that has 0 stock
produce_with_zero_stock = produce.copy()
produce_with_zero_stock["mango"]["stock"] = 0

print("=== Bonus Challenge: With Stock Checking ===")
bonus_bill = calculate_bill_with_stock(produce_with_zero_stock, shopping_list)
print(f"Your total bill is: UGX {bonus_bill}")
