"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""

from time import perf_counter
import random


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.
    """

    # Copy the list to preserve the original dataset.
    result = lst.copy()
    n = len(result)

    for i in range(n - 1):
        swapped = False

        # Compare adjacent elements in the unsorted portion.
        for j in range(n - i - 1):
            if result[j] > result[j + 1]:

                # Swap elements that are out of order.
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        # Stop early when no swaps are needed.
        if not swapped:
            break

    return result


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.
    """

    # Base case: empty and single-element lists are sorted.
    if len(lst) <= 1:
        return lst.copy()

    # Divide the list into two smaller halves.
    midpoint = len(lst) // 2

    # Recursively sort both halves.
    left = merge_sort(lst[:midpoint])
    right = merge_sort(lst[midpoint:])

    # Combine the sorted halves.
    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """

    result = []
    i = 0
    j = 0

    # Compare the current elements from both sorted halves.
    while i < len(left) and j < len(right):

        # Select the left element when values are equal
        # to preserve the stability of Merge Sort.
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any elements remaining in either half.
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")

    dataset1 = [64, 25, 12, 22, 11, 90, 34, 18]

    print("Original list:", dataset1)
    print("Bubble Sort:", bubble_sort(dataset1))
    print("Merge Sort:", merge_sort(dataset1))

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")

    dataset2 = [85, 72, 15, 48, 93, 27, 56, 40]

    bubble_result = bubble_sort(dataset2)
    merge_result = merge_sort(dataset2)

    print("Original list:", dataset2)
    print("Bubble Sort:", bubble_result)
    print("Merge Sort:", merge_result)
    print("Results match:", bubble_result == merge_result)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    edge_cases = [
        ("Empty list", []),
        ("Already sorted list", [1, 2, 3, 4, 5]),
        ("Reverse-sorted list", [5, 4, 3, 2, 1]),
        ("Duplicate values", [4, 2, 4, 1, 2]),
        ("Single-element list", [42])
    ]

    explanations = [
        "Both algorithms return an empty list.",
        "Bubble Sort stops early because no swaps are needed.",
        "Bubble Sort requires the maximum number of swaps.",
        "Duplicate values are preserved in the sorted output.",
        "No sorting operations are required."
    ]

    # Test both algorithms against Python's built-in sorted function.
    for (label, values), explanation in zip(edge_cases, explanations):
        print("\nTest:", label)
        print("Original:", values)
        print("Bubble Sort:", bubble_sort(values))
        print("Merge Sort:", merge_sort(values))
        print("Explanation:", explanation)

        assert bubble_sort(values) == sorted(values)
        assert merge_sort(values) == sorted(values)

    print("\nAll edge case tests passed.")

    # ===============================
    # ADDITIONAL PERFORMANCE ANALYSIS
    # ===============================

    print("\n=== PERFORMANCE COMPARISON ===")

    # Generate reproducible datasets for a fair comparison.
    generator = random.Random(42)

    for size in [100, 500, 1000]:
        dataset = [
            generator.randint(1, 10000)
            for _ in range(size)
        ]

        # Measure Bubble Sort execution time.
        start = perf_counter()
        bubble_result = bubble_sort(dataset)
        bubble_time = perf_counter() - start

        # Measure Merge Sort execution time.
        start = perf_counter()
        merge_result = merge_sort(dataset)
        merge_time = perf_counter() - start

        # Verify that both algorithms return correct results.
        assert bubble_result == sorted(dataset)
        assert merge_result == sorted(dataset)

        print(f"\nDataset size: {size}")
        print(f"Bubble Sort: {bubble_time:.6f} seconds")
        print(f"Merge Sort: {merge_time:.6f} seconds")
        print("Results match:", bubble_result == merge_result)

    # ===============================
    # REAL-WORLD STREAMING EXAMPLE
    # ===============================

    print("\n=== STREAMING RECOMMENDATIONS ===")

    # Store negative rating scores to sort highest ratings first.
    # Original positions preserve the order of equally rated titles.
    content = [
        (85, "Ocean Stories"),
        (98, "Final Championship"),
        (92, "Space Adventures"),
        (98, "Season Premiere"),
        (76, "Travel Diaries")
    ]

    recommendations = [
        (-rating, index, title)
        for index, (rating, title) in enumerate(content)
    ]

    ranked_content = merge_sort(recommendations)

    print("Recommended content ranked by rating:")

    for negative_rating, index, title in ranked_content:
        print(f"{title}: {-negative_rating}")

    print("\nEqual ratings retain their original order.")


if __name__ == "__main__":
    main()
