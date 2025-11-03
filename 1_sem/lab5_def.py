from math import sin, ceil

x0 = float(input('Введите начальное значение x: '))
xn = float(input('Введите конечное значение x: '))
h = float(input('Введите шаг: '))

len_graph = 100
count_it = int(abs(xn - x0) // h) + 1
notch = 2
min_y1, max_y1 = 10 ** 15, -10 ** 15
eps = 1e-8
if x0 > xn:
    print(f'Начальное значение больше конечного')
elif h <= 0 or h > abs(xn - x0):
    print('Некорректный шаг')
else:
    i = 0
    x = x0
    while i < count_it:
        y = sin(x) - 1
        if eps < (min_y1 - y):
            min_y1 = y
        if (y - max_y1) > eps:
            max_y1 = y

        i += 1
        x += h
    val_in_symbol = (max_y1 - min_y1) / len_graph

    step_notch = (max_y1 - min_y1) / (notch - 1)

    count_symbol_for_notch = ceil(len_graph / notch)

    print(' ' * 10, end='')
    index_zero = len_graph - 1
    j = 0
    while j < notch:
        print(f'{min_y1 + j * step_notch:^{count_symbol_for_notch}.4g}', end='')
        j += 1
    print()

    x = x0
    k = 0
    while k < count_it:
        y = sin(x) - 1
        index_star = 1
        if (y - min_y1) // val_in_symbol > index_star:
            index_star = int((y - min_y1) // val_in_symbol)
        string_print = (f'{x:<10.2g} |' + ' ' * (index_star - 1) + '*')
        if index_zero > index_star:
            string_print = (f'{x:<10.2g} |' + ' ' * (index_star - 1) +
                            '*' + ' ' * (index_zero - index_star) + '|')
        print(string_print)
        x += h
        k += 1