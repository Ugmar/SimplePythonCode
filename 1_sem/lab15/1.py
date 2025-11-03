# Марчуков Антон ИУ7-15Б
# Написать 3 независимые программы для работы с бинарными файлами из целых
# 32-битных чисел, каждая из которых будет реализовывать ввод чисел в файл (если
# файл существует - перезаписывать), соответствующее задание и вывод изменённого
# содержимого файла:
# 1. Удалить все нечетные числа, за один проход по файлу.

# количество байт на 1 число
size = 4
is_exit = True
while is_exit:
    try:
        # Количество чисел в файле
        n = int(input('Введите количество чисел, с которыми хотите работать: '))
        if n < 0:
            print('Количество чисел не может быть отрицательным')
        else:
            with open('file.bin', 'wb') as file_write:
                for _ in range(n):
                    # считываем числа и записываем их в бинарном виде в файл
                    digit = (int(input('Введите элемент файла: '))).to_bytes(size, byteorder='big', signed=True)
                    file_write.write(digit)
                is_exit = False
    except ValueError:
        print('Не числовые данные')

with open('file.bin', 'r+b') as file_change:
    # Позиция последнего четного элемента
    last_even = 0
    # количество нечетных элементов
    count = 0
    for _ in range(n):
        # байтовая запись числа
        byte_el = file_change.read(size)
        # число в нормальном виде
        el = int.from_bytes(byte_el, byteorder='big', signed=True)
        # значение текущей позиции
        now = file_change.tell()
        if abs(el) % 2 == 0:
            # если элемент четный, записываем его после последнего четного элемента и обновляем это значение
            file_change.seek(last_even)
            file_change.write(byte_el)
            last_even = file_change.tell()
            file_change.seek(now)
        else:
            # если нечетный, то увеличиваем счетчик
            count += 1
    # удаляем повторения
    file_change.truncate((n - count) * size)

with open('file.bin', 'rb') as file_read:
    for _ in range(n - count):
        # Выводим содержимое файла
        print(int.from_bytes(file_read.read(size), byteorder='big', signed=True))
