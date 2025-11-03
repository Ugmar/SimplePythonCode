def act_4(text, word):
    # Обрабатываем каждую строку
    for ind, string in enumerate(text):
        # Начало слова
        start = 0
        # Конец слова
        finish = 0
        # Счетчик элемента цикла
        i = 0
        while i < len(string):
            # Окончание слова
            if string[i] in ',. !?':
                finish = i
                # Проверка найденного слова с исходным словом
                if string[start:finish].lower() == word:
                    # удаление слова
                    string = string[:start] + string[finish:]
                    finish = start
                start = finish + 1
            i += 1
        # проверка последнего слова
        if start > finish:
            finish = len(string)
            if string[start:finish].lower() == word:
                string = string[:start] + string[finish:]
        # изменяем исходный текст
        text[ind] = string
    return text
