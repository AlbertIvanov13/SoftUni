from project.products.base_product import BaseProduct
from project.products.chair import Chair
from project.products.hobby_horse import HobbyHorse
from project.stores.base_store import BaseStore
from project.stores.furniture_store import FurnitureStore
from project.stores.toy_store import ToyStore


class FactoryManager:
    def __init__(self, name: str):
        self.name = name
        self.income = 0.0
        self.products: list[BaseProduct] = []
        self.stores: list[BaseStore] = []

    def produce_item(self, product_type: str, model: str, price: float):
        valid_products = {"Chair": Chair, "HobbyHorse": HobbyHorse}
        if product_type not in valid_products:
            raise Exception("Invalid product type!")
        product = valid_products[product_type](model, price)
        self.products.append(product)
        return f"A product of sub-type {product.sub_type} was produced."

    def register_new_store(self, store_type: str, name: str, location: str):
        valid_stores = {"FurnitureStore": FurnitureStore, "ToyStore": ToyStore}
        if store_type not in valid_stores:
            raise Exception(f"{store_type} is an invalid type of store!")
        store = valid_stores[store_type](name, location)
        self.stores.append(store)
        return f"A new {store_type} was successfully registered."

    def sell_products_to_store(self, store: BaseStore, *products: BaseProduct):
        if store.capacity < len(products):
            return f"Store {store.name} has no capacity for this purchase."
        stores = {FurnitureStore: "Furniture", ToyStore: "Toys"}
        matching_products = [p for p in products if p.sub_type == stores[type(store)]]
        for product in matching_products:
            store.products.append(product)
            self.products.remove(product)
        store.capacity -= len(matching_products)
        sum_of_prices = sum([p.price for p in matching_products])
        self.income += sum_of_prices
        if matching_products:
            return f"Store {store.name} successfully purchased {len(matching_products)} items."
        return "Products do not match in type. Nothing sold."

    def unregister_store(self, store_name: str):
        store = next((s for s in self.stores if s.name == store_name), None)
        if not store:
            raise Exception("No such store!")
        if store.products:
            return "The store is still having products in stock! Unregistering is inadvisable."
        self.stores.remove(store)
        return f"Successfully unregistered store {store_name}, location: {store.location}."

    def discount_products(self, product_model: str):
        products = [p for p in self.products if p.model == product_model]
        for product in products:
            product.discount()
        return f"Discount applied to {len(products)} products with model: {product_model}"

    def request_store_stats(self, store_name: str):
        store = next((s for s in self.stores if s.name == store_name), None)
        if not store:
            return "There is no store registered under this name!"
        return store.store_stats()

    def statistics(self):
        result = []

        result.append(f"Factory: {self.name}")
        result.append(f"Income: {self.income:.2f}")
        result.append("***Products Statistics***")
        result.append(f"Unsold Products: {len(self.products)}. Total net price: {sum(p.price for p in self.products):.2f}")
        ordered_products = sorted(self.products, key=lambda p: p.model)
        products = {}
        for product in ordered_products:
            if product.model not in products:
                products[product.model] = 0
                result.append(f"{product.model}: {len([p for p in self.products if p.model == product.model])}")
        result.append(f"***Partner Stores: {len(self.stores)}***")
        sorted_stores = sorted(self.stores, key=lambda s: s.name)
        for store in sorted_stores:
            result.append(f"{store.name}")

        return "\n".join(result).strip()