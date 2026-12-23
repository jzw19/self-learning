import numpy as np
import time
import random
import matplotlib.pyplot as plt

# This covers Chapter 4

#################
# Reading Notes #
#################

# # Compare performance between built-in Python List vs. NumPy Array
# built_in = list(range(1000000))
# numpy_arr = np.arange(1000000)

# start = time.perf_counter()
# for _ in range(10): numpy_arr = numpy_arr * 2
# end = time.perf_counter()
# print(f'{end - start} seconds elapsed for numpy_arr')

# start = time.perf_counter()
# for _ in range(10): built_in = [x * 2 for x in built_in]
# end = time.perf_counter()
# print(f'{end - start} seconds elapsed for built_in')

###############################################################################
# # Types
# int_arr = np.arange(25, dtype=np.int32)
# print(int_arr)
# print(int_arr.dtype)
# print()

# ## Casting
# float64_arr = int_arr.astype(np.float64)
# print(float64_arr)
# print(float64_arr.dtype)
# print()

# ### Demonstrate truncation behavior when casting from float to int
# float64_arr = np.array([1.2, 2.3, 3.4, 4.5, 5.6, 6.7, 7.8])
# int_arr = float64_arr.astype(np.int32)
# print(int_arr)

###############################################################################
# # Arithmetic with NumPy Arrays and Vectorization
# # - Note that in the context of NumPy, the term "vectorization" refers to the ability to express efficient batch operations on data without writing any for loops. This should not be confused with NumPy's `np.vectorize()` function, which still uses a loop internally.
# # - Arithmetic operations (+, -, *, /) apply element-wise. So do comparison operations (>, <, ==, etc.)
# arr1 = np.array([[1., 2., 3.], [4., 5., 6.]])
# arr2 = np.array([[7., 8., 9.], [10., 11., 12.]])
# binary_arr = np.array([[1, 0, 1], [0, 1, 0]])

# print('Arithmetic operations')
# print(f'sum: {arr1 + arr2}\n')
# print(f'difference: {arr1 - arr2}\n')
# print(f'product: {arr1 * arr2}\n')
# print(f'division: {arr1 / arr2}\n')
# print(f'exponent (note that this applies the scalar to every element): {arr1 ** 2}\n\n')

# print('Comparisons')
# print(f'Less than: {arr1 < arr2}\n')
# print(f'Greater than: {arr1 > arr2}\n')
# print(f'Equal to: {arr1 == arr2}\n')

# # Note - to apply logical boolean comparisons (and, or, xor, nor, etc), we need to use numpy's library functions
# print(f'Logical AND: {np.logical_and(arr1, binary_arr)}')
# print(f'Logical OR: {np.logical_or(arr1, binary_arr)}')
# print(f'Logical XOR: {np.logical_xor(arr1, binary_arr)}')

###############################################################################
# # Basic Indexing and Slicing
# # Note - Array slices are views on (a.k.a. references to) the original array
# arr = np.arange(10)
# arr_slice = arr[5:8]
# print(f'(before) arr: {arr}')
# arr_slice[0] = 999
# print(f'(after) arr: {arr}')
# # To actually create a copy, we can use NumPy's `.copy()` (e.g. arr[5:8].copy()) for shallow copies, or `.deepcopy()` for deep copies

# ## 2D arrays
# arr2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# # The next 2 ways of accessing elements are equivalent
# print(arr2d[0][2])
# print(arr2d[0, 2])
# # Arrays of higher dimensions follow the same pattern
# # NumPy arrays can be sliced with the same syntax that is used for native Python Lists

###############################################################################
# # Boolean Indexing
# names = np.array(['Bob', 'Joe', 'Will', 'Bob', 'Will', 'Joe', 'Joe'])
# data = np.random.randn(7, 4)
# # This yields a boolean array
# print(names == 'Bob')
# print()

# # We can pass this when indexing an array to fetch elements that satisfy the condition
# print(data)
# print()
# print(data[names == 'Bob'])
# print()

# # Caution - Boolean selection will not fail if the boolean array is not the correct length

# # To select elements that do not meet a specified condition, use ~ (NOT) or != (NOT EQUALS) operators
# print(data[~(names == 'Bob')])
# # Note - & and | (both of which are bitwise operators) can be used in boolean conditions because True and False evaluate to 1 and 0
# # Note - Selecting data from an array by boolean indexing ALWAYS creates a copy of the data, even if the returned array is unchanged.

# # We can also set values when the existing value meets a condition using the syntax above:
# data[names == 'Bob'] = 0
# print(data)

###############################################################################
# # Fancy Indexing
# # This refers to the ability to select rows in a custom order:
# example_arr = np.empty((8, 4))
# for i in range(8):
#     example_arr[i] = i
# print(f'example_arr:\n{example_arr}\n')
# print(f'example_arr[[4, 3, 0, 6]]:\n{example_arr[[4, 3, 0, 6]]}\n')

# # Passing multiple index arrays does something slightly different - it selects a one-dimensional array of elements corresponding to each tuple of indices:
# example_arr = np.arange(32).reshape((8, 4))
# print(f'example_arr:\n{example_arr}\n')

# print(f'multiple index array passed in:\n{example_arr[[1, 5, 7, 2], [0, 3, 1, 2]]}\n')
# # Observe that the elements selected are those at the indices [1, 0], [5, 3], [7, 1] and [2, 2]

# # Note - Fancy Indexing always returns a copy of the original data in a new array

###############################################################################
# # Transposing Arrays and Swapping Axes
# # Arrays can be transposed with the `.transpose()` method or the transpose can be accessed by the Array.T property (e.g. `my_array.T`)
# # The `ndarray` type in NumPy has a `swapaxes` method, which takes a pair of axis numbers as arguments and swaps the indicated axes to rearrange the data:
# arr = np.arange(16).reshape((4, 4))
# print(f'original arr:\n{arr}\n')
# print(f'arr.transpose():\n{arr.transpose()}\n')
# print(f'arr.swapaxes(0, 1):\n{arr.swapaxes(0, 1)}\n')

# arr = np.arange(16).reshape((2, 2, 4))
# print(f'new arr:\n{arr}\n')
# print(f'arr.swapaxes(1, 2):\n{arr.swapaxes(1, 2)}\n')
# # Note - swapaxes() returns a view on the original reference, NOT a new copy

###############################################################################
# Universal Functions: Fast Element-Wise Array Functions
# A universal function (or ufunc) is one that performs element-wise operations on data in ndarrays.
# Examples: `sqrt` and `exp`.

# ufuncs are classified as unary or binary. Unary ufuncs take one array and return one array. Binary ufuncs take 2 arrays and return one array.

# Example unary ufuncs:
# - sqrt
# - exp
# - abs
# - modf
# - logical_not

# Example binary ufuncs:
# - add
# - subtract
# - power
# - maximum
# - logical_and

###############################################################################
# # Array-Oriented Programming with Arrays
# # The practice of replacing loops with array methods is referred to as *vectorization*. Vectorized array options are often one or two orders of magnitude faster than their pure Python equivalents.

# ## Expressing Conditional Logic as Array Operations
# # - numpy.where is a vectorized version of the ternary operation `x if condition else y`
# #   - Function signature: `numpy.where(condition, arg1, arg2)`
# #     - note that `arg1` and `arg2` can each be wither arrays or scalars
# #   - it returns elements chosen from arg1 and arg2 depending on the condition
# # Example:
# arr = np.random.randn(4, 4)
# print(f'Original arr:\n{arr}\n')
# print(f'arr > 0:\n{arr > 0}\n')
# print(f'np.where(arr > 0, 2, -2):\n{np.where(arr > 0, 2, -2)}\n')

# ## Other useful methods (similar to built-in methods for Python Lists)
# print(np.array([True, False]).any())
# print(np.array([True, False]).all())

# arr = np.array([2, 3, 1])
# sorted = arr.sort() # note that NumPy's `ndarray.sort` uses Quicksort by default, and it sorts in-place.
# print(arr)

# print(np.unique(np.array([1, 1, 2, 3, 4, 4, 4, 5])))

###############################################################################
# File Input and Output with Arrays
# np.save and np.load are the workhorse functions for efficiently saving and loading array data on disk. By default, arrays are saved in an uncompressed raw binary format with file extension `.npy`
# np.savez can be used to save multiple arrays in an uncompressed archive (with file extension `.npz`)
#   np.savez_compressed can be used to save multiple arrays in a compressed format

###############################################################################
# Linear Algebra
# By default, multiplication (using *) is an element-wise product, not a matrix dot product. Use `.dot()` for dot products.
# x.dot(y) is equivalent to np.dot(x, y)
# We can also use the `@` symbol (as of Python 3.5) as an infix operator that performs matrix multiplication (dot product)
# numpy.linalg provides a standard set of matrix decompositions

###############################################################################
# Pseudorandom Number Generation
# numpy.random supplements the built-in Python `random` functions
# Some example functions:
#   - seed                Seeds the random number generator
#   - permutation         Returns a random permutation of a sequence, or return a permuted range
#   - shuffle             Randomly permutes a sequence in-place
#   - rand                Draw samples from a uniform distribution
#   - randint             Draw random integers from a given low to high range
#   - randn               Draw samples from a normal distribution with mean 0 and standard deviation 1 (MATLAB-like interface)
#   - binomial            Draw samples from a binomial distribution
#   - normal              Draw samples from a normal (Gaussian) distribution
#   - beta                Draw samples from a beta distribution
#   - chisquare           Draw samples from a chi-square distribution
#   - gamma               Draw samples from a gamma distribution
#   - uniform             Draw samples from a uniform [0, 1) distribution

###############################################################################
# # Example - Random Walks
# position = 0
# walk = [position]
# steps = 1000
# for i in range(steps):
#   step = 1 if random.randint(0, 1) else -1
#   position += step
#   walk.append(position)

# plt.plot(walk[:100])
# plt.show()

###############################################################################
# END NOTES
###############################################################################

############################################
# Practical Exercise - Sales Data Analysis #
############################################

# Implement a function named analyze_sales(prices, quantities) that:
# 1. Accepts two NumPy arrays of equal length.
# 2. Calculates revenue per product using element-wise multiplication.
# 3. Applies a 10% discount to every product's revenue.
# 4. Identifies products with discounted revenue of at least 50.
# 5. Returns:
#    - discounted_revenue: the discounted revenue array.
#    - qualifying_indices: indices of products meeting the threshold.
#    - total_discounted_revenue: the sum of discounted revenue.
#    - average_discounted_revenue: the average discounted revenue.

# Constraints:
# - Use NumPy operations rather than explicit Python loops.
# - Do not modify the input arrays.
# - Use Boolean indexing or np.where() to identify qualifying products.
# - Handle empty input arrays sensibly.

# Test with:
# prices = np.array([10.0, 20.0, 30.0, 40.0])
# quantities = np.array([2, 3, 4, 1])

def analyze_sales(prices: np.ndarray, quantities: np.ndarray):
  if prices.shape != quantities.shape:
    raise ValueError("prices and quantities must have matching shapes")
  
  # Calculate discounted revenue per product using element-wise multiplication
  discounted_revenue = prices * quantities * 0.9

  # Identify products with discounted revenue of at least 50. Return their indices.
  qualifying_indices = np.where(discounted_revenue >= 50)[0]

  # Calculate aggregate values
  total_discounted_revenue = np.sum(discounted_revenue)
  average_discounted_revenue = (
    np.average(discounted_revenue)
    if discounted_revenue.size > 0
    else None
  )

  return discounted_revenue, qualifying_indices, total_discounted_revenue, average_discounted_revenue

# prices = np.array([10.0, 20.0, 30.0, 40.0])
# quantities = np.array([2, 3, 4, 1])
prices = np.array([])
quantities = np.array([])

discounted_revenue, qualifying_indices, total_discounted_revenue, average_discounted_revenue = analyze_sales(prices, quantities)
print(f'\ndiscounted_revenue: {discounted_revenue}\n\nqualifying_indices: {qualifying_indices}\n\ntotal_discounted_revenue: {total_discounted_revenue}\n\naverage_discounted_revenue: {average_discounted_revenue}\n')