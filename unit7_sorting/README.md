# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compared Bubble Sort and Merge Sort by implementing both algorithms in Python and evaluating their behavior with different datasets, edge cases, and execution times.

## Learning Objectives

- Implement Bubble Sort.
- Implement Merge Sort.
- Understand divide-and-conquer.
- Compare algorithm efficiency.

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Implementation

### Bubble Sort

I implemented Bubble Sort by comparing adjacent elements and swapping them whenever they were out of order. I created a copy of the original list to prevent unwanted modifications. I also added an early termination condition that stopped the algorithm when no swaps occurred during a complete pass.

### Merge Sort

I implemented Merge Sort using recursion and the divide-and-conquer approach. The algorithm divided the original list into smaller halves, sorted each half recursively, and combined them using a merge function.

I used a less-than-or-equal comparison during the merge operation to maintain the relative order of equal elements.

## Testing and Edge Cases

I included two different unsorted datasets and five edge cases:

- Empty list: returned an empty list.
- Already sorted list: required no swaps in Bubble Sort.
- Reverse-sorted list: represented the worst case for Bubble Sort swaps.
- Duplicate values: preserved repeated elements.
- Single-element list: required no additional sorting.

I added assertions that compared the results against Python's built-in sorted function.

## Performance Analysis

I added execution-time measurements for datasets containing 100, 500, and 1,000 elements.

| Algorithm | Best Case | Average Case | Worst Case |
|---|---|---|---|
| Bubble Sort | O(n) | O(n²) | O(n²) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) |

Bubble Sort offered a simpler implementation but required significantly more comparisons as randomly ordered datasets grew. Merge Sort provided more predictable scalability, although its merging process required additional memory.

Both implementations preserved the original input by returning sorted lists.

During testing, Bubble Sort took 0.020981 seconds to sort 1,000 elements, while Merge Sort took only 0.000864 seconds. Merge Sort was approximately 24.3 times faster in this test. These results demonstrated the scalability advantage of Merge Sort as the dataset size increased.

## Real-World Application

I created a streaming recommendation example that ranked content based on user ratings. The example sorted titles from the highest rating to the lowest while preserving the original order of titles with identical ratings.

Merge Sort was selected because its predictable time complexity, stability, and potential for parallel processing made it suitable for large recommendation datasets.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and contrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to use each.

### Reflection

This assignment helped me understand how sorting algorithms organize information and why algorithm selection becomes important as datasets grow. I practiced iterative sorting, recursion, divide-and-conquer, and testing different input conditions.

The most challenging part was understanding how Merge Sort combined smaller sorted lists without losing elements or changing the relative order of equal values. Breaking the process into separate sorting and merging functions made the implementation easier to understand.

Bubble Sort was more straightforward because it compared neighboring elements and exchanged values when necessary. Its early termination condition made it useful for small or nearly sorted datasets. However, its quadratic time complexity limited its efficiency with larger inputs.

Merge Sort required more code and additional memory, but its O(n log n) time complexity made it more suitable for large datasets. I also added performance measurements and edge case assertions to evaluate both algorithms.

A streaming platform could benefit from Merge Sort when processing large recommendation lists because it provided stable ordering, predictable performance, and opportunities for parallel processing across distributed servers.