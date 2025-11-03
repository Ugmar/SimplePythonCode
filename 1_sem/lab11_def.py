import random
import time


def quick_sort(list_sort, func_el, permutation=0):
    if len(list_sort) <= 1:
        return list_sort, permutation
    # индекс середины списка
    support_el = func_el(list_sort)
    index = len(list_sort) // 2
    # массивы больше, меньше равны опорному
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
    l, pl = quick_sort(l, func_el, permutation)
    # рекурсивно сортируем часть больше опорного
    r, pr = quick_sort(r, func_el, permutation)
    return l + eq + r, pl + pr


def avg(list_input):
    if list_input:
        return sum(list_input) / len(list_input)
    return 0


def moda(list_input):
    d = [0] * 10_001
    for i in list_input:
        d[i] += 1
    max_count = max(d)
    for i in range(len(d)):
        if d[i] == max_count:
            return i


def midlle(list_input):
    return list_input[len(list_input) // 2]


def random_el(list_input):
    return list_input[random.randint(0, len(list_input) - 1)]


def first_el(list_input):
    return list_input[0]


def create_value():
    value = []
    for func in [avg, moda, midlle, random_el, first_el]:
        start = time.time_ns()
        list_sort, k1 = quick_sort(list_input, func)
        finish = time.time_ns()
        t1 = finish - start
        value.append(t1)
        value.append(k1)
    return value


N = int(float(input('Введите размер массива: ')))
list_input = [random.randint(0, 10_000) for _ in range(N)]
(t1, k1, t2, k2,
 t3, k3, t4, k4, t5, k5) = create_value()
print(f'| {" ":<40} | {"время": ^10}(нc) | {"перестановки":^20} |')
print('-' * 86)
print(f'| {"Среднее арифметическое":<40} | {t1:^10}     | {k1:^20} |')
print(f'| {"Мода":<40} | {t2:^10}     | {k2:^20} |')
print(f'| {"Серединный элемент":<40} | {t3:^10}     | {k3:^20} |')
print(f'| {"Рандомный элемент":<40} | {t4:^10}     | {k4:^20} |')
print(f'| {"Первый элемент":<40} | {t5:^10}     | {k5:^20} |')

