from project.stores.base_store import BaseStore

class FurnitureStore(BaseStore):
    CAPACITY = 50

    def __init__(self, name: str, location: str):
        super().__init__(name, location, self.CAPACITY)

    @property
    def store_type(self):
        return "FurnitureStore"

    def store_stats(self):
        result = []
        result.append(f"Store: {self.name}, location: {self.location}, available capacity: {self.capacity}")
        result.append(self.get_estimated_profit())
        result.append("**Furniture for sale:")
        ordered_furniture = sorted(self.products, key=lambda x: x.model)
        furnitures = {}
        for furniture in ordered_furniture:
            product_pieces = [f for f in ordered_furniture if f.model == furniture.model]
            avg_price = sum(p.price for p in product_pieces) / len(product_pieces)
            if furniture.model not in furnitures:
                furnitures[furniture.model] = avg_price
                result.append(f"{furniture.model}: {len(product_pieces)}pcs, average price: {furnitures[furniture.model]:.2f}")
        return "\n".join(result).strip()