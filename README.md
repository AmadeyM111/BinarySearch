# Binary Search Algorithms

This repository contains two implementations of the Binary Search algorithm in Python.

## 📋 Description

Binary search is an efficient algorithm for finding an item from a sorted list of items. It works by repeatedly dividing in half the portion of the list that could contain the item, until you've narrowed down the possible locations to just one.

**Time Complexity**: O(log n)  
**Space Complexity**: O(1) for iterative, O(log n) for recursive

## 📁 Files

### 1. `binary_search_iterative.py`
Implementation using **iterative approach** (while loop).

**Features:**
- Input validation for array size (0-10 elements)
- Error handling for invalid inputs
- Sorted array verification
- User-friendly prompts

**Usage:**
```bash
python binary_search_iterative.py
```

### 2. `binary_search_recursive.py`
Implementation using **recursive approach**.

**Features:**
- Clean recursive function design
- Input validation for array size (0-10 elements)
- Error handling for invalid inputs
- Sorted array verification
- Detailed output messages

**Usage:**
```bash
python binary_search_recursive.py
```

## 🚀 How to Use

1. **Clone the repository**
   ```bash
   git clone https://github.com/AmadeyM111/BinarySearch.git
   cd BinarySearch
   ```

2. **Run either implementation**
   ```bash
   # Iterative version
   python binary_search_iterative.py
   
   # Recursive version
   python binary_search_recursive.py
   ```

3. **Follow the prompts**
   - Enter the number of elements (up to 10)
   - Enter each sorted number
   - Enter the target number to search for
   - Get the result: index if found, -1 if not found

## 📊 Example

```
Enter the number of items (up to 10): 5
Enter sorted number 1: 1
Enter sorted number 2: 3
Enter sorted number 3: 5
Enter sorted number 4: 7
Enter sorted number 5: 9
Enter the target number: 5

Output: 2
```

## 🔍 Algorithm Comparison

| Feature | Iterative | Recursive |
|---------|-----------|-----------|
| Approach | While loop | Function calls itself |
| Space | O(1) | O(log n) - call stack |
| Readability | More code | Cleaner, more elegant |
| Performance | Slightly faster | Slightly slower |

## ✅ Input Validation

Both implementations include:
- ✅ Array size validation (0-10 elements)
- ✅ Type checking for numbers
- ✅ Sorted array verification
- ✅ Error handling for invalid inputs
- ✅ Edge case handling (empty array, out of bounds)

## 🛡️ Security Features

- Safe input handling with try-except blocks
- Bounds checking for array indices
- Protection against invalid data types
- Warning for unsorted arrays

## 📝 Notes

- Both implementations expect a **sorted array** as input
- Returns `-1` if element is not found
- Returns the **index** of the element if found
- Includes warnings if array is not sorted

## 👨‍💻 Author

Created as part of coding practice exercises.

## 📄 License

Free to use for educational purposes.

