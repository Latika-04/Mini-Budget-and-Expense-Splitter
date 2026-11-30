CATEGORIES = ["Food", "Travel", "Rent", "Shopping", "Bills", "Entertainment", "Other"]

expenses = []


def read_amount(prompt):
    while True:
        raw = input(prompt).strip().replace(",", "")
        try:
            value = float(raw)
        except ValueError:
            print("  ! Please enter a valid number (e.g. 250 or 99.50).")
            continue
        if value != value or value in (float("inf"), float("-inf")):
            print("  ! That is not a usable amount.")
        elif value <= 0:
            print("  ! Amount must be greater than zero.")
        else:
            return round(value, 2)


def read_int(prompt, minimum, maximum):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("  ! Please enter a whole number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"  ! Please enter a number between {minimum} and {maximum}.")


def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("  ! This cannot be empty.")


def money(amount):
    return f"Rs. {amount:,.2f}"


def add_expense():
    print("\n--- Add Expense ---")
    description = read_text("Description: ")
    amount = read_amount("Amount: ")

    print("Categories:")
    for i, name in enumerate(CATEGORIES, start=1):
        print(f"  {i}. {name}")
    choice = read_int(f"Choose category (1-{len(CATEGORIES)}): ", 1, len(CATEGORIES))
    category = CATEGORIES[choice - 1]

    expenses.append({"description": description, "category": category, "amount": amount})
    print(f"  Added: {description} | {category} | {money(amount)}")


def view_expenses():
    print("\n--- All Expenses ---")
    if not expenses:
        print("  No expenses logged yet.")
        return
    print(f"{'#':<4}{'Description':<24}{'Category':<15}{'Amount':>14}")
    print("-" * 57)
    for i, e in enumerate(expenses, start=1):
        print(f"{i:<4}{e['description'][:22]:<24}{e['category']:<15}{money(e['amount']):>14}")
    print("-" * 57)
    print(f"{'Total':<43}{money(sum(e['amount'] for e in expenses)):>14}")


def category_totals():
    print("\n--- Category Totals ---")
    if not expenses:
        print("  No expenses logged yet.")
        return
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]

    grand_total = sum(totals.values())
    for category, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        share = total / grand_total * 100
        print(f"{category:<15}{money(total):>16}  ({share:5.1f}%)")
    print("-" * 40)
    print(f"{'Grand Total':<15}{money(grand_total):>16}")


def delete_expense():
    print("\n--- Delete Expense ---")
    if not expenses:
        print("  Nothing to delete.")
        return
    view_expenses()
    index = read_int(f"Expense number to delete (1-{len(expenses)}, 0 to cancel): ", 0, len(expenses))
    if index == 0:
        print("  Cancelled.")
        return
    removed = expenses.pop(index - 1)
    print(f"  Deleted: {removed['description']} ({money(removed['amount'])})")


def split_costs():
    print("\n--- Split Shared Costs ---")
    if not expenses:
        print("  No expenses logged yet.")
        return
    total = sum(e["amount"] for e in expenses)
    print(f"Total to split: {money(total)}")
    people = read_int("Number of people (1-100): ", 1, 100)

    total_paise = round(total * 100)
    base, remainder = divmod(total_paise, people)

    print(f"\nEach person pays about {money(total / people)}")
    if remainder:
        print("(Total doesn't divide evenly, so the first "
              f"{remainder} {'person pays' if remainder == 1 else 'people pay'} 1 paisa extra.)")
    for person in range(1, people + 1):
        share = base + (1 if person <= remainder else 0)
        print(f"  Person {person}: {money(share / 100)}")


MENU = """
===== Mini Budget & Expense Splitter =====
 1. Add expense
 2. View all expenses
 3. View category totals
 4. Split shared costs
 5. Delete an expense
 6. Exit
"""


def main():
    actions = {1: add_expense, 2: view_expenses, 3: category_totals,
               4: split_costs, 5: delete_expense}
    while True:
        print(MENU)
        try:
            choice = read_int("Choose an option (1-6): ", 1, 6)
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if choice == 6:
            print("Goodbye! Spend wisely.")
            break
        try:
            actions[choice]()
        except (EOFError, KeyboardInterrupt):
            print("\n  Cancelled. Returning to menu.")


if __name__ == "__main__":
    main()
