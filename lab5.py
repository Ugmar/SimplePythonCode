# Марчуков Антон Игоревич ИУ7-15Б Вариант 24
# Написать программу, которая для заданных по варианту функций выведет таблицу
# значений этих функций на некотором отрезке и построит график одной из них.
# Программа должна позволить ввести начальное значение аргумента, конечное
# значение и шаг разбиения данного отрезка и вывести таблицу значений
from math import ceil, floor

x0 = float(input('Введите начальное значение x: '))
xn = float(input('Введите конечное значение x: '))
h = float(input('Введите шаг: '))

# длина графика
len_graph = 100
# количество значений x
count_it = int(abs(xn - x0) // h) + 1

# Погрешность
eps = 1e-8

if x0 > xn:
    print(f'Начальное значение больше конечного')
elif h <= 0:
    print('Некорректный шаг')
else:
    # Вывод шапки таблицы
    print('-------------------------------------------------')
    print('| {:^9} | {:^9} | {:^9} | {:^9} |'.format('x', 'y1', 'y2', 'y3'))
    print('|-----------------------------------------------|')
    # переменные для поиска минимального и максимального значения 1 функции для
    # 2 части лабораторной
    min_y1, max_y1 = 10 ** 15, -10 ** 15
    y3_min, x3_min = 10 ** 10, -10 ** 10

    # значение текущего x
    x = x0
    for i in range(count_it):
        # значение каждой функции для текущего x
        y1 = 2 ** x - 4 * x
        y2 = x ** 3 - 3 * x ** 2 + 1
        y3 = (y1 + y2) / 10

        # находение минимального и максимального y
        if eps < (min_y1 - y1):
            min_y1 = y1
        if (y1 - max_y1) > eps:
            max_y1 = y1
        if eps < (y3_min - y3):
            y3_min = y3
            x3_min = x

        # вывод таблицы
        print('| {:<9.4g} | {:<9.3g} | {:<9.3g} | {:<9.3g} |'.format(x, y1, y2, y3))
        x += h
    print('|-----------------------------------------------|')

    notch = int(input('Введите количество "засечек" от 4 до 8: '))
    # какое число вмещается в один символ
    val_in_symbol = (max_y1 - min_y1) / len_graph

    # нахождение шага для "засечек"
    step_notch = (max_y1 - min_y1) / (notch - 1)

    # сколько символов выделено на одну засечку
    count_symbol_for_notch = ceil(len_graph / notch)

    print(' ' * 7, end='')
    index_zero = None
    for i in range(notch):
        # Нахождение индекс нуля
        if min_y1 + i * step_notch < 0 < min_y1 + (i + 1) * step_notch:
            index_zero = count_symbol_for_notch // 2 + (i + 1) * count_symbol_for_notch
        # вывод засечек
        print(f'{min_y1 + i * step_notch:>{count_symbol_for_notch}.4g}', end='')
    print()

    x = x0
    for i in range(count_it):
        y = 2 ** x - 4 * x
        # Индекс звездочки
        index_star = 1
        if (y - min_y1) // val_in_symbol > index_star:
            index_star = int((y - min_y1) // val_in_symbol)
        string_print = (f'{x:<7.2g} |' + ' ' * (index_star - 1) + '*')
        # Расположение нуля относительно звездочки
        if index_zero:
            if  eps < (index_star - index_zero):
                string_print = (
                        f'{x:<7.2g} |' + ' ' * (index_zero - 1) + '|' +
                        ' ' * (index_star - index_zero - 1) + '*')
            elif (index_zero - index_star) > eps:
                a = (index_zero - index_star - 1)
                string_print = (f'{x:<7.2g} |' + ' ' * (index_star - 1) +
                                '*' + ' ' * (index_zero - index_star - 1) + '|')
        print(string_print)
        x += h
    print('Минимальное значение y3 = {:.7g}, при x = {:.7g}'.format(y3_min, x3_min))
