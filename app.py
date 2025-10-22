# app/app.py

def dedupe(lst):
    """Remove duplicates while preserving order."""
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

def add(a, b):
    """Add two numbers."""
    return a + b

if __name__ == "__main__":
    print("Dedupe example:", dedupe([1, 2, 2, 3]))
    print("Add example:", add(2, 3))
    