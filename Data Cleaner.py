"""
Filename: Data Cleaner.py
Author: <Trejo Young, Brian>
Created: <12/4/2026>
Instructor: Burgess
"""

raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]

booleans = []
numbers = []
strings = []

for item in raw_data:
    if isinstance(item, bool):
        booleans.append(item)
    elif isinstance(item, (int, float)):
        numbers.append(float(item))
    elif isinstance(item, str):
        strings.append(item)

print("Booleans:", booleans)
print("Numbers:", numbers)
print("Strings:", strings)