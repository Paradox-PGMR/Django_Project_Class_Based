CATALOG = {
    "9780134494166": {"title": "The C Programming Language", "price": 550.00},
    "9780201633610": {"title": "Design Patterns", "price": 1245.00},
    "9780132350884": {"title": "Clean Code", "price": 400.00},
    "9780135957059": {"title": "The Pragmatic Programmer", "price": 2345.00},
    "9780262033848": {"title": "Intro to Algorithms", "price": 2300.00},
}


def validate_isbn(isbn):
    return isinstance(isbn, str) and isbn.isdigit() and len(isbn) == 13


def process_order(order_items):
    receipt_lines = []
    grand_total = 0.0

    receipt_lines.append("--- Online Bookstore Receipt ---")
    receipt_lines.append("=" * 30)

    for item in order_items:
        isbn = item['isbn']
        quantity = item['quantity']

        if not validate_isbn(isbn):
            receipt_lines.append(f"Invalid ISBN: {isbn}. Skipping item.")
            continue

        book_details = CATALOG.get(isbn)
        if not book_details:
            receipt_lines.append(f"ISBN {isbn} not found in catalog. Skipping item.")
            continue

        unit_price = book_details["price"]
        title = book_details["title"]

        line_total = quantity * unit_price
        original_line_total = line_total

        discount_applied = ""
        if quantity > 3:
            discount = line_total * 0.10
            line_total -= discount
            discount_applied = f" (10% discount: -{discount:.2f}৳)"

        grand_total += line_total

        receipt_lines.append(
            f"'{title}'\n"
            f"  ISBN: {isbn}\n"
            f"  {quantity} x {unit_price:.2f}৳ = {original_line_total:.2f}{discount_applied}৳\n"
            f"  Line Total: {line_total:.2f}৳"
        )
        receipt_lines.append("-" * 20)

    receipt_lines.append("=" * 30)

    receipt_lines.append(f"TOTAL: {grand_total:.2f}৳")
    receipt_lines.append("--- Thank you for your order! ---")

    return "\n".join(receipt_lines)


def console_order_entry():
    print("--- Start Your Order ---")
    print("Enter ISBN and quantity for each book.")
    print("Press Enter on an empty ISBN line when you are done.")

    order_items = []
    while True:
        isbn = input("Enter 13-digit ISBN (or press Enter to finish): ").strip()

        # Logic to stop taking orders
        if not isbn:
            if not order_items:
                print("No items entered. Exiting.")
                return
            print("\nFinishing order...")
            break

        if not validate_isbn(isbn):
            print("Error: ISBN must be a 13-digit number. Please try again.")
            continue

        if isbn not in CATALOG:
            print("Error: ISBN not found in our catalog. Please enter a different ISBN.")
            continue

        while True:
            try:
                book_title = CATALOG[isbn]["title"]
                quantity_str = input(f"Enter quantity for '{book_title}': ").strip()
                quantity = int(quantity_str)
                if quantity > 0:
                    break
                else:
                    print("Error: Quantity must be a positive number.")
            except ValueError:
                print("Error: Invalid input. Please enter a whole number for quantity.")

        order_items.append({'isbn': isbn, 'quantity': quantity})
        print(f"Added {quantity} of '{book_title}' to your order.\n")

    receipt = process_order(order_items)
    print("\n" + "=" * 40)
    print(receipt)
    print("=" * 40)


if __name__ == "__main__":
    console_order_entry()
