"""
Problem 5: Shopping list with quantity

Build a shopping list in memory. Each item has a name and a quantity.

Menu (loop until quit):
1. Add item (if the name already exists, add to its quantity)
2. Show list (index, name, quantity)
3. Delete item by name
4. Change quantity of an existing item
5. Quit

Requirements:
1. Store items in a list of tuples, for example [("milk", 2), ("bread", 1)]
2. Use while True for the menu
3. Name is not case-sensitive when searching (Milk == milk)
4. Quantity must be a positive integer; otherwise print "Invalid quantity"
5. If delete/change target is missing, print "Item not found"
6. Unknown menu choice: print "Please choose again"
7. On quit, also print total quantity of all items

Example (excerpt):
Choice: 1
Name: milk
Quantity: 2
Added: milk x2

Choice: 1
Name: Milk
Quantity: 1
Updated: milk x3

Choice: 2
1. milk x3
Total: 3

Choice: 5
Bye

Hints:
- tuple can be (name, qty); to "change" a tuple, replace it in the list
- name.lower() for case-insensitive compare
- Loop the list to find a name; you may need the index
"""

# Write your code below
