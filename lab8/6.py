# Марчуков Антон ИУ7-15Б
# Выполнить транспонирование квадратной матрицы.

n = int(input('Введите размер матрицы: '))
# Ввод порядка матрицы, если положителен выполняем код иначе ошибка
if n > 0:
    # создаем матрицу
    matrix = [list(map(int, input('Введите элементы матрицы: ').split())) for _ in range(n)]
    # вывод исходной матрицы
    print('Исходная Матрица')
    for i in range(n):
        for j in range(n):
            print('{:^5}'.format(matrix[i][j]), end='\t')
        print()

    #транспонирование
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    #вывод транспонированной матрицы
    print('Транспонированная матрица')
    for i in range(n):
        for j in range(n):
            print('{:^5}'.format(matrix[i][j]), end='\t')
        print()
else:
    print('Отрицательный порядок матрицы')
