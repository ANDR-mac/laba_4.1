from typing import List, Union
from product import Product, DiscountProduct, PerishableProduct
from datetime import datetime


class Shop:

    def __init__(self, name: str):
        self.name = name
        self.products: List[Union[Product, DiscountProduct, PerishableProduct]] = []

    def add_product(self, product: Union[Product, DiscountProduct, PerishableProduct]) -> None:
        self.products.append(product)

    def add_regular_product(self, name: str, price: float) -> None:
        product = Product(name, price)
        self.add_product(product)

    def add_discount_product(self, name: str, price: float, discount_percent: float) -> None:
        product = DiscountProduct(name, price, discount_percent)
        self.add_product(product)

    def add_perishable_product(self, name: str, price: float, expiry_days: int) -> None:
        product = PerishableProduct(name, price, expiry_days)
        self.add_product(product)

    def find_cheapest_product(self) -> Union[Product, DiscountProduct, PerishableProduct, None]:
        if not self.products:
            return None
        return min(self.products, key=lambda product: product.get_final_price())

    def get_expired_products(self) -> List[PerishableProduct]:
        return [p for p in self.products if isinstance(p, PerishableProduct) and p.is_expired()]

    def get_soon_expiring_products(self, days: int = 3) -> List[PerishableProduct]:
        return [p for p in self.products if isinstance(p, PerishableProduct)
                and not p.is_expired() and p.days_until_expiry() <= days]

    def remove_expired_products(self) -> int:
        initial_count = len(self.products)
        self.products = [p for p in self.products
                         if not (isinstance(p, PerishableProduct) and p.is_expired())]
        return initial_count - len(self.products)

    def get_all_products(self) -> List[Union[Product, DiscountProduct, PerishableProduct]]:
        return self.products

    def __str__(self) -> str:
        products_info = "\n".join(str(product) for product in self.products)
        return f"Магазин: {self.name}\nТовары:\n{products_info}"