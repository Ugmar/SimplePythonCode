# Марчуков Антон ИУ7-15Б
# Переставить местами столбцы с максимальной и минимальной суммой
# элементов.

# Ввод размера матрицы
m, n = map(int, input('Введите количество строк и столбцов в матрице ').split())

# Если размеры положительны выполняем код, иначе вывод сообщение об ошибке
if m > 0 and n > 0:
    # Создаем матрицу
    matrix = [list(map(int, input('Введите элементы строки ').split())) for _ in range(m)]
    # Вывод исходной матрицы
    print('Исходная Матрица')
    for i in range(m):
        for j in range(n):
            print('{:^5}'.format(matrix[i][j]), end='\t')
        print()
    # Максимальная сумма столбца
    max_sum = 0
    # минимальная сумма столбца
    min_sum = 0
    for row in range(m):
        min_sum += matrix[row][0]
    max_sum = min_sum
    # Индекс столбца с минимальной и максимальной суммой
    index_min_col = 0
    index_max_col = 0
    # Проходим по столбцам матрицы, считаем сумму для каждого
    for col in range(1, n):
        # сумма элементов для текущего столбца
        current_sum = 0
        for row in range(m):
            current_sum += matrix[row][col]
        # Нахождение минимального и максимального столбца
        if current_sum > max_sum:
            max_sum = current_sum
            index_max_col = col
        if current_sum < min_sum:
            min_sum = current_sum
            index_min_col = col
    # Смена минимального и максимального столбца
    if index_max_col != index_min_col:
        for row in range(m):
            matrix[row][index_min_col], matrix[row][index_max_col] = (matrix[row][index_max_col],
                                                                  matrix[row][index_min_col])
    # Вывод полученной матрицы
    print("Полученная Матрица:")
    for i in range(m):
        for j in range(n):
            print('{:^5}'.format(matrix[i][j]), end='\t')
        print()

else:
    print('Отрицательный размер матрицы')
