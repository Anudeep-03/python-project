import argparse
from src.storage import JSONStorage
from src.manager import ExpenseManager

def main():
    parser = argparse.ArgumentParser(description="Simple Expense Tracker CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # 'add' command
    parser_add = subparsers.add_parser("add", help="Add a new expense")
    parser_add.add_argument("--date", required=True, help="Date of expense (YYYY-MM-DD)")
    parser_add.add_argument("--category", required=True, help="Category (e.g., Food, Transport)")
    parser_add.add_argument("--amount", type=float, required=True, help="Amount spent")
    parser_add.add_argument("--desc", required=True, help="Short description")

    # 'list' command
    subparsers.add_parser("list", help="List all expenses")

    # 'total' command
    subparsers.add_parser("total", help="Calculate total spending")

    args = parser.parse_args()

    storage = JSONStorage()
    manager = ExpenseManager(storage)

    if args.command == "add":
        expense = manager.add_expense(args.date, args.category, args.amount, args.desc)
        print(f"Successfully added expense: {expense}")
    elif args.command == "list":
        expenses = manager.get_all_expenses()
        if not expenses:
            print("No expenses recorded yet.")
            return

        print(f"{'Date':<12} | {'Category':<15} | {'Amount':<10} | {'Description'}")
        print("-" * 60)
        for exp in expenses:
            print(f"{exp.date:<12} | {exp.category:<15} | {exp.amount:<10.2f} | {exp.description}")
    elif args.command == "total":
        total = manager.calculate_total()
        print(f"Total Spending: ${total:.2f}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
