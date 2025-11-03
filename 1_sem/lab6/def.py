#Марчуков Антон ИУ7-15Б
#Защита 6 лабы
# максимальное 2 заменить на среднее ариф. положительных
n = int(input('Введиете длину списка: '))
list_def = []
for i in range(n):
    list_def.append(int(input(f'Введите значение {i} элемента списка: ')))

avg = 0
len_avg = 0
max_el = -1e9
max_2_el = -1e9
ind_max_el = None
ind_max_2_el = None
for i in range(n):
    if list_def[i] > 0:
        avg += list_def[i]
        len_avg += 1
    if list_def[i] > max_el:
        max_2_el = max_el
        max_el = list_def[i]
        ind_max_2_el = ind_max_el
        ind_max_el = i
    elif list_def[i] >= max_2_el:
        ind_max_2_el = i
        max_2_el = list_def[i]


if n < 0:
    print('Отрицательная длина списка')
elif n == 0:
    print('Пустой список')
else:
    if len_avg != 0:
        list_def[ind_max_2_el] = '{:.5g}'.format(avg / len_avg)
    else:
        list_def[ind_max_2_el] = 0

    for i in range(n):
        print(f'{i} элемент списка = {list_def[i]}')