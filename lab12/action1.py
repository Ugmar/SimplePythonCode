def act_1(text):
    # Прохожим по каждой строке текста
    for index_string, string in enumerate(text):
        i = 0
        # удаляем ведущие пробелы
        while string[i] == ' ':
            i += 1
        string = string[i:]
        while i < len(string):
            start = i
            # Срезаем множественные пробелы между словами
            while string[i] == ' ' and string[i + 1] == ' ':
                i += 1
            # Если нашли такие пробелы, то срезаем
            if start != i:
                string = string[:start] + string[i:]
                # Обновляем индекс
                i -= (i - start - 1)
            i += 1
        # Заменяем в исходном тексте строку
        text[index_string] = string
    return text
