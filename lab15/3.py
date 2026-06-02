# Марчуков Антон ИУ7-15Б
# Написать 3 независимые программы для работы с бинарными файлами из целых
# 32-битных чисел, каждая из которых будет реализовывать ввод чисел в файл (если
# файл существует - перезаписывать), соответствующее задание и вывод изменённого
# содержимого файла:
# 3. Быстрая сортировка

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


# Быстрая сортировка
def quicksort(file, l, r):
    # если левый указатель меньше правого выполняем действия
    if l < r:
        # Считываем конечный элемент отрезка = опорный элемент
        file.seek(r * size)
        el = int.from_bytes(file.read(size), byteorder='big', signed=True)
        # "индекс" элемента больше опорного
        i = l - 1
        for j in range(l, r):
            # считываем j-ый элемент
            file.seek(j * size)
            cur = file.read(size)
            # сверяем текущий элемент с опорным
            if int.from_bytes(cur, byteorder='big', signed=True) <= el:
                i += 1
                # Меняем местами элемент больше опорного и текущий
                file.seek(i * size)
                max_el = file.read(size)

                file.seek(i * size)
                file.write(cur)

                file.seek(j * size)
                file.write(max_el)
        # заменяем последний элемент с элементом больше опорного при его наличии
        file.seek((i + 1) * size)
        cur = file.read(size)

        file.seek(r * size)
        file.write(cur)

        file.seek((i + 1) * size)
        file.write(el.to_bytes(size, byteorder='big', signed=True))

        # рекурсивно сортируем 2 части файла
        quicksort(file, l, i)
        quicksort(file, i + 2, r)


with open('file.bin', 'r+b') as file_sort:
    # используется для вычисления количества элементов в файле
    file_sort.seek(0, 2)
    quicksort(file_sort, 0, (file_sort.tell() - 4) // size)

with open('file.bin', 'rb') as file_read:
    for _ in range(n):
        # Выводим содержимое файла
        print(int.from_bytes(file_read.read(size), byteorder='big', signed=True))
