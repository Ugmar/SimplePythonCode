# Марчуков Антон ИУ7-15Б
# Написать программу для демонстрации работы метода быстрой сортировки на
#  примере массива целых чисел
#  1. сначала отсортировать заданный пользователем массив для доказательства
#  корректности работы алгоритма;
#  2. затем составить таблицу замеров времени сортировки списков трёх различных
#  (заданных пользователем) размерностей и количества перестановок в каждом
#  из них

import time
import random


# Быстрая сортировка
def quick_sort(list_sort, permutation=0):
    if len(list_sort) <= 1:
        return list_sort, permutation
    #опорный элемент
    support_el = sum(list_sort) / len(list_sort)
    # индекс середины списка
    index = len(list_sort) // 2
    #массивы больше, меньше равны опорному
    l, eq, r = [], [], []
    for ind_el in range(len(list_sort)):
        if list_sort[ind_el] < support_el:
            # счетчик перестановок
            if ind_el > index:
                permutation += 1
            l.append(list_sort[ind_el])
        elif list_sort[ind_el] == support_el:
            eq.append(list_sort[ind_el])
        else:
            if ind_el < index:
                permutation += 1
            r.append(list_sort[ind_el])
    # рекурсивно сортируем часть меньшую опорного
    l, pl = quick_sort(l, permutation)
    # рекурсивно сортируем часть больше опорного
    r, pr = quick_sort(r, permutation)
    return l + eq + r, pl + pr

# Создание 3 массивов по количеству элементов в нем
def create_list(N):
    list_sorted = list(range(N))
    list_random = [random.randint(-1000, 10000) for _ in range(N)]
    list_reverse = list(range(N, 0, -1))
    return list_sorted, list_random, list_reverse

# Вычисляет время и перестановок для каждого списка
def create_value(list_1, list_2, list_3):
    list_all = (list_1, list_2, list_3)
    list_value = []
    for list_n in list_all:
        for m in list_n:
            start = time.time_ns()
            _, k = quick_sort(m)
            finish = time.time_ns()
            t = finish - start
            list_value.append(t)
            list_value.append(k)
    return list_value

# Проверка корректности размеров массива
def correct_float_input(n):
    return n.replace('e', '', 1).isdigit()


# Переменная error отвечает за присутствие ошибки во входных данных
error = True
# Ввод массива и проверка его на корректность
while error:
    try:
        n = int(input('Введите количество элементов в массива: '))
        if n > 0:
            list_input = [0] * n
            for i in range(n):
                el = int(input('Введите элемент массива: '))
                list_input[i] = el
            error = False
        else:
            print('Количество элементов в массиве должно быть больше 0')

    except ValueError:
        print('Не числовые символы присутствуют во входных данных')

# Сортируем введенный массив
print(f'Исходный массив: {list_input}')
list_sort, permutation = quick_sort(list_input)
print(f'Сортированный массив: {list_sort}')
# Ввод и проверка размеров массива
error = True
while error:
    N1, N2, N3 = input('Введите 3 размерности массивов: ').split()
    if not (correct_float_input(N1) and correct_float_input(N2) and correct_float_input(N3)):
        print('Не числовой размер')
    else:
        error = False
        # обработка включая экспоненциальной запись
        N1, N2, N3 = int(float(N1)), int(float(N2)), int(float(N3))

# создаем переменные для каждого списка отвечающие за время и перестановки
(t1, k1, t4, k4, t7, k7,
 t2, k2, t5, k5, t8, k8,
 t3, k3, t6, k6, t9, k9) = create_value(create_list(N1), create_list(N2), create_list(N3))
# Вывод таблицы
print('-' * 162)
print(f'| {" ":<40} | {N1:^34}    | {N2:^32}     | {N3:^32}     |')
print('-' * 162)
print(f'| {" ":<40} | {"время": ^10}(нc) | {"перестановки":^20} | {"время": ^10}(нc) | '
                             f'{"перестановки":^20}| {"время": ^10}(нc) | {"перестановки":^20}|')
print('-' * 162)
print(f'| {"Упорядоченный список":<40} | {t1:^10}     | {k1:^20} | {t2:^10}     | '
                             f'{k2:^20}| {t3:^10}     | {k3:^20}|')
print('-' * 162)
print(f'| {"Случайный список":<40} | {t4:^10}     | {k4:^20} | {t5:^10}     | '
                             f'{k5:^20}| {t6:^10}     | {k6:^20}|')
print('-' * 162)
print(f'| {"Упорядоченный в обратном порядке список":<40} | {t7:^10}     | {k7:^20} | {t8:^10}     | '
                             f'{k8:^20}| {t9:^10}     | {k9:^20}|')
print('-' * 162)