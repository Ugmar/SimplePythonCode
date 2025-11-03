# Марчуков Антон ИУ7-15Б
# Переставить местами строки с наибольшим и наименьшим количеством
# отрицательных элементов

# Ввода размеров матрицы
m, n = map(int, input('Введите количество строк и столбцов в матрице ').split())
# Если размеры положительны выполняем код
# иначе выводим ошибку об отрицательном размере матрицы
if m > 0 and n > 0:
    # Ввод матрицы
    matrix = [list(map(int, input('Введите элементы строки ').split())) for _ in range(m)]
    # Вывод исходной матрицы
    print('Исходная Матрица')
    for i in range(m):
        for j in range(n):
            print('{:^5}'.format(matrix[i][j]), end='\t')
        print()

    min_count_ls = n + 1  # Минимальное количество отрицательных элементов
    max_count_ls = 0  # Максимальное количество отрицательных элементов
    index_min_line = 0  # Индекс строки с минимальным количеством отрицательных элементов
    index_max_line = 0  # Индекс строки с максимальным количеством отрицательных элементов
    # Проходим по каждой строке матрицы и считаем количество отрицательных элементов в строке
    for line in range(m):
        count_ls = 0
        for el in matrix[line]:
            if el < 0:
                count_ls += 1
        # Находим строку с минимальным и максимальным количеством отрицательных элементов
        if count_ls > max_count_ls:
            max_count_ls = count_ls
            index_max_line = line
        if count_ls < min_count_ls:
            min_count_ls = line
            index_min_line = line
    # меняем местами максимальную и минимальную строку
    if index_max_line != index_min_line:
        matrix[index_min_line], matrix[index_max_line] = matrix[index_max_line], matrix[index_min_line]
    # Вывод полученной матрицы
    print('Полученная Матрица')
    for i in range(m):
        for j in range(n):
            print('{:^5}'.format(matrix[i][j]), end='\t')
        print()
else:
    print('Отрицательный размер матрицы')
