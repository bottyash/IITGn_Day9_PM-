"""
Frozenset Bundle Discount System
Day 9 PM — Part B Stretch Problem
"""

import timeit

# ═══════════════════════════════════════════════════════════════════════════════
# WHAT IS FROZENSET?
# ──────────────────────────────────────────────────────────────────────────────
# A `frozenset` is an **immutable** version of a `set`.
#
# set vs frozenset:
# ┌─────────────────────┬────────────────────────┬──────────────────────────┐
# │ Feature             │ set                    │ frozenset                │
# ├─────────────────────┼────────────────────────┼──────────────────────────┤
# │ Mutable             │ Yes (add/remove)        │ No                       │
# │ Hashable            │ No                     │ Yes                      │
# │ Can be dict key     │ No                     │ Yes ✅                   │
# │ Can be set element  │ No                     │ Yes ✅                   │
# │ Supports set ops    │ Yes                    │ Yes (returns frozenset)  │
# └─────────────────────┴────────────────────────┴──────────────────────────┘
#
# Real-world use cases for frozenset:
#  1. Dictionary keys representing unordered groups (e.g. category bundles,
#     permission sets, feature flags).
#  2. Elements of another set — e.g. a set of teams where each team is a
#     frozenset of player names.
#  3. Caching / memoisation — frozensets can be used as cache keys in
#     functools.lru_cache because they're hashable.
#  4. Config snapshots that must never be mutated after creation.
# ═══════════════════════════════════════════════════════════════════════════════


# ── Bundle Discount Dictionary ─────────────────────────────────────────────────
# Keys are frozensets of category names; values are discount percentages.
bundle_discounts = {
    frozenset({"Electronics", "Books"}):    10,   # Tech + Learning bundle
    frozenset({"Clothing", "Home"}):         8,   # Lifestyle bundle
    frozenset({"Electronics", "Home"}):     12,   # Smart Home bundle
    frozenset({"Books", "Clothing", "Home"}): 5,  # Everyday bundle
}


# ── check_bundle_discount ──────────────────────────────────────────────────────
def check_bundle_discount(cart: set) -> dict:
    """
    Given a cart (a set/iterable of product namedtuples or category strings),
    check every bundle and return applicable discounts.

    Accepts either:
      - A set of Product namedtuples (extracts .category)
      - A set/list of plain category strings

    Returns:
      {frozenset_bundle: discount_pct, ...}  for every matching bundle.
    """
    # Extract the set of categories in this cart
    if cart and hasattr(next(iter(cart)), "category"):
        cart_categories = frozenset(item.category for item in cart)
    else:
        cart_categories = frozenset(cart)

    applicable = {}
    for bundle, discount in bundle_discounts.items():
        if bundle <= cart_categories:          # bundle is a subset of cart categories
            applicable[bundle] = discount

    return applicable


# ── Demo ───────────────────────────────────────────────────────────────────────
def demo_bundle_checker() -> None:
    test_carts = [
        {"Electronics", "Books", "Home"},
        {"Clothing", "Home"},
        {"Books"},
        {"Electronics", "Clothing", "Books", "Home"},
    ]

    print("\n" + "═" * 52)
    print("  🛒  BUNDLE DISCOUNT CHECKER")
    print("═" * 52)
    for cart in test_carts:
        result = check_bundle_discount(cart)
        print(f"\n  Cart categories : {sorted(cart)}")
        if result:
            for bundle, pct in result.items():
                print(f"    ✅  Bundle {set(bundle)} → {pct}% off")
        else:
            print("    ❌  No bundle discount applicable.")


# ── Performance Benchmark: set vs frozenset ─────────────────────────────────
def benchmark() -> None:
    n = 100_000
    items = ["Electronics", "Clothing", "Books", "Home"]

    t_set = timeit.timeit(
        stmt="set(items)",
        globals={"items": items},
        number=n,
    )
    t_frozenset = timeit.timeit(
        stmt="frozenset(items)",
        globals={"items": items},
        number=n,
    )

    print("\n" + "═" * 52)
    print("  ⏱️   BENCHMARK: set vs frozenset (100,000 iterations)")
    print("═" * 52)
    print(f"  set()       : {t_set:.4f} s")
    print(f"  frozenset() : {t_frozenset:.4f} s")

    # Typical result on a modern machine:
    #   set()       : ~0.0120 s
    #   frozenset() : ~0.0130 s
    # They are nearly identical in creation speed.
    # frozenset is slightly slower to *create* because it computes a hash
    # at construction time, but thereafter lookups are O(1) just like set.
    # The main advantage of frozenset is NOT speed — it is immutability
    # and hashability.
    print("\n  Result interpretation:")
    print("  Both are O(1) lookup. frozenset may be marginally slower")
    print("  to *create* because it pre-computes its hash value,")
    print("  but the difference is negligible in practice.")


# ── Entry point ────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    demo_bundle_checker()
    benchmark()
