# This list will store all our expenses
# Each expense will be saved as a dictionary
expenses = []


def add_expense():
    # Ask the user for expense details
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Travel, etc.): ")
    description = input("Enter short description: ")

    # Create a dictionary for one expense
    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    # Save the expense in the main list
    expenses.append(expense)

    # Let the user know the task is done
    print("Expense added successfully!")


def view_expenses():
    # If there are no expenses, inform the user
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\nAll Expenses:")
    
    # Loop through all saved expenses and display them
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['category']} - ₹{exp['amount']} ({exp['description']})")


def total_expense():
    # Calculate the total amount spent so far
    total = sum(exp["amount"] for exp in expenses)

    # Display the total expense
    print(f"\nTotal money spent: ₹{total}")


def filter_by_category():
    # Ask user which category they want to see
    cat = input("Enter category to filter: ")

    found = False  # To check if any matching expense exists

    # Check each expense for matching category
    for exp in expenses:
        if exp["category"].lower() == cat.lower():
            print(f"{exp['category']} - ₹{exp['amount']} ({exp['description']})")
            found = True

    # If no expense was found for the category
    if not found:
        print("No expenses found for this category.")


def main():
    # Main loop keeps the program running
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Filter by Category")
        print("5. Exit")

        # Take user choice
        choice = input("Enter your choice: ")

        # Perform action based on user's choice
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            filter_by_category()
        elif choice == "5":
            print("Thanks for using the Expense Tracker. Goodbye!")
            break
        else:
            # Handle wrong input
            print("Invalid choice. Please try again.")


# This line makes sure the program starts from main()
# It is a good Python practice
if __name__ == "__main__":
    main()
