from dataclasses import dataclass, asdict

@dataclass
class Transaction:
    transaction_id: int
    title: str
    amount: float
    category: str
    transaction_type: str
    created_at: str

    def to_dict(self) -> dict:
        return asdict(self)
