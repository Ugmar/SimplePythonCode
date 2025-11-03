# Марчукков Антон Игоревич ИУ7-15Б
# Удаление элемента с заданным индексом,
# с использованием любых средств Python

# Ввод элемента и его индекса
index = int(input('Введите индекс, который нужно удалить: '))

# Ввод списка
n = int(input('Введите длину списка: ')) #Длина списка
list_2a = [0] * n
for i in range(n):
    list_2a[i] = int(input('Введите элемент списка: '))

# Проверка индекса и длины списка
index_greater_len = False  # индекс больше длины
index_less_zero = False  # отрицательный индекс
if index >= n:
    index_greater_len = True
elif index < 0:
    index_less_zero = True
else:
    list_2a.pop(index)

# Вывод
if index_greater_len:
    print('Индекс больше длины')
elif index_less_zero:
    print('Отрицательный индекс')
else:
    if n - 1 == 0:
        print('Список пустой')
    else:
        for i in range(len(list_2a)):
            print(f'{i} элемент списка = {list_2a[i]}')
