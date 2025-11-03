def count_words(sentence):
    count = 0
    # счетчик элементов предложения
    j = 1
    # считаем количество слов в строке
    while j < len(sentence) - 1:
        while sentence[j] == ' ':
            j += 1
        if sentence[j - 1] == ' ':
            count += 1
        j += 1
    return count

def act_7(text):
    # текущее предложение
    sentence = ''
    # максимальное количество слов
    max_words = 0
    # индекс максимального предложения
    index_max_sentence = 0
    #индекс текущего предложения
    index_sentence = 0
    # предложение с максимальным количеством слов
    max_sentence = ''
    # Рассматриваем каждую строку
    for string in text:
        # Если произошел переход на новую строку, то после слова должен стоять пробел
        if sentence != '':
            sentence += ' '
        # Формируем предложение
        for i in range(len(string)):
            sentence += string[i]
            # окончание предложения
            if string[i] in '.!?':
                current_count_words = count_words(sentence)
                # обновляем максимальное предложение и количество слов
                if current_count_words > max_words:
                    max_words = current_count_words
                    max_sentence = sentence
                    index_max_sentence = index_sentence
                sentence = ''
                index_sentence += 1

    # Начало слова
    start = 0
    # Конец слова
    finish = 0
    # начало и конец минимального слова в максимальном предложение
    min_start, min_finish = -1, -1
    for i in range(len(max_sentence)):
        # Окончание слова
        if max_sentence[i] in ',.!? ':
            finish = i
            # Найденное слово должно быть меньше минимального
            if ((finish - start < min_finish - min_start or min_start == min_finish == -1)
                    and max_sentence[start:finish] != ''):
                min_start, min_finish = start, finish
            start = finish + 1
    # проверка последнего слова
    if start < len(max_sentence):
        finish = len(max_sentence)
        if finish - start < min_finish - min_start:
            min_start, min_finish = start, finish

    # Вывод найденных элементов
    print('Предложение с максимальным количеством слов: ')
    print(max_sentence)
    print()
    print(f'Самое короткое слово в самом длинном предложение: {max_sentence[min_start:min_finish]}')
    print()
    # Произошел ли переход предложения на новую строку
    next_string = False
    # Количество найденных предложений
    count_dot = 0
    # Количество символов прошедших с начала предложения ( при переходе на новую строку)
    last_string = 0
    for index, string in enumerate(text):
        # Если произошел переход на новую строку проверяем находится ли удаляемое слово в данной строке
        if next_string:
            if len(string) > min_start - last_string - 1:
                # удаление слова
                string = string[:min_start - last_string - 1] + string[min_finish - last_string:]
                # замена строки в исходном тексте
                text[index] = string
                return text
            else:
                # Переход на еще одну строку -> добавление количества символом от этой строки
                last_string += len(string) + 1
        else:
            for i in range(len(string)):
                if not next_string:
                    # Считаем количество встреченных предложений
                    if string[i] in '!.?':
                        count_dot += 1
                    # Если нашли нужное предложение, то проверяем находится ли удаляемое слово в данной строке
                    if count_dot == index_max_sentence:
                        if i + 1 + min_finish <= len(string):
                            # Если находится, то удаляем
                            string = string[:i + 1 + min_start] + string[i + 1 + min_finish:]
                            text[index] = string
                            return text
                        else:
                            # Если не находится, то ищем его в следующих строках
                            next_string = True
                            last_string = len(string) - i - 1