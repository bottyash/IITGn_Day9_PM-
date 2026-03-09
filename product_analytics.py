"""
Product Analytics Tool
Day 9 PM — Tuples & Sets  (Part A)
"""

from collections import namedtuple

# ── Named Tuple Definition ────────────────────────────────────────────────────
Product = namedtuple("Product", ["id", "name", "category", "price"])

# ── Product Catalog (15+ products, 4 categories) ─────────────────────────────
catalog = [
    # Electronics
    Product(1,  "Laptop",          "Electronics",  75000),
    Product(2,  "Smartphone",      "Electronics",  45000),
    Product(3,  "Wireless Earbuds","Electronics",   3500),
    Product(4,  "Smart Watch",     "Electronics",  18000),
    Product(5,  "USB-C Hub",       "Electronics",   2200),

    # Clothing
    Product(6,  "Running Shoes",   "Clothing",      4999),
    Product(7,  "Denim Jacket",    "Clothing",      2499),
    Product(8,  "Cotton T-Shirt",  "Clothing",       699),
    Product(9,  "Formal Trousers", "Clothing",      1899),

    # Books
    Product(10, "Clean Code",             "Books",   799),
    Product(11, "Python Crash Course",    "Books",   649),
    Product(12, "The Pragmatic Programmer","Books",  899),
    Product(13, "Atomic Habits",          "Books",   499),

    # Home
    Product(14, "Air Purifier",    "Home",          8500),
    Product(15, "Desk Lamp",       "Home",          1299),
    Product(16, "Bookshelf",       "Home",          3999),
]

# Helper: quick lookup by id
catalog_by_id = {p.id: p for p in catalog}
p = catalog_by_id   # Shorthand alias for building carts below

# ── Customer Carts (sets of Product tuples) ───────────────────────────────────
customer_1_cart = {p[1], p[2], p[10], p[14], p[6]}
customer_2_cart = {p[1], p[2], p[10], p[11], p[15]}
customer_3_cart = {p[1], p[2], p[10], p[7],  p[16]}
customer_4_cart = {p[1], p[2], p[10], p[13], p[14]}
customer_5_cart = {p[1], p[2], p[10], p[3],  p[8]}

all_carts = [
    customer_1_cart,
    customer_2_cart,
    customer_3_cart,
    customer_4_cart,
    customer_5_cart,
]

# ── 4a. Bestsellers — products in ALL carts ───────────────────────────────────
def bestsellers(carts: list) -> set:
    """Products appearing in every single cart (set intersection)."""
    result = carts[0].copy()
    for cart in carts[1:]:
        result &= cart            # intersection
    return result


# ── 4b. Catalog Reach — products in ANY cart ─────────────────────────────────
def catalog_reach(carts: list) -> set:
    """All products purchased by at least one customer (set union)."""
    result = set()
    for cart in carts:
        result |= cart            # union
    return result


# ── 4c. Exclusive Purchases — only customer_1 bought ─────────────────────────
def exclusive_purchases(cart: set, other_carts: list) -> set:
    """Products in `cart` that appear in none of `other_carts` (set difference)."""
    others_union = set()
    for c in other_carts:
        others_union |= c
    return cart - others_union    # difference


# ── 5. Product Recommendation ─────────────────────────────────────────────────
def recommend_products(customer_cart: set, all_carts: list) -> set:
    """
    Suggest products other customers bought that this customer hasn't.
    Uses set difference: (union of all carts) - this customer's cart.
    """
    others_bought = set()
    for cart in all_carts:
        if cart is not customer_cart:   # Exclude the customer's own cart
            others_bought |= cart
    return others_bought - customer_cart


# ── 6. Category Summary ───────────────────────────────────────────────────────
def category_summary() -> dict:
    """
    Return a dict mapping each category to the set of product names in that category.
    Built with set comprehension.
    """
    categories = {p.category for p in catalog}   # Unique categories
    return {
        cat: {p.name for p in catalog if p.category == cat}
        for cat in categories
    }


# ── Pretty helpers ────────────────────────────────────────────────────────────
def product_names(products: set) -> list:
    return sorted(p.name for p in products)


# ── Demo / main ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    sep = "─" * 48

    print(f"\n{sep}")
    print("  🏆  BESTSELLERS (in ALL 5 carts)")
    print(sep)
    for name in product_names(bestsellers(all_carts)):
        print(f"    • {name}")

    print(f"\n{sep}")
    print("  🌐  CATALOG REACH (in ANY cart)")
    print(sep)
    for name in product_names(catalog_reach(all_carts)):
        print(f"    • {name}")

    print(f"\n{sep}")
    print("  🔒  EXCLUSIVE TO CUSTOMER 1")
    print(sep)
    others = all_carts[1:]   # Every cart except customer 1
    for name in product_names(exclusive_purchases(customer_1_cart, others)):
        print(f"    • {name}")

    print(f"\n{sep}")
    print("  💡  RECOMMENDATIONS FOR CUSTOMER 1")
    print(sep)
    recs = recommend_products(customer_1_cart, all_carts)
    for name in product_names(recs):
        print(f"    • {name}")

    print(f"\n{sep}")
    print("  📂  CATEGORY SUMMARY")
    print(sep)
    for cat, names in sorted(category_summary().items()):
        print(f"    {cat}: {sorted(names)}")
