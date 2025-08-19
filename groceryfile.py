
def main():
    grocery_list = []

    while True:
        name = input("Enter grocery item name: ")

        # Ensure quantity is an integer
        while True:
            try:
                quantity = int(input("Enter quantity: "))
                break
            except ValueError:
                print("Invalid input. Please enter a whole number for quantity.")

        # Ensure unit price is a float
        while True:
            try:
                unit_price = float(input("Enter unit price: "))
                break
            except ValueError:
                print("Invalid input. Please enter a number (e.g., 3.99) for unit price.")

        grocery_item = {
            'name': name,
            'quantity': quantity,
            'unit_price': unit_price
        }

        grocery_list.append(grocery_item)

        more = input("Do you want to add another item? (yes/no): ").strip().lower()
        if more != 'yes':
            break

    print("\n--- Grocery Items ---")
    grand_total = 0.0

    for item in grocery_list:
        total_price = item['quantity'] * item['unit_price']
        grand_total += total_price
        print(f"{item['name'].capitalize()}: {item['quantity']} @ ${item['unit_price']:.2f} = ${total_price:.2f}")

    print(f"\nGrand Total: ${grand_total:.2f}")

if __name__ == "__main__":
    main()




