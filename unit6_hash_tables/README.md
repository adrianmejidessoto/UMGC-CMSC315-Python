# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
2. Demonstrate lookup operations.
3. Demonstrate update operations.
4. Demonstrate delete operations.
5. Test edge cases.
6. Create a real-world scenario.

## Implementation Summary

I built a store inventory using a Python dictionary. Each product SKU
served as a key, and its stock quantity served as the value. I started
with an empty dictionary and added five products.

I looked up P100 and P300 and displayed their quantities. I updated P100
from 15 to 20 units and removed the discontinued product P400. The
program displayed the inventory before and after each change.

I tested two edge cases with P999, a SKU that was never added. I used
`get()` with a default message to handle the missing lookup and `pop()`
with a default value to handle the missing removal. Both operations
finished without errors, and the inventory stayed the same.

I also tested an out-of-stock product by setting the quantity of P200 to
zero. The program confirmed that P200 was still registered and returned
0 as its stock quantity.

The program used Python's built-in dictionary to hash the SKU keys.
Dictionary lookups had an average time complexity of O(1). When
different keys mapped to the same initial slot, Python checked
additional slots to locate the matching key, which added work to a lookup.

I ran `unit6_discussion.py` in IntelliJ and verified that it displayed all
five sections and finished with exit code 0.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your
initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the
following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain how hash tables behave, what collisions are, and how hash
   tables can improve efficiency.