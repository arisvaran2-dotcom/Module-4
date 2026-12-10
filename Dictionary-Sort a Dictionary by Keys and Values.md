# 🔤 Dictionary-Python Program to Sort a Dictionary by Keys and Values

This Python program demonstrates how to sort a dictionary:
- Alphabetically by keys
- Alphabetically by values

---

## 🎯 Aim

To write a Python program that sorts a dictionary's:
- Keys in alphabetical order
- Values in alphabetical order

---

## 🧠 Algorithm

1. **Start the program.**
2. **Define** a dictionary with key-value pairs.
3. **Sort by Keys**:
   - Use `sorted(dictionary.items())`
   - Convert the result to a dictionary using `dict()`
4. **Sort by Values**:
   - Use `sorted(dictionary.items(), key=lambda item: item[1])`
   - Convert the result to a dictionary using `dict()`
5. **Display** the original and sorted dictionaries.
6. **End the program.**

---

## 🧪Program

```python
# Module 4 - Question 4: Sort a Dictionary by Keys and Values

d = {'b': 30, 'a': 50, 'd': 10, 'c': 20}

print("Original dictionary:", d)
print("Sorted by keys:", dict(sorted(d.items())))
print("Sorted by values:", dict(sorted(d.items(), key=lambda item: item[1])))
```

## Sample Output

```text
Original dictionary: {'b': 30, 'a': 50, 'd': 10, 'c': 20}
Sorted by keys: {'a': 50, 'b': 30, 'c': 20, 'd': 10}
Sorted by values: {'d': 10, 'c': 20, 'b': 30, 'a': 50}
```

![Output Screenshot](Screenshots/Question-4.png)

## Result
