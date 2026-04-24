from datetime import datetime
from models import Transaction
from storage import Storage

class FinanceManager:
    def __init__(self, storage: Storage):
        self.storage = storage

    def _next_id(self, items: list[dict]) -> int:
        if not items:
            return 1
        return max(item["Transaction_id"] for item in items) + 1

    def add_transaction(
            self,
            title: str,
            amount: float,
            category: str,
            transaction_type: str,
    ) -> Transaction:
        items = self.storage.load()

        transaction = Transaction(
            transaction_id=self._next_id(items),
            title=title,
            amount=amount,
            category=category,
            transaction_type=transaction_type,
            created_at=datetime.now().isoformat(timespec="seconds"),
        )

        items.append(transaction.to_dict())
        self.storagesave(items)
        return transaction

    def list_transactions(self) -> list[dict]:
        items = self.storage.load()

    def get_balance(self) -> float:
        items = self.storage.load()
        balance = 0.0
        for item in items:
            if item["transaction_type"] == "income":
                balance += item["amount"]
            else:
                balance -= item["amount"]
        return balance
