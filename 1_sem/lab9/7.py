# Марчуков Антон ИУ7-15Б
# Ввести трёхмерный массив (массив матриц размера X*Y*Z). Вывести срез
# массива по большему измерению, индекс среза – середина размерности с
# округлением в меньшую сторону.

# Ввод размеров матрицы
x, y, z = map(int, input('Ведите размеры матрицы x, y, z: ').split())
while x <= 0 or y <= 0 or z <= 0:
    print('Размеры матрицы должны быть больше 0')
    x, y, z = map(int, input('Ведите размеры матрицы x, y, z: ').split())

# Матрица m
m = [[[]] * y for _ in range(x)]
error = False
for i in range(x):
    if not error:
        for j in range(y):
            if not error:
                # Ввод строки (длина должна быть = z)
                a = list(map(int, input().split()))
                # Проверка длины строки
                if len(a) == z:
                    m[i][j] = a
                else:
                    print('Количество элементов должно ровняться z')
                    error = True
if not error:
    # Нахождение максимума
    if x >= y and x >= z:
        # Срез по оси x
        cut = x // 2
        m = m[:cut]
        m_cut = []
        for row in m:
            m_cut.extend(row)
    elif y >= x and y >= z:
        # Срез по оси y
        cut = y // 2
        m_cut = []
        for i in range(x):
            for j in range(cut):
                m_cut.append(m[i][j])
    elif z >= x and z >= y:
        # Срез по оси z
        cut = z // 2
        m_cut = []
        for i in range(x):
            for j in range(y):
                el = []
                for k in range(cut):
                    el.append(m[i][j][k])
                m_cut.append(el)

    #Длина максимального элемента для вывода матрицы
    max_len_el = 0
    # Обновление максимальной длины элемента
    for i in range(len(m_cut)):
        for j in range(len(m_cut[i])):
            len_el = len(str(m_cut[i][j]))
            if len_el > max_len_el:
                max_len_el = len_el

    # Вывод "срезанной" матрицы
    print('Исходная матрицы')
    for i in range(len(m_cut)):
        for j in range(len(m_cut[i])):
            print(f'{m_cut[i][j]:>{max_len_el}}', end='\t')
        print()
