# Марчуков Антон ИУ7-15Б
# Требуется написать программу, которая позволит с помощью меню выполнить
# следующие действия:
# 1. Выбрать файл для работы
# 2. Инициализировать базу данных (создать либо перезаписать файл и заполнить
# его записями)
# 3. Вывести содержимое базы данных
# 4. Добавить запись в произвольное место базы данных (пользователь указывает
# номер позиции, в которую должна быть вставлена запись)
# 5. Удалить произвольную запись из базы данных (пользователь указывает номер
# удаляемой записи)
# 6. Поиск по одному полю
# 7. Поиск по двум полям

# библиотека для проверки существования файла
import os.path
# библиотека для записи в бинарный файл
import struct

# Список инициализированной БД
init = [
    f'Ваня;{18};Москва;{189.2}',
    f'Петя;{19};Питер;{200.123}',
    f'Катя;{15};Моздок;{155.53}',
    f'Хетаг;{21};Владикавказ;{193.65}',
    f'Аркадий;{18};Тверь;{200.5}',
    f'Саша;{14};Москве;{155.12}',
    f'Алиса;{21};Питер;{189.82}',
    f'Вася;{21};Питер;{155.23}']

# путь до файла
path = ''
# форма записи строки в бин файл
form = '30si30sf'
# длина байт выделенная на каждую строку
len_form = struct.calcsize(form)

# Функция поиска по одному полю
def search_1_col(path, name_search):
    with open(path, 'rb') as file_search:
        # Считываем строку
        row = file_search.read(len_form)
        # Флаг, отвечающий за нахождение вхождения
        found = False
        while row:
            # Элементы строки
            name, age, city, height = struct.unpack(form, row)
            name = name.decode('utf-8')[:-name.count(b'\x00')]
            # При совпадении выводим шапку и строку
            if name == name_search:
                if not found:
                    print(f'{"name":<30} {"age":<30} {"city": <30} {"height":<30}')
                found = True
                city = city.decode('utf-8')[:-city.count(b'\x00')]
                print(f'{name:<30} {age:<30} {city:<30} {height:<30.2f}')
            row = file_search.read(len_form)
        if not found:
            print('Введенных данных не нашлось в таблице')

# Поиск по 2 полям
def search_2_col(path, name_search, age_search):
    with open(path, 'rb') as file_search:
        # Флаг, отвечающий за нахождение вхождения
        found = False
        # Считываем строку
        row = file_search.read(len_form)
        while row:
            # Элементы строки
            name, age, city, height = struct.unpack(form, row)
            name = name.decode('utf-8')[:-name.count(b'\x00')]
            # При совпадении выводим шапку и строку
            if name == name_search and age == age_search:
                if not found:
                    print(f'{"name":<30} {"age":<30} {"city": <30} {"height":<30}')
                found = True
                city = city.decode('utf-8')[:-city.count(b'\x00')]
                print(f'{name:<30} {age:<30} {city:<30} {height:<30.2f}')
            row = file_search.read(len_form)

        if not found:
            print('Введенных данных не нашлось в таблице')


# Функция удаления строки из файла
def del_row(path, number):
    with open(path, 'r+b') as file_del:
        # Переводим дескриптор в конец, считаем общее количество строк в БД
        file_del.seek(0, 2)
        count_rows = file_del.tell() // len_form
        # Если номер строки не входит в диапазон БД, выводим ошибку
        if number >= count_rows or number < 0:
            print('Номер строки не входит в диапазон существующих')
            return
        # Переводим дескриптор "за" искомую строку
        file_del.seek(len_form * (number + 1))
        for i in range(number, count_rows - 1):
            # Проводим "сдвиг" каждой строки влево
            row = file_del.read(len_form)
            file_del.seek(len_form * i)
            file_del.write(row)
            file_del.seek(len_form * (i + 2))
        file_del.seek(len_form * (count_rows - 1))
        # Удаляем последний элемент
        file_del.truncate()

# Функция добавления строки в файл
def add_row(name, age, city, height, path, number):
    with open(path, 'r+b') as file_add:
        # Преобразовываем строку в байтовые элементы
        name = bytes(name, encoding='utf-8')
        city = bytes(city, encoding='utf-8')
        if len(name) >= 30:
            print('Слишком длинное имя')
            return
        if len(city) >= 30:
            print('Слишком длинный город')
            return
        # "запаковываем" элементы в одну структуру
        row_pack = struct.pack(form, name, age, city, height)
        # считаем общее количество строк в БД
        file_add.seek(0, 2)
        count_rows = file_add.tell() // len_form
        if number > count_rows:
            print('Номер строки больше существующих')
            return
        # Сдвиг вправо каждой строки до искомой
        for i in range(count_rows - 1, number - 1, -1):
            file_add.seek(len_form * i)
            row = file_add.read(len_form)
            file_add.seek(len_form * (i + 1))
            file_add.write(row)
        file_add.seek(len_form * number)
        # Запись необходимой строки
        file_add.write(row_pack)

# Проверка на корректность файла
def suitable_file(path):
    if os.path.exists(path):
        if os.path.splitext(path)[1].lower() == '.bin':
            return True
        else:
            print('Небинарный файл')
    else:
        print('Не существующий файл')
    return False

# Инициализация БД
def init_db(path):
    with open(path, 'wb') as file_init:
        # Прозходим по каждой строку
        for row in init:
            name, age, city, height = row.split(';')
            # Преобразуем каждый элемент в необходимую структуру
            name = bytes(name, encoding='utf-8')
            city = bytes(city, encoding='utf-8')
            age = int(age)
            height = float(height)
            row_pack = struct.pack(form, name, age, city, height)
            # Записываем в файл байтовую структуру
            file_init.write(row_pack)


# Печать БД
def print_db(path):
    # Вывод шапки БД
    print(f'{"name":<30} {"age":<30} {"city": <30} {"height":<30}')
    with open(path, 'rb') as file_out:
        # считываем каждую строку
        row = file_out.read(len_form)
        while row:
            name, age, city, height = struct.unpack(form, row)
            # преобразуем элементы обратно в текстовые строки
            name = name.decode('utf-8')[:-name.count(b'\x00')]
            city = city.decode('utf-8')[:-city.count(b'\x00')]
            # выводим "красивую" запись
            print(f'{name:<30} {age:<30} {city:<30} {height:<30.2f}')
            row = file_out.read(len_form)

# Флаг выхода из программы
is_exit = True
while is_exit:
    print('''
1. Выбрать файл для работы
2. Инициализировать базу данных (создать либо перезаписать файл и заполнить его записями)
3. Вывести содержимое базы данных
4. Добавить запись в произвольное место базы данных (пользователь указывает номер позиции, в которую должна быть вставлена запись)
5. Удалить произвольную запись из базы данных (пользователь указывает номер удаляемой записи)
6. Поиск по одному полю
7. Поиск по двум полям''')
    try:
        # Выбор пользователем действия
        choice = int(input('Введите желаемое действие: '))
        if choice == 0:
            is_exit = False
        elif choice == 1:
            path = input('Введите путь до файла: ') + '.bin'
        elif choice == 2:
            if path != '':
                init_db(path)
            else:
                print('Не указан файл для работы')
        elif choice == 3:
            if suitable_file(path):
                print_db(path)
        elif choice == 4:
            if suitable_file(path):
                number = int(input('Введите номер строки в которую хотите вставить строку( нумерация с 0): '))
                # Проверка корректности входных данных
                if 0 <= number:
                    name = input('Введите имя: ')
                    age = int(input('Введите возраст: '))
                    if age > 0:
                        city = input('Введите город: ')
                        height = float(input('Введите рост: '))
                        if height > 0:
                            add_row(name, age, city, height, path, number)
                        else:
                            print('Отрицательный рост')
                    else:
                        print('Отрицательный возраст')

                else:
                    print('Строки с введенным номером не существует')
        elif choice == 5:
            if suitable_file(path):
                number = int(input('Введите номер строки которую хотите удалить( нумерация с 0): '))
                del_row(path, number)
        elif choice == 6:
            if suitable_file(path):
                name = input('Введите имя, по которому хотите найти результат: ').strip()
                search_1_col(path, name)
        elif choice == 7:
            if suitable_file(path):
                name = input('Введите имя, по которому хотите найти результат: ').strip()
                age = int(input('Введите возраст, по которому хотите найти результат: ').strip())
                search_2_col(path, name, age)

    except ValueError:
        print('Не числовые данные')
