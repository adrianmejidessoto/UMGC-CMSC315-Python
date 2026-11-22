"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")
    print("Scenario: A store tracks available quantities by product SKU.")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.

    print("\n=== INSERT OPERATIONS ===")

    # Each SKU is a key and its available quantity is the value.
    # Python hashes the SKU to determine where to look for its entry.
    inventory = {}
    inventory["P100"] = 15
    inventory["P200"] = 9
    inventory["P300"] = 24
    inventory["P400"] = 6
    inventory["P500"] = 12

    print("Starting inventory:", inventory)

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    print("\n=== LOOKUP OPERATIONS ===")

    # Dictionary lookup uses the SKU's hash to locate the entry.
    # If different keys have the same hash, Python probes other slots
    # and checks key equality to find the correct entry.
    print(f"P100 has {inventory['P100']} units in stock.")
    print(f"P300 has {inventory['P300']} units in stock.")

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    print("Before restocking P100:", inventory)

    # Assigning a new quantity to an existing SKU replaces its value
    # and keeps the number of entries the same.
    inventory["P100"] = 20

    print("After restocking P100:", inventory)

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    print("Before removing discontinued product P400:", inventory)

    # Removing the SKU deletes both the key and its associated quantity.
    del inventory["P400"]

    print("After removing P400:", inventory)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")

    # get returns the specified default when the SKU is absent.
    missing_sku = "P999"
    quantity = inventory.get(missing_sku, "SKU not found")
    print(f"Lookup for {missing_sku}: {quantity}")

    # pop with a default avoids a KeyError when the SKU is absent.
    # Quantities are integers, so None indicates that nothing was removed.
    removed_quantity = inventory.pop(missing_sku, None)
    if removed_quantity is None:
        print(f"Cannot remove {missing_sku}: SKU not found.")

    print("Inventory after attempting to remove the missing SKU:", inventory)


    # A product with zero units is still listed in the inventory.
    inventory["P200"] = 0
    print(f"P200 is registered: {'P200' in inventory}")
    print(f"P200 units in stock: {inventory.get('P200', 'SKU not found')}")


if __name__ == "__main__":
    main()