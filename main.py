
# Laboratory Chemical Inventory Validation

# Hypothetical maximum quantity allowed per category (in litres)
MAX_QUANTITY = {
    "Flammable": 50,
    "Acid": 20,
    "Base": 20,
    "Oxidizer": 10,
    "General": 100
}

# Hypothetical incompatible category combinations
INCOMPATIBLE_PAIRS = [
    ("Flammable", "Oxidizer"),
    ("Acid", "Base"),
    ("Acid", "Oxidizer")
]


# Function to check whether categories are incompatible
def check_compatibility(category1, category2):
    for pair in INCOMPATIBLE_PAIRS:
        if ((category1 == pair[0] and category2 == pair[1]) or
            (category1 == pair[1] and category2 == pair[0])):
            return True

    return False


# Main program
print("LABORATORY CHEMICAL INVENTORY VALIDATION")

inventory = []
invalid_records = []

number = int(input("Enter number of inventory records: "))

# Accept inventory details
for i in range(number):

    print("\nEnter details for Record", i + 1)

    name = input("Enter chemical name: ")

    print("Storage Categories:")
    print("1. Flammable")
    print("2. Acid")
    print("3. Base")
    print("4. Oxidizer")
    print("5. General")

    choice = int(input("Enter category choice: "))

    if choice == 1:
        category = "Flammable"
    elif choice == 2:
        category = "Acid"
    elif choice == 3:
        category = "Base"
    elif choice == 4:
        category = "Oxidizer"
    elif choice == 5:
        category = "General"
    else:
        print("Invalid category. Record rejected.")
        continue

    quantity = float(input("Enter quantity in litres: "))
    location = input("Enter storage location: ").strip().upper()

    record = {
        "name": name,
        "category": category,
        "quantity": quantity,
        "location": location
    }

    inventory.append(record)


# Validate individual quantities and categories
print("\n========== QUANTITY VALIDATION ==========")

for record in inventory:

    if record["quantity"] <= 0:
        print(record["name"], ": Invalid quantity")
        invalid_records.append(record)

    elif record["quantity"] > MAX_QUANTITY[record["category"]]:
        print(record["name"], ": Maximum quantity exceeded")
        invalid_records.append(record)

    else:
        print(record["name"], ": Quantity within limit")


# Validate combined quantity per category and location
print("\n========== CATEGORY LIMIT VALIDATION ==========")

checked_groups = []

for record in inventory:

    group = (record["location"], record["category"])

    if group not in checked_groups:
        checked_groups.append(group)

        total_quantity = 0

        for item in inventory:
            if (item["location"] == record["location"] and
                item["category"] == record["category"]):
                if item["quantity"] > 0:
                    total_quantity = total_quantity + item["quantity"]

        limit = MAX_QUANTITY[record["category"]]

        if total_quantity > limit:
            print(
                "LIMIT EXCEEDED:",
                record["category"],
                "at", record["location"],
                "| Total:", total_quantity,
                "| Maximum:", limit
            )
        else:
            print(
                record["category"],
                "at", record["location"],
                "| Total:", total_quantity,
                "| Within limit"
            )


# Check compatibility within the same storage location
print("\n========== COMPATIBILITY VALIDATION ==========")

compatibility_error = False

for i in range(len(inventory)):

    for j in range(i + 1, len(inventory)):

        first = inventory[i]
        second = inventory[j]

        if first["location"] == second["location"]:

            if check_compatibility(
                first["category"],
                second["category"]
            ):

                print(
                    "INCOMPATIBLE:",
                    first["name"],
                    "and",
                    second["name"],
                    "at",
                    first["location"]
                )

                compatibility_error = True

if compatibility_error == False:
    print("No incompatible combinations detected.")


# Final report
print("\n========== FINAL INVENTORY REPORT ==========")

print("Total Inventory Records:", len(inventory))

if len(invalid_records) == 0:
    print("No individual quantity errors detected.")
else:
    print("Invalid Individual Records:")

    for record in invalid_records:
        print(record["name"], "-", record["category"])

print("\nInventory validation completed.")
print("Please review all flagged records before approving inventory.")
