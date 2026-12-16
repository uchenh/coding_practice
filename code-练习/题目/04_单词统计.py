"""
Problem 4: Word count and longest word

Read a sentence. Words are separated by spaces. Extra spaces may appear
at both ends, or between words.

Requirements:
1. Strip extra spaces at both ends
2. Split into words
3. Print how many words there are
4. Print the longest word (if there is a tie, print the first one)
5. If there are no words, print:
   Words: 0
   Longest: (none)

Example 1:
Sentence:   I love Python
Words: 3
Longest: Python

Example 2:
Sentence:
Words: 0
Longest: (none)

Hints:
- s.strip().split() already drops extra spaces
- Loop through the list and keep the current longest word
- Compare with len(word)
"""

# Write your code below
