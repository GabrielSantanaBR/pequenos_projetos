from finance_manager import FinanceManager
from storage import Storage

def main() -> None:
    storage = Storage("data/transactions.json")
    manager = FinanceManager(storage)

    print("=== Personal Finance Manager ===")
    print("Project initialized successfully.")
    print(f"Current balance: {manager.get_balance():.2f}")

if __name__ == "__main__":
    main()
