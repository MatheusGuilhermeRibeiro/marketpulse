
from marketpulse.infrastructure.database.models.inventory import Inventory


inventory = Inventory(
    quantity_on_hand=100,
    quantity_reserved=15,
    minimum_stock=20,
)

print(f"Estoque físico: {inventory.quantity_on_hand}")
print(f"Estoque reservado: {inventory.quantity_reserved}")
print(f"Estoque disponível: {inventory.available_quantity}")
print(f"Estoque mínimo: {inventory.minimum_stock}")

assert inventory.available_quantity == 85
assert inventory.available_quantity >= inventory.minimum_stock

print("Inventory logic test passed!")
