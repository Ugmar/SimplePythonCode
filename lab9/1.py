# Марчуков Антон ИУ7-15Б
# Даны два одномерных целочисленных массива A и B. Сформировать матрицу
# M, такую что 𝑚𝑖𝑗 = 𝑎𝑖* 𝑏𝑗
# Определить количество полных квадратов в каждой строке матрицы. Записать
# значения в массив S. Напечатать матрицу M в виде матрицы и рядом столбец S


# Ввод массивов А и В
a = list(map(int, input('Введите элементы массива А: ').split()))
b = list(map(int, input('Введите элементы массива B: ').split()))

# Проверка на ненулевой массив
while not a or not b:
    print('Один или более списков пусты')
    a = list(map(int, input('Введите элементы массива А: ').split()))
    b = list(map(int, input('Введите элементы массива B: ').split()))
# создаем матрицу М и массив S
m = [[0] * len(b) for _ in range(len(a))]
s = [0] * len(a)
# Длина максимального элемента(используется для форматирования вывода)
max_len_print = 0
for i in range(len(a)):
    # количество полных квадратов в данной строке
    count_square = 0
    for j in range(len(b)):
        m[i][j] = a[i] * b[j]

        # Обновляем максимальную длину символа
        len_el = len(str(m[i][j]))
        if len_el > max_len_print:
            max_len_print = len_el

        # проверка на полный квадрат
        if m[i][j] >= 0:
            if (m[i][j]) ** 0.5 % 1 == 0:
                count_square += 1
    s[i] = count_square

    # Обновляем максимальную длину элемента
    len_el = len(str(s[i]))
    if len_el > max_len_print:
        max_len_print = len_el

# Вывод
print('Полученная матрица')
for i in range(len(a)):
    for j in range(len(b)):
        print(f'{m[i][j]:>{max_len_print}}', end='\t')
    print(f'{s[i]:>{max_len_print}}')
