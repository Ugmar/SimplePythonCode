from action1 import act_1


def act_3(text):
    # удаляем ведущие и промежуточные пробелы
    text = act_1(text)
    # длина максимальной строки
    max_len = 0
    for string in text:
        # обновляем длину максимальной строки
        max_len = max(max_len, len(string))

    for index_string, string in enumerate(text):
        # количество слов в строке
        count_words = 0
        i = 1
        # считаем количество слов в строке
        while i < len(string) - 1:
            while string[i] == ' ':
                i += 1
            if string[i - 1] == ' ':
                count_words += 1
            i += 1
        # количество символов необходимое для выравнивания
        count_add = max_len - len(string)
        # количество пробелов добавляемых к каждому слову
        add_for_all = count_add // count_words
        # остаток пробелов для равенства длины строк
        add_for_any = (count_add % count_words) + 1
        i = 1
        while i < len(string) - 1:
            while string[i] == ' ':
                i += 1
            if string[i - 1] == ' ':
                # добавление пробелов после слова
                string = string[:i] + ' ' * (add_for_all + int(add_for_any > 0)) + string[i:]
                i += add_for_all + int(add_for_any > 0)
                add_for_any -= 1
            i += 1
        # изменяем исходный текст
        text[index_string] = string
    return text
