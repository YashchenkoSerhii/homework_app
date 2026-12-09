def bubble_sort(arr):
    numbers = arr.copy()

    for i in range(len(numbers) - 1):
        for j in range(len(numbers) - 1 - i):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

    return numbers


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        middle = (low + high) // 2

        if arr[middle] == target:
            return middle
        if arr[middle] < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1


def bfs(graph, start):
    visited = {start}
    queue = [start]
    order = []

    while queue:
        node = queue.pop(0)
        order.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


# Сортуємо список бульбашкою
numbers = [34, 10, 98, 20, 76]
sorted_numbers = bubble_sort(numbers)
print("Завдання 1. Відсортований список:", sorted_numbers)

# Шукаємо числа у відсортованому списку
print("Завдання 2. Індекс числа 76:", binary_search(sorted_numbers, 76))
print("Завдання 2. Індекс числа 50:", binary_search(sorted_numbers, 50))

# Обходимо граф у ширину
graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": [],
}
print("Завдання 3. Обхід графа BFS:", bfs(graph, "A"))
