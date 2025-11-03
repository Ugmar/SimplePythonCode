# Марчукков Антон Игоревич ИУ7-15Б
# Удалить все положительные элементы за 1 цикл
# без del, pop,remove, срезов

list_1 = list(map(int, input('Введите элементы массива: ').split()))
index = 0
for el in list_1:
    if el <= 0:
        list_1[index] = el
        index += 1

list_1 = list_1[:index]
print(f'Список: {list_1}')
