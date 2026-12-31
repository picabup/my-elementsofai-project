"""
FoodSaver AI - Demo Prototype

A lightweight demonstration of the core idea of FoodSaver AI:
detect food items from input and flag those close to their expiry date,
then suggest simple recipes to use them up.

This is a prototype for the Building AI course project. It does NOT use a
real trained vision model; instead it simulates the fridge-scanning pipeline
with a simple list of items so the logic can be run and tested anywhere.

Usage:
    python demo.py
"""

from datetime import date, timedelta

# --- Simulated "fridge scan" result ------------------------------------------
# In the real app this would come from object detection (YOLO) + OCR reading
# the expiry dates from the labels. Here we hard-code a scanned fridge.
FRIDGE_ITEMS = [
    {"name": "Milk",            "expiry": date.today() + timedelta(days=1)},
    {"name": "Eggs",            "expiry": date.today() + timedelta(days=10)},
    {"name": "Chicken breast",  "expiry": date.today() + timedelta(days=2)},
    {"name": "Spinach",         "expiry": date.today() - timedelta(days=1)},  # already expired
    {"name": "Tomatoes",        "expiry": date.today() + timedelta(days=3)},
    {"name": "Yogurt",          "expiry": date.today() + timedelta(days=4)},
    {"name": "Pasta (dry)",     "expiry": date.today() + timedelta(days=180)},
]

# --- Simple recipe database (ingredient -> recipe ideas) ---------------------
RECIPES = {
    "Milk":           ["Creamy pasta sauce", "Pancakes", "Rice pudding"],
    "Eggs":           ["Omelette", "Scrambled eggs", "French toast"],
    "Chicken breast": ["Grilled chicken salad", "Chicken stir-fry"],
    "Spinach":        ["Spinach smoothie", "Spinach and cheese pie"],
    "Tomatoes":       ["Tomato soup", "Fresh salsa", "Caprese salad"],
    "Yogurt":         ["Yogurt bowl", "Tzatziki dip", "Fruit smoothie"],
}

DAYS_THRESHOLD = 3  # flag items expiring within this many days


def scan_fridge(items, today=None):
    """Return items that are expiring soon, already expired, or still fresh."""
    today = today or date.today()

    expiring = []
    expired = []
    fresh = []

    for item in items:
        days_left = (item["expiry"] - today).days
        if days_left < 0:
            expired.append(item)
        elif days_left <= DAYS_THRESHOLD:
            expiring.append(item)
        else:
            fresh.append(item)

    return expiring, expired, fresh


def suggest_recipes(urgent_items):
    """Suggest recipes that use the items that need to be eaten soon."""
    suggestions = {}
    for item in urgent_items:
        name = item["name"]
        ideas = RECIPES.get(name)
        if ideas:
            suggestions[name] = ideas
    return suggestions


def main():
    expiring, expired, fresh = scan_fridge(FRIDGE_ITEMS)
    urgent = expiring + expired  # both groups should be prioritized/not eaten

    print("=" * 60)
    print("FoodSaver AI - Demo Prototype")
    print("=" * 60)

    print(f"\nItems expiring within {DAYS_THRESHOLD} days:")
    if expiring:
        for item in expiring:
            print(f"  - {item['name']:<16} expires {item['expiry']}")
    else:
        print("  (none)")

    print("\nItems already expired:")
    if expired:
        for item in expired:
            print(f"  - {item['name']:<16} expired {item['expiry']} (discard)")
    else:
        print("  (none)")

    print("\nSuggested recipes to reduce waste:")
    suggestions = suggest_recipes(expiring)
    if suggestions:
        for name, ideas in suggestions.items():
            print(f"  - {name}: {', '.join(ideas)}")
    else:
        print("  (no recipes found for expiring items)")

    print("\nFresh items (no rush):")
    for item in fresh:
        print(f"  - {item['name']}")


if __name__ == "__main__":
    main()
