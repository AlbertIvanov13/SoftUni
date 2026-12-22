from project.clients.base_client import BaseClient
from project.clients.business_client import BusinessClient
from project.clients.regular_client import RegularClient
from project.plants.base_plant import BasePlant
from project.plants.flower import Flower
from project.plants.leaf_plant import LeafPlant

class FlowerShopManager:
    def __init__(self):
        self.income = 0.0
        self.plants: list[BasePlant] = []
        self.clients: list[BaseClient] = []

    def add_plant(self, plant_type: str, plant_name: str, plant_price: float, plant_water_needed: int, plant_extra_data: str):
        valid_plants = {"Flower": Flower, "LeafPlant": LeafPlant}
        if plant_type not in valid_plants:
            raise ValueError("Unknown plant type!")
        plant = valid_plants[plant_type](plant_name, plant_price, plant_water_needed, plant_extra_data)
        self.plants.append(plant)
        return f"{plant_name} is added to the shop as {plant_type}."

    def add_client(self, client_type: str, client_name: str, client_phone_number: str):
        valid_clients = {"RegularClient": RegularClient, "BusinessClient": BusinessClient}
        if client_type not in valid_clients:
            raise ValueError("Unknown client type!")
        check_client = next((c for c in self.clients if c.phone_number == client_phone_number), None)
        if check_client:
            raise ValueError("This phone number has been used!")
        client = valid_clients[client_type](client_name, client_phone_number)
        self.clients.append(client)
        return f"{client_name} is successfully added as a {client_type}."

    def sell_plants(self, client_phone_number: str, plant_name: str, plant_quantity: int):
        client = next((c for c in self.clients if c.phone_number == client_phone_number), None)
        if not client:
            raise ValueError("Client not found!")
        plants = [p for p in self.plants if p.name == plant_name]
        if not plants:
            raise ValueError("Plants not found!")
        if plant_quantity > len(plants):
            return "Not enough plant quantity."
        plant = next((p for p in plants if p.name == plant_name), None)
        sale_amount = 0
        if plant:
            for _ in range(plant_quantity):
                plant_to_remove = next((p for p in self.plants if p.name == plant_name), None)
                if plant_to_remove and self.plants:
                    self.plants.remove(plant_to_remove)
            sale_amount = plant_quantity * plant.price
            sale_amount -= sale_amount * client.discount / 100
            self.income += sale_amount
            client.update_total_orders()
            client.update_discount()
        return f"{plant_quantity}pcs. of {plant_name} plant sold for {sale_amount:.2f}"

    def remove_plant(self, plant_name: str):
        plant = next((p for p in self.plants if p.name == plant_name), None)
        if plant is None:
            return "No such plant name."
        if self.plants:
            self.plants.remove(plant)
        return f"Removed {plant.plant_details()}"

    def remove_clients(self):
        clients_without_orders = [c for c in self.clients if c.total_orders == 0]
        for client in clients_without_orders:
            if self.clients:
                self.clients.remove(client)
        return f"{len(clients_without_orders)} client/s removed."

    def shop_report(self):
        unsold_plants = {}
        for plant in self.plants:
            if plant.name not in unsold_plants:
                unsold_plants[plant.name] = len([p for p in self.plants if p.name == plant.name])

        unsold_plants = dict(sorted(unsold_plants.items(), key=lambda item: (-item[1], item[0])))
        sorted_clients = sorted(self.clients, key=lambda c: (-c.total_orders, c.phone_number))

        result = ["~Flower Shop Report~", f"Income: {self.income:.2f}", f"Count of orders: {sum(c.total_orders for c in self.clients)}",
                  f"~~Unsold plants: {sum(unsold_plants.values())}~~"]
        for name, count in unsold_plants.items():
            result.append(f"{name}: {count}")
        result.append(f"~~Clients number: {len(self.clients)}~~")
        for client in sorted_clients:
            result.append(client.client_details())

        return "\n".join(result).strip()