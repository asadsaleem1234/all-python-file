import numpy as np

# Original matrix A
A = np.array([[3, 3],
              [2, 3],
              [3, 1],
              [2, 1],
              [1, 1],
              [2, 2]])

# Sort by both columns (second column first, then first column)

sorted_A = A[np.lexsort((A[:, 1], A[:, 0]))]
sort_matrix = np.sort(A,axis=1)

print("Matrix sorted by both columns:")
print(sorted_A)
