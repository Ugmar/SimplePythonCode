# Марчукков Антон Игоревич ИУ7-15Б
# Удаление элемента с заданным индексом
# алогоритмически


# Ввод элемента и его индекса
index = int(input('Введите индекс, который нужно удалить: '))

# Ввод списка
n = int(input('Введите длину списка: ')) #длина списка
list_2b = [0] * n
for i in range(n):
    list_2b[i] = int(input('Введите элемент списка: '))

# Проверка индекса и длины списка
index_greater_len = False  # индекс больше длины
index_less_zero = False  # отрицательный индекс
if index >= len(list_2b):
    index_greater_len = True
elif index < 0:
    index_less_zero = True
else:
    for k in range(index + 1, len(list_2b)):
        list_2b[k - 1] = list_2b[k]
    list_2b.pop(-1)
# Вывод
if index_greater_len:
    print('Индекс больше длины')
elif index_less_zero:
    print('Отрицательный индекс')
else:
    if n - 1 == 0:
        print('Список пустой')
    else:
        for i in range(len(list_2b)):
            print(f'{i} элемент списка = {list_2b[i]}')
