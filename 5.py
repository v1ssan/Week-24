"""
Password display and comparison

We want to protect how passwords are stored and displayed

Step 1
Store ONLY the hash of the password (not the password itself)
Also store the length of the password (before hashing)

Step 2
Implement:
- __str__ -> hides the password (e.g., ******)
- __repr__ -> shows the hash (for debugging)

Step 3
Implement __eq__ so that:
    Password("abc") == Password("abc")  -> True

Hint:
- Use Python's built-in hash() function
"""

class Password:
    def __init__(self, value):
        pass

    def __str__(self):
        pass

    def __repr__(self):
        pass

    def __eq__(self, other):
        pass