def place_order(customers_db, menu_catalog, customer_id, item_name, quantity):
    if customer_id not in customers_db:
        raise KeyError("Customer not found")

    if item_name not in menu_catalog:
        raise KeyError("Item not on menu")

    try:
        quantity = int(quantity)
        if quantity < 1:
            raise ValueError
    except:
        raise ValueError("Quantity must be positive integer")

    item_price = menu_catalog[item_name]["price"]
    total = quantity * item_price

    if customers_db[customer_id]["status"] == "Gold":
        total *= 0.9

    if customers_db[customer_id]["wallet"] < total:
        raise ValueError("Insufficient balance")

    customers_db[customer_id]["wallet"] -= total
    return float(total)


def run_delivery_batch(customers_db, menu_catalog, order_list):
    total_sales = 0.0
    failed_orders = 0

    for customer_id, item_name, quantity in order_list:
        try:
            cost = place_order(customers_db, menu_catalog, customer_id, item_name, quantity)
            total_sales += cost
        except Exception as e:
            print(f"Order Failed for {customer_id}: {e}")
            failed_orders += 1

    return {
        "total_sales": total_sales,
        "failed_orders": failed_orders
    }

menu = {
    "Burger": {"price": 10.0},
    "Pizza":  {"price": 15.0}
}
 
customers = {
    "C1": {"wallet": 20.0, "status": "Regular"},
    "C2": {"wallet": 50.0, "status": "Gold"}
}

orders = [
    ("C1", "Burger", 2),
    ("C2", "Pizza", 4),
    ("C3", "Salad", 1),
    ("C1", "Soda", 1),
    ("C1", "Burger", 0)
]

result = run_delivery_batch(customers, menu, orders)
print(result)