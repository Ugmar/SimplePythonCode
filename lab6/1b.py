# Марчукков Антон Игоревич ИУ7-15Б
# Добавление элемента в заданное место
# алгоритмически

# Ввод элемента и его индекса
el = int(input('Введите значение элемента: '))
index = int(input('Введите индекс, в который нужно поместить элемент: '))

# Ввод списка
n = int(input('Введите длину списка: '))
list_1b = [0] * n
for i in range(n):
    list_1b[i] = int(input('Введите элемент списка: '))

# Проверка индекса и длины списка
index_greater_len = False  # индекс больше длины
index_less_zero = False  # отрицательный индекс
if index > n:
    index_greater_len = True
elif index < 0:
    index_less_zero = True
else:
    list_1b.append(0)
    # Производим сдвиг элементов от index до конца списка
    for k in range(len(list_1b) - 1, index, -1):
        list_1b[k] = list_1b[k - 1]

    # Заменяю необходимый индекс на элемент
    list_1b[index] = el

# Вывод
if index_greater_len:
    print('Индекс больше длины')
elif index_less_zero:
    print('Отрицательный индекс')
else:
    for i in range(len(list_1b)):
        print(f'{i} элемент списка = {list_1b[i]}')
