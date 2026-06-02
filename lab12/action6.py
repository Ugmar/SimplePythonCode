def act_6(text):
    # Проходим по каждой строке текста
    for ind, string in enumerate(text):
        # увеличиваем длину строки на 1
        string = string + 'f'
        # начало арифметического выражения
        start = 0
        # конец арифметического выражения
        finish = 0
        i = 0
        # Флаг обозначающий начало арифметического выражения
        digits = False
        while i < len(string):
            a = len(string)
            # Если элемент число проверяем является он частью выражения или является его началом
            if string[i].isdigit():
                if not digits:
                    start = i
                    finish = i
                    digits = True
                finish += 1
            # Если элемент операция, то проверяем на существование выражения
            elif string[i] in '*+':
                if finish - start > 0:
                    # Если до этой операции в выражение так же операция, то вычисляем найденное выражение
                    if string[finish - 1] in '*+':
                        finish -= 1
                        digits = False
                        # результат вычисления
                        res = calc(string[start: finish])
                        # изменение исходной строки
                        string = string[:start] + res + string[finish:]
                        # изменение счетчика согласно изменениям
                        i += len(res) - finish + start - 1
                        start = 0
                        finish = 0
                    else:
                        finish += 1
            else:
                # Если пришел "мусор", то проверяем на существование выражения
                a = string[i - 1]
                if finish - start > 0 and string[finish - 1] not in '+*':
                    # Если выражение существует, то вычисляем его и перезаписываем строку
                    res = calc(string[start: finish])
                    string = string[:start] + res + string[finish:]
                    i += len(res) - finish + start - 1
                    start = 0
                    finish = 0
                digits = False
            i += 1
        # заменяем в исходном тексте строку
        text[ind] = string[:-1]
    return text


# Функция вычисления выражения
def calc(string):
    if len(string) == 1:
        return string
    # строка разбитая на числа и операции в список
    list_el = []
    start = 0
    for i in range(len(string)):
        if string[i] in '+*':
            list_el.append(int(string[start:i]))
            list_el.append(string[i])
            start = i + 1
    list_el.append(int(string[start:]))
    i = 0
    # Сначала выполняем умножение, если оно есть в выражение
    if '*' in list_el:
        while i < len(list_el):
            if list_el[i] == '*':
                # перемножаем два соседних элемента от знака, и удаляем посчитанные значения
                list_el[i - 1] = list_el[i - 1] * list_el[i + 1]
                list_el.pop(i)
                list_el.pop(i)
                i -= 1
            i += 1
    # Выполняем аналогичную операцию для сложения
    i = 0
    while i < len(list_el):
        if list_el[i] == '+':
            list_el[i - 1] = list_el[i - 1] + list_el[i + 1]
            list_el.pop(i)
            list_el.pop(i)
            i -= 1
        i += 1
    # В конце в списке находится только 1 число - результат выражения
    return str(list_el[0])
