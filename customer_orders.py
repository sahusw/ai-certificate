#store customer orders
customer_names = [
    "Alice", "Bob", "Carol", "David", "Eva",
    "Frank", "Grace", "Hank", "Iris", "Jake"
]

#tuple format: (customer_name, product, price, category)
orders = [
    ("Alice", "Laptop", 999.99, "Electronics"),
    ("Alice", "T-Shirt", 19.99, "Clothing"),
    ("Bob", "Headphones", 49.99, "Electronics"),
    ("Bob", "Jeans", 39.99, "Clothing"),
    ("Bob", "Desk Lamp", 24.99, "Home Essentials"),
    ("Carol", "Smartphone", 699.99, "Electronics"),
    ("Carol", "Jacket",  89.99, "Clothing"),
    ("David", "Blender", 34.99, "Home Essentials"),
    ("David", "Socks", 9.99, "Clothing"),
    ("Eva", "Tablet", 299.99, "Electronics"),
    ("Eva", "Curtains", 44.99, "Home Essentials"),
    ("Frank", "Earbuds", 29.99, "Electronics"),
    ("Grace", "Dress", 59.99, "Clothing"),
    ("Grace", "Coffee Maker", 49.99, "Home Essentials"),
    ("Hank", "Monitor", 249.99, "Electronics"),
    ("Hank", "Hoodie", 34.99, "Clothing"),
    ("Hank", "Vacuum Cleaner", 89.99, "Home Essentials"),
    ("Iris", "Keyboard", 39.99, "Electronics"),
    ("Iris", "Scarf", 14.99, "Clothing"),
    ("Jake", "Toaster", 22.99, "Home Essentials"),
]

#dict: customer(key), list of products ordered (value)
customer_products: dict[str, list[str]] = {}
for name, product, price, category in orders:
    customer_products.setdefault(name, []).append(product)


#classify products by category
product_category: dict[str, str] = {
    product: category for _, product, _, category in orders
}

unique_categories: set[str] = {category for _, _, _, category in orders}


print("AVAILABLE PRODUCT CATEGORIES: ")
for cat in sorted(unique_categories):
    print(" *" + cat)
print("\n")

#analyze customer orders
customer_totals: dict[str, float] = {}
for name, product, price, category in orders:
    customer_totals[name] = customer_totals.get(name, 0.0) + price

def classify_customer(total: float) -> str:
    if total > 100:
        return "High-Value Buyer"
    elif total >= 50:
        return "Moderate Buyer"
    else:
        return "Low-Value Buyer"

customer_classification: dict[str, str] = {
    name: classify_customer(total)
    for name, total in customer_totals.items()
}


#business stats:
#total revenue by category
category_revenue: dict[str, float] = {}
for _, product, price, category in orders:
    category_revenue[category] = category_revenue.get(category, 0.0) + price

#unique products across all orders
unique_products: set[str] = {product for _, product, _, _ in orders}

#customers who purchased electronics (list comprehension)
electronics_customers: list[str] = list({
    name for name, product, price, category in orders
    if category == "Electronics"
})

#top 3 highest-spending customers
top_3_customers = sorted(
    customer_totals.items(), key=lambda x: x[1], reverse=True
)[:3]

#customers who purchased from multiple categories
customer_categories: dict[str, set[str]] = {}
for name, product, price, category in orders:
    customer_categories.setdefault(name, set()).add(category)

multi_category_customers = {
    name for name, cats in customer_categories.items() if len(cats) > 1
}

#customers who bought both electronics and clothing
electronics_buyers = {
    name for name, cats in customer_categories.items()
    if "Electronics" in cats
}
clothing_buyers = {
    name for name, cats in customer_categories.items()
    if "Clothing" in cats
}
electronics_and_clothing = electronics_buyers & clothing_buyers


#display results:
print("CUSTOMER SPENDING SUMMARY & CLASSIFICATION:")
print(f" {'Customer'}  {'Total Spent'}  {'Classification'}")
for name in sorted(customer_totals):
    total = customer_totals[name]
    label = customer_classification[name]
    print(f" {name:<9} ${total:<10.2f}  {label:<5}")
print("\n")

print("TOTAL REVENUE PER CATEGORY")
for cat in sorted(category_revenue):
    print(f" {cat}: ${category_revenue[cat]:<10.2f}")
print("\n")

print("UNIQUE PRODUCTS IN CATALOG")
for p in sorted(unique_products):
    print(" *" + p)
print("\n")

print("CUSTOMERS WHO PURCHASED ELECTRONICS")
for name in sorted(electronics_customers):
    print(" *" + name)
print("\n")

print("TOP 3 HIGHEST-SPENDING CUSTOMERS")
for rank, (name, total) in enumerate(top_3_customers, start=1):
    print(f" {rank}. {name}: ${total:.2f}")
print("\n")

print("CUSTOMERS WHO SHOPPED ACROSS MULTIPLE CATEGORIES")
for name in sorted(multi_category_customers):
    cats = ", ".join(sorted(customer_categories[name]))
    print(f" *{name}: {cats}")
print("\n")

print("CUSTOMERS WHO BOUGHT BOTH ELECTRONICS & CLOTHING")
for name in sorted(electronics_and_clothing):
    print(" *" + name)
print("\n")

print("PRODUCTS ORDERED BY EACH CUSTOMER")
for name in sorted(customer_products):
    products = ", ".join(customer_products[name])
    print(f" {name}: {products}")