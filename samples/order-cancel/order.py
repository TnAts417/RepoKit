from dataclasses import dataclass


@dataclass
class Order:
    status: str

    def cancel(self) -> bool:
        if self.status == "cancelled":
            return True
        if self.status != "pending_payment":
            return False
        self.status = "cancelled"
        return True
