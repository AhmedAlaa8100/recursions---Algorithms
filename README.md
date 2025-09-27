# Recursive Algorithms Collection

A comprehensive Python implementation of fundamental recursive algorithms, featuring optimized power functions and advanced binary search techniques.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Algorithms](#algorithms)
- [Installation](#installation)
- [Usage](#usage)
- [Algorithm Details](#algorithm-details)
- [Performance Analysis](#performance-analysis)
- [Examples](#examples)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This project demonstrates the power and elegance of recursive programming through two essential algorithms:

1. **Optimized Power Function** - Efficiently computes x^n using divide-and-conquer approach
2. **Binary Search in Rotated Array** - Searches for elements in a sorted and rotated array

Both implementations showcase advanced recursive techniques and provide significant performance improvements over naive approaches.

## ✨ Features

- 🚀 **Optimized Power Function** with O(log n) time complexity
- 🔍 **Binary Search** for rotated sorted arrays
- 🛡️ **Error Handling** with comprehensive input validation
- 🎮 **Interactive CLI** for easy testing and demonstration
- 📊 **Performance Optimized** algorithms
- 📝 **Well-documented** code with clear explanations

## 🔧 Algorithms

### 1. Power Function

- **Time Complexity**: O(log n)
- **Space Complexity**: O(log n)
- **Features**:
  - Handles negative exponents
  - Optimized using divide-and-conquer
  - Input validation for edge cases

### 2. Binary Search in Rotated Array

- **Time Complexity**: O(log n)
- **Space Complexity**: O(log n)
- **Features**:
  - Works with rotated sorted arrays
  - Handles duplicates-free arrays
  - Returns index of found element or -1

## 🚀 Installation

### Prerequisites

- Python 3.6 or higher

### Setup

1. Clone the repository:

```bash
git clone https://github.com/DELL/recursive-algorithms.git
cd recursive-algorithms
```

2. No additional dependencies required - uses only Python standard library.

## 💻 Usage

### Interactive Mode

Run the main program to access the interactive menu:

```bash
python power_and_binary_search.py
```

### Programmatic Usage

#### Power Function

```python
from power_and_binary_search import power

# Calculate 2^10
result = power(2, 10)  # Returns 1024

# Calculate 5^(-3)
result = power(5, -3)  # Returns 0.008
```

#### Binary Search

```python
from power_and_binary_search import binary_search

# Search in rotated array
arr = [4, 5, 6, 7, 0, 1, 2]
key = 0
index = binary_search(arr, key, 0, len(arr)-1)  # Returns 4
```

## 📊 Algorithm Details

### Power Function Algorithm

The power function uses a divide-and-conquer approach:

1. **Base Case**: If n = 0, return 1
2. **Negative Exponent**: If n < 0, return 1/power(x, -n)
3. **Divide**: Calculate power(x, n//2)
4. **Conquer**:
   - If n is even: return y \* y
   - If n is odd: return x _ y _ y

**Why this is efficient**: Instead of multiplying x n times (O(n)), we only need log(n) multiplications.

### Binary Search in Rotated Array

The algorithm handles rotated sorted arrays by:

1. **Find Midpoint**: Calculate middle index
2. **Check Sorted Half**: Determine which half is properly sorted
3. **Search Strategy**:
   - If left half is sorted and key is in range: search left
   - If right half is sorted and key is in range: search right
   - Otherwise: search the other half

## ⚡ Performance Analysis

| Algorithm      | Naive Approach | Optimized Approach | Improvement |
| -------------- | -------------- | ------------------ | ----------- |
| Power Function | O(n)           | O(log n)           | Exponential |
| Binary Search  | O(n)           | O(log n)           | Linear      |

### Example Performance Comparison

For power(2, 1000):

- **Naive**: 1000 multiplications
- **Optimized**: ~10 multiplications

## 📝 Examples

### Power Function Examples

```python
# Basic examples
power(2, 3)    # Returns 8
power(5, 0)    # Returns 1
power(3, -2)   # Returns 0.111...

# Edge cases
power(0, 5)    # Returns 0
power(0, 0)    # Raises ValueError
```

### Binary Search Examples

```python
# Rotated array examples
arr1 = [4, 5, 6, 7, 0, 1, 2]
binary_search(arr1, 0, 0, 6)    # Returns 4

arr2 = [3, 4, 5, 1, 2]
binary_search(arr2, 1, 0, 4)    # Returns 3

# Not found
binary_search(arr1, 8, 0, 6)    # Returns -1
```

## 🧪 Testing

Run the interactive program to test both algorithms:

```bash
python power_and_binary_search.py
```

Choose from the menu:

1. Test power function with custom inputs
2. Test binary search with custom arrays
3. Exit

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### How to Contribute

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

**Ahmed Alaa**

- GitHub: [@AhmedAlaa8100](https://github.com/AhmedAlaa8100)
- Email: es-ahmed.alaa2027@alexu.edu.eg

---

⭐ **Star this repository if you found it helpful!**
