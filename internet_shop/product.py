from datetime import datetime, timedelta
from typing import Union


class Product:

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def get_final_price(self) -> float:
        return self.price

    def __str__(self) -> str:
        return f"{self.name} - {self.price:.2f} руб."

    def __repr__(self) -> str:
        return f"Product('{self.name}', {self.price})"

    def __lt__(self, other):
        if isinstance(other, Product):
            return self.get_final_price() < other.get_final_price()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Product):
            return (self.name == other.name and
                    self.get_final_price() == other.get_final_price())
        return NotImplemented


class DiscountProduct(Product):

    def __init__(self, name: str, price: float, discount_percent: float):
        super().__init__(name, price)
        self.discount_percent = discount_percent

    def get_final_price(self) -> float:
        discount_amount = self.price * (self.discount_percent / 100)
        return self.price - discount_amount

    def __str__(self) -> str:
        final_price = self.get_final_price()
        return (f"{self.name} - {self.price:.2f} руб. "
                f"(скидка {self.discount_percent}% → {final_price:.2f} руб.)")

    def __repr__(self) -> str:
        return f"DiscountProduct('{self.name}', {self.price}, {self.discount_percent})"


class PerishableProduct(Product):

    def __init__(self, name: str, price: float, expiry_days: int):
        super().__init__(name, price)
        self.expiry_days = expiry_days
        self.expiry_date = datetime.now() + timedelta(days=expiry_days)
        self.created_date = datetime.now()

    def is_expired(self) -> bool:
        return datetime.now() > self.expiry_date

    def days_until_expiry(self) -> int:
        days_left = (self.expiry_date - datetime.now()).days
        return max(0, days_left)

    def get_final_price(self) -> float:

        days_left = self.days_until_expiry()

        if self.is_expired():
            return self.price * 0.1
        elif days_left <= 1:
            return self.price * 0.3
        elif days_left <= 3:
            return self.price * 0.5
        elif days_left <= 7:
            return self.price * 0.7
        else:
            return self.price

    def get_expiry_status(self) -> str:
        if self.is_expired():
            return "ПРОСРОЧЕН"
        elif self.days_until_expiry() <= 1:
            return "СРОК ИСТЕКАЕТ"
        elif self.days_until_expiry() <= 3:
            return "СКОРО ИСТЕЧЕТ"
        else:
            return f"годен {self.days_until_expiry()} дн."

    def __str__(self) -> str:
        final_price = self.get_final_price()
        status = self.get_expiry_status()
        original_price = f" (было {self.price:.2f} руб.)" if final_price != self.price else ""
        return f"{self.name} - {final_price:.2f} руб.{original_price} [{status}]"

    def __repr__(self) -> str:
        return f"PerishableProduct('{self.name}', {self.price}, {self.expiry_days})"