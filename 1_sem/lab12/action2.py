from action1 import act_1


def act_2(text):
    # удаляем ведущие и промежуточные пробелы
    text = act_1(text)
    # длина максимальной строки
    max_len = 0
    for string in text:
        # находим максимальную строку
        max_len = max(max_len, len(string))
    for index_string in range(len(text)):
        string = text[index_string]
        if len(string) < max_len:
            # добавляем в начале строки количество пробелов равное разнице длин строк
            count_space = max_len - len(string)
            text[index_string] = ' ' * count_space + string
    return text
