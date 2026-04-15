"""
PROBLEM 1: Sum of Distinct Elements
Description: Finds the sum of all elements present in either set but not in both.
Uses nested loops as per checkpoint instructions.
"""
def sum_distinct_elements(set1, set2):
    total_sum = 0

    # Check elements in set1 not present in set2
    for element1 in set1:
        found = False
        for element2 in set2:
            if element1 == element2:
                found = True
                break
        if not found:
            total_sum += element1

    # Check elements in set2 not present in set1
    for element2 in set2:
        found = False
        for element1 in set1:
            if element2 == element1:
                found = True
                break
        if not found:
            total_sum += element2

    return total_sum


"""
PROBLEM 2: Dot Product and Orthogonality
"""

# Function to calculate dot product
def dot_product(v1, v2):
    ps = 0
    # Assuming v1 and v2 are the same length
    for i in range(len(v1)):
        ps += v1[i] * v2[i]
    return ps

# Procedure-like function to check orthogonality for n pairs
def check_orthogonality(vector_pairs):
    for i, (v1, v2) in enumerate(vector_pairs):
        result = dot_product(v1, v2)
        
        if result == 0:
            print(f"Pair {i+1}: The vectors are orthogonal.")
        else:
            print(f"Pair {i+1}: The vectors are NOT orthogonal (Dot Product: {result}).")


# --- TESTING THE SOLUTIONS ---
if __name__ == "__main__":
    print("--- Problem 1 ---")
    set_a = [3, 1, 7, 9]
    set_b = [2, 4, 1, 9, 3]
    print(f"Sum of distinct elements: {sum_distinct_elements(set_a, set_b)}")

    print("\n--- Problem 2 ---")
    test_pairs = [
        ([1, 0], [0, 1]), # Orthogonal
        ([1, 2], [3, 4])  # Not orthogonal
    ]
    check_orthogonality(test_pairs)