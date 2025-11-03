# Марчуков Антон ИУ7-15Б
# Даны 2 матрицы А и В. Получить матрицу С, равную произведению матриц А и
# В. Вывести все матрицы в виде матриц.

# Ввод

# Размеры первой матрицы
row1 = int(input('Введите количество строк матрицы А: '))
while row1 <= 0:
    print('Не натуральное количество строк матрицы')
    row1 =  int(input('Введите количество строк матрицы А: '))
col1 = int(input('Введите количество столбцов матрицы А: '))
while col1 <= 0:
    print('Не натуральное количество столбцов матрицы')
    col1 = int(input('Введите количество столбцов матрицы А: '))
# Ввод матрицы
a = [list(map(int, input('Введите элементы строки матрицы А: ').split())) for _ in range(row1)]
# Размеры второй матрицы
row2 = int(input('Введите количество строк матрицы B: '))
while row2 <= 0:
    print('Не натуральное количество строк матрицы')
    row2 = int(input('Введите количество строк матрицы B: '))
col2 = int(input('Введите количество столбцов матрицы B: '))
while col2 <= 0:
    print('Не натуральное количество столбцов матрицы')
    col2 = int(input('Введите количество столбцов матрицы B: '))
# Ввод матрицы
b = [list(map(int, input('Введите элементы строки матрицы B: ').split())) for _ in range(row2)]
error = False
# Проверка на условие произведения матриц
if col1 != row2:
    print('Данные матрицы нельзя перемножить')
    error = True
else:
    # Проверка размеров матрицы согласно заявленным
    for i in a:
        # Если мы уже определили, что в размере матрицы ошибка нет смысла проверять дальше
        if not error:
            # Количество столбцов в матрице должно соответствовать заявленному количеству
            if len(i) < col1:
                print('В матрице A не хватает столбцов')
                error = True
            elif len(i) > col1:
                print('В матрице A больше столбцов')
                error = True
    for i in b:
        # Если мы уже определили, что в размере матрицы ошибка нет смысла проверять дальше
        if not error:
            # Количество столбцов в матрице должно соответствовать заявленному количеству
            if len(i) < col2:
                print('В матрице B не хватает столбцов')
                error = True
            elif len(i) > col2:
                print('В матрице B больше столбцов')
                error = True

if not error:
    # Максимальная длина элемента для вывода
    max_len_el = 0
    # Матрица C = A * B
    c = [[0] * col2 for _ in range(row1)]
    for i in range(row1):
        for j in range(col2):
            el = 0
            for x in range(row2):
                el += b[x][j] * a[i][x]

            #обновляем максимальную длину элемента для вывода матрицы
            len_el = len(str(el))
            if max_len_el < len_el:
                max_len_el = len_el
            c[i][j] = el

    # Вывод
    print('Матрица A')
    for i in range(row1):
        for j in range(col1):
            print(f'{a[i][j]:>{max_len_el}}', end='\t')
        print()

    print('Матрица B')
    for i in range(row2):
        for j in range(col2):
            print(f'{b[i][j]:>{max_len_el}}', end='\t')
        print()

    print('Матрица C=A*B')
    for i in range(row1):
        for j in range(col2):
            print(f'{c[i][j]:>{max_len_el}}', end='\t')
        print()
