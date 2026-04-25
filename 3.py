def sum_negative_between_min_max(arr):
    if len(arr) < 2:
        return 0  # Если элементов меньше двух, между ними ничего нет

    # Находим индексы максимального и минимального элементов
    max_idx = arr.index(max(arr))
    min_idx = arr.index(min(arr))

    # Определяем границы диапазона (левый и правый край)
    left = min(max_idx, min_idx)
    right = max(max_idx, min_idx)

    # Суммируем отрицательные элементы в диапазоне [left, right]
    sum_negatives = 0
    for i in range(left, right + 1):
        if arr[i] < 0:
            sum_negatives += arr[i]

    return sum_negatives

# Пример использования
A = [-10, -5, -2, 7, -1, 15]
result = sum_negative_between_min_max(A)
print(f"Сумма отрицательных элементов между максимальным и минимальным: {result}")