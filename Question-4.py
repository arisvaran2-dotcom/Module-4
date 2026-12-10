# Module 4 - Question 4: Sort a Dictionary by Keys and Values

d = {'b': 30, 'a': 50, 'd': 10, 'c': 20}

print("Original dictionary:", d)
print("Sorted by keys:", dict(sorted(d.items())))
print("Sorted by values:", dict(sorted(d.items(), key=lambda item: item[1])))
