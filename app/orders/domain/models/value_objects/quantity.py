from dataclasses import dataclass


@dataclass
class Quantity:

    amount: int

    def __post_init__(self):
        if self.amount < 0:
            raise ValueError("Quantity cannot be negative.")