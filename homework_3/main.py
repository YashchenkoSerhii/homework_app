def max_cable_length(lengths, k):
    if not lengths or k <= 0:
        return 0

    left = 1
    right = max(lengths)
    answer = 0

    while left <= right:
        middle = (left + right) // 2
        pieces = 0

        for length in lengths:
            pieces += length // middle

        if pieces >= k:
            answer = middle
            left = middle + 1
        else:
            right = middle - 1

    return answer


if __name__ == "__main__":
    lengths = [10, 15, 20]
    k = 5
    print(max_cable_length(lengths, k))
