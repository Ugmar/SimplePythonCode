# Марчукков Антон Игоревич ИУ7-15Б
# Нахождение k экстремума в списке

# Ввод элемента и его индекса
k = int(input('Введите индекс, экстремума: '))

# Ввод списка
n = int(input('Введите длину списка: ')) #длина списка
list_3 = [0] * n
for i in range(n):
    list_3[i] = int(input('Введите элемент списка: '))

# Список экстремумов
ind_extremum = 0
extremum = 0
count_extremum = 0
if 0 < k < len(list_3):  # Проверка k на правильность
    for i in range(1, len(list_3) - 1):
        # Проверка на экстремум
        if (list_3[i - 1] < list_3[i] and list_3[i + 1] < list_3[i]) or (
                list_3[i - 1] > list_3[i] and list_3[i + 1] > list_3[i]):
            count_extremum += 1
            if count_extremum == k:
                ind_extremum = i
                extremum = list_3[i]

# Проверка на существование k экстремума
if k <= 0:
    print('Экстремум должен быть больше 0')
elif k >= len(list_3):
    print('Экстремум больше длины списка')
elif count_extremum < k:
    print(f'{k} экстремум не найден')
else:
    print(f'Индекс {k} экстремума = {ind_extremum}')
    print(f'Значение {k} экстремума = {extremum}')
