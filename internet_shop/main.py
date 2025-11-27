from shop import Shop
from product import Product, DiscountProduct


class ShopMenu:

    def __init__(self):
        self.shop = Shop("ТехноМир")
        self.setup_sample_data()

    def setup_sample_data(self):
        self.shop.add_regular_product("Мышь компьютерная", 1500.0)
        self.shop.add_regular_product("Клавиатура", 2500.0)
        self.shop.add_discount_product("Монитор 24\"", 15000.0, 15.0)
        self.shop.add_discount_product("Наушники", 3000.0, 10.0)

        self.shop.add_perishable_product("Молоко", 80.0, 5)
        self.shop.add_perishable_product("Йогурт", 60.0, 3)
        self.shop.add_perishable_product("Хлеб", 40.0, 2)
        self.shop.add_perishable_product("Консервы", 200.0, 365)
    def display_menu(self):
        print("\n" + "=" * 50)
        print("        ИНТЕРНЕТ-МАГАЗИН — МЕНЮ")
        print("=" * 50)
        print("1. Добавить товар")
        print("2. Найти самый дешевый товар")
        print("3. Показать все товары")
        print("4. Выход")
        print("-" * 50)

    def display_menu1(self):
        print("\n" + "=" * 50)
        print("1. Добавить товар БЕЗ скидки")
        print("2. Добавить товар СО скидкой")
        print("3. Добавить товар со сроком годности")
        print("-" * 50)
    def add_product(self):
        print("\n--- ДОБАВЛЕНИЕ ТОВАРА ---")
        name = input("Введите название товара: ").strip()

        if not name:
            print("Ошибка: название товара не может быть пустым!")
            return

        try:
            price = float(input("Введите цену товара: "))
            if price <= 0 or price > 1000000:
                print("Ошибка: цена должна быть больше 0 и меньше 1 000 000!")
                return

            self.shop.add_regular_product(name, price)
            print(f"✓ Товар '{name}' успешно добавлен!")

        except ValueError:
            print("Ошибка: введите корректную цену!")

    def add_discount_product(self):
        print("\n--- ДОБАВЛЕНИЕ ТОВАРА СО СКИДКОЙ ---")
        name = input("Введите название товара: ").strip()

        if not name:
            print("Ошибка: название товара не может быть пустым!")
            return

        try:
            price = float(input("Введите цену товара: "))
            if price <= 0:
                print("Ошибка: цена должна быть положительным числом!")
                return

            discount = float(input("Введите размер скидки (%): "))
            if discount < 0 or discount > 100:
                print("Ошибка: скидка должна быть от 0 до 100%!")
                return

            self.shop.add_discount_product(name, price, discount)
            print(f"✓ Товар '{name}' со скидкой {discount}% успешно добавлен!")

        except ValueError:
            print("Ошибка: введите корректные числовые значения!")

    def add_perishable_product(self):
        """Добавление товара с сроком годности"""
        print("\n--- ДОБАВЛЕНИЕ ТОВАРА С СРОКОМ ГОДНОСТИ ---")
        name = input("Введите название товара: ").strip()

        if not name:
            print("Ошибка: название товара не может быть пустым!")
            return

        try:
            price = float(input("Введите цену товара: "))
            if price <= 0:
                print("Ошибка: цена должна быть положительным числом!")
                return

            expiry_days = int(input("Введите срок годности (в днях): "))
            if expiry_days <= 0:
                print("Ошибка: срок годности должен быть положительным числом!")
                return

            self.shop.add_perishable_product(name, price, expiry_days)
            print(f"✓ Товар '{name}' с сроком годности {expiry_days} дней успешно добавлен!")
            print("💡 Автоматические скидки будут применяться по мере истечения срока!")

        except ValueError:
            print("Ошибка: введите корректные числовые значения!")

    def find_cheapest_product(self):
        print("\n--- ПОИСК САМОГО ДЕШЕВОГО ТОВАРА ---")
        cheapest = self.shop.find_cheapest_product()

        if cheapest:
            print(f"Самый дешевый товар:")
            print(f"  {cheapest}")
        else:
            print("В магазине нет товаров!")

    def show_all_products(self):
        print("\n--- ВСЕ ТОВАРЫ В МАГАЗИНЕ ---")
        products = self.shop.get_all_products()

        if not products:
            print("В магазине пока нет товаров!")
            return

        for i, product in enumerate(products, 1):
            print(f"{i}. {product}")

        print(f"\nВсего товаров: {len(products)}")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Выберите пункт меню: ").strip()
            if choice == "1":
                self.display_menu1()
                choice1 = input("Выберите пункт меню: ").strip()
                if choice1 == "1":
                    self.add_product()
                elif choice1 == "2":
                    self.add_discount_product()
                elif choice1 == "3":
                    self.add_perishable_product()
                else:
                    print("Ошибка: выберите пункт от 1 до 3!")
            elif choice == "2":
                self.find_cheapest_product()
            elif choice == "3":
                self.show_all_products()

            elif choice == "4":
                print("\nСпасибо за использование! До свидания!")
                break
            else:
                print("Ошибка: выберите пункт от 1 до 4!")


def main():
    menu = ShopMenu()
    menu.run()


if __name__ == "__main__":
    main()