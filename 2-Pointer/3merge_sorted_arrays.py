def merge_sorted_arrays(A, B):
    n = len(A)
    m = len(B)

    i = 0
    j = 0
    idx = 0

    res = [0] * (n + m)

    while i < n and j < m:
        if A[i] <= B[j]:
            res[idx] = A[i]
            i += 1
        else:
            res[idx] = B[j]
            j += 1

        idx += 1

    while j < m:
        res[idx] = B[j]
        idx += 1
        j += 1

    while i < n:
        res[idx] = A[i]
        idx += 1
        i += 1

    return res


# Example
A = [2, 4, 6, 8]
B = [1, 3, 5, 7]

print(merge_sorted_arrays(A, B))