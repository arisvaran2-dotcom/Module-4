# Module 4 - Question 3: Merging Two Dictionaries

dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'c': 4, 'd': 5, 'e': 6}

def merge(d1, d2):
    return {**d1, **d2}

print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)
print("Merged dictionary:", merge(dict1, dict2))
