"""
Supermarket Billing System
Run this script to create and print a supermarket bill.
"""

from datetime import datetime

# ── Product catalog (name: price per unit) ──────────────────────────────────
CATALOG = {
    "apple":        {"price": 120.00, "unit": "kg"},
    "banana":       {"price":  80.00, "unit": "dozen"},
    "milk":         {"price": 180.00, "unit": "liter"},
    "bread":        {"price": 150.00, "unit": "loaf"},
    "eggs":         {"price": 280.00, "unit": "dozen"},
    "rice":         {"price": 200.00, "unit": "kg"},
    "sugar":        {"price": 130.00, "unit": "kg"},
    "butter":       {"price": 320.00, "unit": "pack"},
    "cheese":       {"price": 450.00, "unit": "pack"},
    "chicken":      {"price": 680.00, "unit": "kg"},
    "orange juice": {"price": 250.00, "unit": "bottle"},
    "pasta":        {"price": 160.00, "unit": "pack"},
    "tomato":       {"price":  90.00, "unit": "kg"},
    "potato":       {"price":  60.00, "unit": "kg"},
    "onion":        {"price":  50.00, "unit": "kg"},
}

TAX_RATE   = 0.08   # 8% tax
STORE_NAME = "FreshMart Supermarket"
STORE_ADDR = "123 Main Street, Colombo"
STORE_PHONE= "+94 11 234 5678"

WIDTH = 48   # receipt width (characters)


# ── Helpers ──────────────────────────────────────────────────────────────────

def separator(char="-"):
    return char * WIDTH

def center(text):
    return text.center(WIDTH)

def line_item(name, qty, unit, price, total):
    """Format a single bill line."""
    desc = f"{name.title()} ({qty} {unit})"
    amt  = f"Rs. {total:,.2f}"
    gap  = WIDTH - len(desc) - len(amt)
    return f"{desc}{' ' * max(gap, 1)}{amt}"


# ── Core functions ────────────────────────────────────────────────────────────

def show_catalog():
    print(separator("="))
    print(center("AVAILABLE PRODUCTS"))
    print(separator("="))
    print(f"{'No.':<5}{'Item':<20}{'Price':<15}{'Unit'}")
    print(separator("-"))
    for i, (name, info) in enumerate(CATALOG.items(), 1):
        print(f"{i:<5}{name.title():<20}Rs. {info['price']:<10.2f}{info['unit']}")
    print(separator("="))


def get_cart():
    """Interactive loop to collect items from the customer."""
    cart = []
    print("\nEnter items (type 'done' when finished, 'list' to see catalog):\n")

    while True:
        item_input = input("  Item name : ").strip().lower()

        if item_input == "done":
            break
        if item_input == "list":
            show_catalog()
            continue
        if item_input not in CATALOG:
            print(f"  ⚠  '{item_input}' not found. Try 'list' to see products.\n")
            continue

        try:
            qty = float(input(f"  Quantity  : "))
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("  ⚠  Invalid quantity. Please enter a positive number.\n")
            continue

        info  = CATALOG[item_input]
        total = round(qty * info["price"], 2)
        cart.append({
            "name":  item_input,
            "qty":   qty,
            "unit":  info["unit"],
            "price": info["price"],
            "total": total,
        })
        print(f"  ✔  Added: {item_input.title()} × {qty} = Rs. {total:,.2f}\n")

    return cart


def calculate_bill(cart):
    subtotal   = sum(item["total"] for item in cart)
    tax_amount = round(subtotal * TAX_RATE, 2)
    grand_total= round(subtotal + tax_amount, 2)
    return subtotal, tax_amount, grand_total


def print_receipt(cart, customer_name="Valued Customer"):
    if not cart:
        print("\n  No items in cart. Bill not generated.\n")
        return

    subtotal, tax, grand_total = calculate_bill(cart)
    now = datetime.now()

    print("\n" + separator("="))
    print(center(STORE_NAME))
    print(center(STORE_ADDR))
    print(center(STORE_PHONE))
    print(separator("-"))
    print(center(f"Date : {now.strftime('%d %b %Y')}"))
    print(center(f"Time : {now.strftime('%I:%M %p')}"))
    print(center(f"Cashier: Cashier #1"))
    print(separator("="))
    print(center(f"Customer: {customer_name}"))
    print(separator("-"))
    print(f"{'Item':<30}{'Amount':>18}")
    print(separator("-"))

    for item in cart:
        print(line_item(item["name"], item["qty"], item["unit"],
                        item["price"], item["total"]))

    print(separator("-"))
    subtotal_line = f"Subtotal:"
    print(f"{subtotal_line:<30}Rs. {subtotal:>12,.2f}")
    print(f"{'Tax (8%):':<30}Rs. {tax:>12,.2f}")
    print(separator("="))
    print(f"{'TOTAL:':<30}Rs. {grand_total:>12,.2f}")
    print(separator("="))
    print(center("Thank you for shopping at FreshMart!"))
    print(center("Please come again  ★"))
    print(separator("="))


# ── Entry point ───────────────────────────────────────────────────────────────

def main():
    print("\n" + separator("="))
    print(center(STORE_NAME))
    print(center("Billing System"))
    print(separator("="))

    customer = input("\nCustomer name (press Enter to skip): ").strip()
    if not customer:
        customer = "Valued Customer"

    show_catalog()
    cart = get_cart()
    print_receipt(cart, customer)

    # Optional: save receipt to file
    save = input("\nSave receipt to file? (y/n): ").strip().lower()
    if save == "y":
        filename = f"receipt_{now_safe()}.txt"
        with open(filename, "w") as f:
            import sys, io
            old_stdout = sys.stdout
            sys.stdout = buffer = io.StringIO()
            print_receipt(cart, customer)
            sys.stdout = old_stdout
            f.write(buffer.getvalue())
        print(f"  Receipt saved to '{filename}'")


def now_safe():
    return datetime.now().strftime("%Y%m%d_%H%M%S")


if __name__ == "__main__":
    main()