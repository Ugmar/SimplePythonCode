# Марчукков Антон Игоревич ИУ7-15Б 3 Вариант
# поменять минимальный положительный и максимальный положительный

# Ввод списка
n = int(input('Введите длину списка: '))
list_5 = [0] * (n + 1)
for i in range(n):
    list_5[i] = int(input('Введите элемент списка: '))

ind_max_el = 0  # Индекс максимального элемента
ind_min_el = 0  # Индекс минимального элемента
for i in range(len(list_5)):
    # проверка на максимальность с учетом положительности
    if list_5[i] > list_5[ind_max_el] and list_5[i] > 0:
        ind_max_el = i
    # проверка на минимальности с учетом положительности
    if 0 < list_5[i] < abs(list_5[ind_min_el]):
        ind_min_el = i
# смена максимального и минимального местами
list_5[ind_max_el], list_5[ind_min_el] = list_5[ind_min_el], list_5[ind_max_el]

# вывод полученого списка
for i in range(len(list_5)):
    print(f'{i} элемент списка = {list_5[i]}')
