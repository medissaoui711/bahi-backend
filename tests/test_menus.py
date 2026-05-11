from decimal import Decimal
from uuid import uuid4

from app.schemas.menu import MenuItemCreate


def test_menu_item_create_schema() -> None:
    payload = MenuItemCreate(restaurant_id=uuid4(), name="Espresso", price=Decimal("12.00"))
    assert payload.name == "Espresso"
    assert payload.price == Decimal("12.00")
