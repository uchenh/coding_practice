"""
Problem 2: Grade from three scores

Read three scores: Chinese, Math, English. Each is an integer.

Requirements:
1. If any score is not an integer, print "Invalid score" and stop
2. If any score is outside 0-100, print "Invalid score" and stop
3. Compute the average
4. Print average with 1 decimal place
5. Give a grade from the average:
   - 90 and above: A
   - 80-89.9: B
   - 60-79.9: C
   - below 60: D
6. Also print "Pass" if average >= 60, otherwise "Fail"

Example 1:
Chinese: 86
Math: 90
English: 78
Average: 84.7
Grade: B
Result: Pass

Example 2:
Chinese: 90
Math: 120
English: 80
Invalid score

Hints:
- Convert with int(); wrap input in try/except if you want it safer
- Average = (a + b + c) / 3
- Check range first, then compute
"""

# Write your code below
