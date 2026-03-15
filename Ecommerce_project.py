# ===== E-Commerce Cart System =====
#NoDiscount – returns subtotal unchanged.

#PercentageDiscount – validates percent 0–100 and applies discount.

#CartItem.subtotal() – price × quantity.

#ShoppingCart.add() – validate qty ≥1, add new or increase existing.

#ShoppingCart.remove() – remove item or raise KeyError.

#ShoppingCart.subtotal() – sum of all item subtotals.

#ShoppingCart.total() – applies pricing strategy.



# ===== E-Commerce Cart System =====

from __future__ import annotations  # Enable forward references in type hints
from abc import ABC, abstractmethod  # Abstract base class support
from dataclasses import dataclass  # For simple data container classes
from typing import Dict  # Type hint for dictionary


# ---------- Pricing Strategy ----------
class PricingStrategy(ABC):
    """Abstract base class for pricing strategies (e.g., discounts)."""

    @abstractmethod
    def calculate(self, subtotal: float) -> float:
        """Calculate final total based on subtotal."""
        pass  # Abstract method, must be implemented in subclasses


class NoDiscount(PricingStrategy):
    """No discount: total is same as subtotal."""

    def calculate(self, subtotal: float) -> float:
        return subtotal  # Simply return subtotal unchanged


class PercentageDiscount(PricingStrategy):
    """Apply a percentage discount to the subtotal."""

    def __init__(self, percent: float):
        if not (0 <= percent <= 100):  # Validate percent is between 0 and 100
            raise ValueError("Discount percent must be between 0 and 100.")
        self.percent = percent  # Store the discount percent

    def calculate(self, subtotal: float) -> float:
        discount_amount = subtotal * (self.percent / 100)  # Compute discount value
        return subtotal - discount_amount  # Return subtotal minus discount


# ---------- Product & CartItem ----------
@dataclass(frozen=True)
class Product:
    """Represents a product in the store."""
    sku: str  # Stock keeping unit
    name: str  # Product name
    price: float  # Price of single unit


@dataclass
class CartItem:
    """Represents a product in the shopping cart with quantity."""
    product: Product  # Product object
    qty: int = 1  # Quantity of product in cart, default 1

    def subtotal(self) -> float:
        return self.product.price * self.qty  # Compute subtotal for this item


# ---------- Shopping Cart ----------
class ShoppingCart:
    """Shopping cart that holds multiple CartItems and applies pricing strategy."""

    def __init__(self, strategy: PricingStrategy):
        self._items: Dict[str, CartItem] = {}  # Key = product SKU, value = CartItem
        self.strategy = strategy  # Pricing strategy (discounts, etc.)

    def add(self, product: Product, qty: int = 1) -> None:
        if qty < 1:  # Validate quantity
            raise ValueError("Quantity must be at least 1.")

        if product.sku in self._items:  # If product already in cart
            self._items[product.sku].qty += qty  # Increase existing quantity
        else:
            self._items[product.sku] = CartItem(product, qty)  # Add new CartItem

    def remove(self, sku: str) -> None:
        if sku not in self._items:  # If product not in cart
            raise KeyError(f"Product with SKU '{sku}' not in cart.")  # Raise error
        del self._items[sku]  # Remove product from cart

    def subtotal(self) -> float:
        return sum(item.subtotal() for item in self._items.values())  # Sum of all items

    def total(self) -> float:
        return self.strategy.calculate(self.subtotal())  # Apply pricing strategy


# ---------- Example Usage ----------
if __name__ == "__main__":
    # Create products
    p1 = Product("SKU001", "Laptop", 1500)  # Laptop product
    p2 = Product("SKU002", "Mouse", 50)     # Mouse product
    p3 = Product("SKU003", "Keyboard", 80)  # Keyboard product

    # Create shopping cart with 10% discount
    cart = ShoppingCart(strategy=PercentageDiscount(10))

    # Add products to cart
    cart.add(p1)         # Add 1 Laptop
    cart.add(p2, 2)      # Add 2 Mice
    cart.add(p3)         # Add 1 Keyboard

    # Print subtotal (before discount)
    print("Subtotal:", cart.subtotal())  # Expected: 1500 + 50*2 + 80 = 1680

    # Print total after applying 10% discount
    print("Total after discount:", cart.total())  # Expected: 1680 - 10% = 1512

    # Remove a product
    cart.remove("SKU002")  # Remove Mouse

    # Print updated subtotal and total
    print("Subtotal after removing mouse:", cart.subtotal())  # 1500 + 80 = 1580
    print("Total after discount:", cart.total())             # 1580 - 10% = 1422