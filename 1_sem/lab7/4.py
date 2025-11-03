# Марчукков Антон Игоревич ИУ7-15Б
# Замена всех заглавных гласных английских букв на строчные

# Ввод списка строк
n = int(input('Введите длину списка: '))
list_4 = []
for i in range(n):
    list_4.append(input('Введите строку: '))

# Строка заглавных гласных английских букв
vowel_letter = 'AEUIO'
for ind in range(len(list_4)):
    for symbol in range(len(list_4[ind])):
        if list_4[ind][symbol] in vowel_letter:
            list_4[ind] = list_4[ind].replace(list_4[ind][symbol], list_4[ind][symbol].lower(), 1)

# Вывод полученных строк
for s in list_4:
    print(f'Полученная строка: {s}')