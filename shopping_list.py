import urllib.request
import json

API_URL = "https://fakestoreapi.com/products?limit=5"


def create_shopping_list():
    """1. Create an empty shopping list."""
    return []


def fetch_products(url=API_URL):
    """Fetch products from Fake Store API."""
    with urllib.request.urlopen(url, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


def add_item(shopping_list, product_id, products):
    """2. Add a product (by ID) from the fetched catalog to the shopping list."""
    product = next((p for p in products if p["id"] == product_id), None)
    if product is None:
        print(f"Product ID {product_id} not found.")
        return shopping_list

    shopping_list.append(product)
    print(f"Added: [{product['id']}] {product['title']} (${product['price']})")
    return shopping_list


def remove_item(shopping_list, product_id):
    """3. Remove a chosen product (by ID) from the shopping list."""
    for i, item in enumerate(shopping_list):
        if item["id"] == product_id:
            removed = shopping_list.pop(i)
            print(f"Removed: [{removed['id']}] {removed['title']}")
            return shopping_list

    print(f"Product ID {product_id} is not in the shopping list.")
    return shopping_list


def show_shopping_list(shopping_list):
    """Display current items and total price."""
    if not shopping_list:
        print("Shopping list is empty.")
        return

    print("\nCurrent Shopping List:")
    total = 0.0
    for item in shopping_list:
        total += item["price"]
        print(f"  - [{item['id']}] {item['title']} - ${item['price']:.2f}")
    print(f"Total: ${total:.2f}\n")


if __name__ == "__main__":
    # 1. Create empty shopping list
    cart = create_shopping_list()

    # Fetch catalog from API (falls back to empty list if offline/blocked)
    try:
        catalog = fetch_products()
    except Exception as exc:
        print(f"API fetch failed ({exc}). Using local sample catalog.")
        catalog = [
            {"id": 1, "title": "Fjallraven - Foldsack No. 1 Backpack, Fits 15 Laptops", "price": 109.95},
            {"id": 2, "title": "Mens Casual Premium Slim Fit T-Shirts ", "price": 22.3},
            {"id": 3, "title": "Mens Cotton Jacket", "price": 55.99},
            {"id": 4, "title": "Mens Casual Slim Fit", "price": 15.99},
            {"id": 5, "title": "John Hardy Women's Legends Naga Gold & Silver Dragon Station Chain Bracelet", "price": 695},
        ]

    print("Available products:")
    for p in catalog:
        print(f"  {p['id']}: {p['title']} (${p['price']})")

    # 2. Add items
    cart = add_item(cart, 1, catalog)
    cart = add_item(cart, 2, catalog)
    show_shopping_list(cart)

    # 3. Remove an item
    cart = remove_item(cart, 1)
    show_shopping_list(cart)