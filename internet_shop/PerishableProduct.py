from datetime import datetime, timedelta


class PerishableProduct(Product):

    def __init__(self, name: str, price: float, expiry_date: datetime):
        super().__init__(name, price)
        self.expiry_date = expiry_date

    def is_expired(self) -> bool:
        return datetime.now() > self.expiry_date

    def days_until_expiry(self) -> int:
        return (self.expiry_date - datetime.now()).days

    def get_final_price(self) -> float:
        days_left = self.days_until_expiry()
        if days_left <= 3:
            return self.price * 0.5
        elif days_left <= 7:
            return self.price * 0.7
        return self.price

    def __str__(self):
        status = "ПРОСРОЧЕН" if self.is_expired() else f"годен {self.days_until_expiry()} дн."
        return f"{self.name} - {self.price:.2f} руб. ({status})"
