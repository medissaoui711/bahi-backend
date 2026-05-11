from app.schemas.restaurant import RestaurantCreate


def test_restaurant_create_schema() -> None:
    payload = RestaurantCreate(name="Xiaozhi Cafe")
    assert payload.name == "Xiaozhi Cafe"
    assert payload.description is None
