"""
Problem 1: Temperature conversion (slightly harder)

Convert temperature in both directions.

Formula:
F = C * 9 / 5 + 32
C = (F - 32) * 5 / 9

Requirements:
1. Ask which conversion: 1 = C to F, 2 = F to C
2. Read a temperature that may be a decimal, convert with float()
3. Print the result with 2 decimal places
4. If the choice is not 1 or 2, print "Invalid choice"
5. If the input is not a number, print "Invalid number" and do not crash
   (hint: try / except ValueError)

Example 1:
Choice (1: C to F, 2: F to C): 1
Temperature: 36.5
Fahrenheit: 97.70

Example 2:
Choice (1: C to F, 2: F to C): 2
Temperature: 97.7
Celsius: 36.50

Example 3:
Choice (1: C to F, 2: F to C): 9
Invalid choice

Hints:
- input() always returns a string
- Use f"{value:.2f}" to keep 2 decimal places
"""

# Write your code below
