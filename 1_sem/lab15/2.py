# Марчуков Антон ИУ7-15Б
# Написать 3 независимые программы для работы с бинарными файлами из целых
# 32-битных чисел, каждая из которых будет реализовывать ввод чисел в файл (если
# файл существует - перезаписывать), соответствующее задание и вывод изменённого
# содержимого файла:
# 2. После каждого четного числа добавить его удвоенное значение (допускается два прохода по файлу).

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
    # Количество четных элементов
    count_even = 0
    for _ in range(n):
        # число в байтовой форме
        byte_el = file_change.read(size)
        el = int.from_bytes(byte_el, byteorder='big', signed=True)
        # считаем количество четных
        if abs(el) % 2 == 0:
            count_even += 1
    # увеличиваем размер файла на количество четных чисел
    for _ in range(count_even):
        file_change.write((0).to_bytes(size, byteorder='big'))
    # индекс замены
    index_insert = (n + count_even - 1) * size
    # индекс элементов
    index_el = (n - 1) * size
    for _ in range(n):
        # считываем число
        file_change.seek(index_el)
        byte_el = file_change.read(4)
        el = int.from_bytes(byte_el, byteorder='big', signed=True)
        if abs(el) % 2 == 0:
            # если четное, то переставляем его в последнее свободное место, а перед ним ставим удвоенное значение
            file_change.seek(index_insert - size)
            file_change.write(byte_el)
            file_change.write((el * 2).to_bytes(size, byteorder='big', signed=True))
            # уменьшаем индекс вставки
            index_insert -= size
        else:
            # вставляем элемент в последнее свободное место
            file_change.seek(index_insert)
            file_change.write(byte_el)
        # уменьшаем счетчики
        index_insert -= size
        index_el -= size

with open('file.bin', 'rb') as file_read:
    for _ in range(n + count_even):
        # Выводим содержимое файла
        print(int.from_bytes(file_read.read(size), byteorder='big', signed=True))
