# Марчукков Антон Игоревич ИУ7-15Б 4 Вариант
# найти наиболее длинную непрерывную убывающую последовательность простых чисел

# Ввод списка
n = int(input('Введите длину списка: '))
list_4 = [0] * n
for i in range(n):
    list_4[i] = int(input('Введите элемент списка: '))

start, end = -1, -1  # начало/конец текущей подходящей последовательности
max_start, max_end = -2, -3  # начало/конец максимальной подходящей последовательности
for ind_el in range(len(list_4)):
    el_is_prime = True
    if list_4[ind_el] <= 1:  # числа меньшие 1 не входят в множество простых
        el_is_prime = False
    else:
        # Проверка на простоту
        delit = 2
        while el_is_prime and delit < int(list_4[ind_el] ** 0.5) + 1:
            if list_4[ind_el] % delit == 0:
                el_is_prime = False
            delit += 1
        # for delit in range(2, int(list_4[ind_el] ** 0.5) + 1):
        #     if list_4[ind_el] % delit == 0:
        #         el_is_prime = False
    if el_is_prime:
        # Если это число простое и последовательность длины 0,
        # то мы запоминаем начало этой последовательности
        if end - start == 0:
            start = ind_el
        else:
            if list_4[ind_el] >= list_4[ind_el - 1]:
                end = ind_el - 1
                # Проверка на максимальности найденной последовательности
                if end - start + 1 > max_end - max_start + 1:
                    max_start = start
                    max_end = end
                # Т.к. последовательность оборвалась на простом числе,
                # но оно не удовлетворяет условию убывания,
                # то следующая последовательность будет начинаться с данного элемента
                start = ind_el
    else:
        if end - start != 0:
            end = ind_el - 1
            # Проверка на максимальность найденной последовательности
            if end - start + 1 > max_end - max_start + 1:
                max_start = start
                max_end = end
            # Т.к. последовательность оборвалась составным числом,
            # то новая последовательность не известно, когда начнется
            start = -1
            end = -1

#Если мы нашли начало последовательности, но не нашли ее конец,
# это означает, что последовательность заканчивается концом списка
if start != -1 and end < start:
    end = n - 1
    if end - start + 1 > max_end - max_start + 1:
        max_start = start
        max_end = end

if n <= 0:
    print('Отрицательная длина списка')
elif max_end + max_start < 0:
    print('В данном списке нет удовлетворяющей последовательности')
else:
    print(f'Индекс начала последовательности = {max_start}')
    print(f'Длина последовательности = {max_end - max_start + 1}')
