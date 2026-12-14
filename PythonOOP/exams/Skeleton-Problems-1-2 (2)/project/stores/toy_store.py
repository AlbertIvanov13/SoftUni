from project.stores.base_store import BaseStore

class ToyStore(BaseStore):
    CAPACITY = 100

    def __init__(self, name: str, location: str):
        super().__init__(name, location, self.CAPACITY)


    @property
    def store_type(self):
        return "ToyStore"

    def store_stats(self):
        result = []

        result.append(f"Store: {self.name}, location: {self.location}, available capacity: {self.capacity}")
        result.append(self.get_estimated_profit())
        result.append("**Toys for sale:")
        ordered_toys = sorted(self.products, key=lambda x: x.model)
        toys = {}
        for toy in ordered_toys:
            product_pieces = [t for t in ordered_toys if t.model == toy.model]
            avg_price = sum(t.price for t in product_pieces) / len(product_pieces)
            if toy.model not in toys:
                toys[toy.model] = avg_price
                result.append(f"{toy.model}: {len(product_pieces)}pcs, average price: {toys[toy.model]:.2f}")
        return "\n".join(result).strip()