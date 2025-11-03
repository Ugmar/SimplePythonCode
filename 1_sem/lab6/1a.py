# Марчукков Антон Игоревич ИУ7-15Б
# Добавление элемента в заданное место,
# с использованием любых средств Python

# Ввод элемента и его индекса
el = int(input('Введите значение элемента: '))
index = int(input('Введите индекс, в который нужно поместить элемент: '))

# Ввод списка
n = int(input('Введите длину списка: '))
list_1a = [0] * (n + 1)
for i in range(n):
    list_1a[i] = int(input('Введите элемент списка: '))

# Проверка индекса и длины списка
index_greater_len = False  # индекс больше длины
index_less_zero = False  # отрицательный индекс
if index > len(list_1a):
    index_greater_len = True
elif index < 0:
    index_less_zero = True
else:
    # Вставка значение по индексу с помощью метода insert
    list_1a.insert(index, el)

# Вывод
if index_greater_len:
    print('Индекс больше длины')
elif index_less_zero:
    print('Отрицательный индекс')
else:
    for i in range(len(list_1a)):
        print(f'{i} элемент списка = {list_1a[i]}')
