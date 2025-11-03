# Марчуков Антон ИУ7-15Б
#  1. Выбрать файл для работы
#  2. Инициализировать базу данных (создать либо перезаписать файл и заполнить
#  его записями)
#  3. Вывести содержимое базы данных
#  4. Добавить запись в конец базы данных
#  5. Поиск по одному полю
#  6. Поиск по двум полям

# Библиотек нужна для проверки существования файла
import os.path


# Функция проверки файла на возможность использования
def suitable_file(path):
    # Проверка существования файла
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as file:
            # Проверка, что файл имеет необходимую структуру
            row = file.readline()
            if row == 'name;age;city;height\n':
                return True
            else:
                print('Выбранный файл не соответствует выбранной тематике')
                return False
    else:
        print('Не указан файл для работы')
        return False


# Список инициализированной БД
init = ['name;age;city;height',
        f'Ваня;{18};Москва;{189.2}',
        f'Петя;{19};Питер;{200.123}',
        f'Катя;{15};Моздок;{155.53}',
        f'Хетаг;{21};Владикавказ;{193.65}',
        f'Аркадий;{18};Тверь;{200.5}',
        f'Саша;{14};Москве;{155.12}',
        f'Алиса;{21};Питер;{189.82}',
        f'Вася;{21};Питер;{155.23}']
# Путь к искомому файлу
path = ''
# Флаг выхода из программы
is_exit = True

# Выполняем пока пользователь не захочет выйти
while is_exit:
    print(''' 
0. Выход
1. Выбрать файл для работы
2. Инициализировать базу данных (создать либо перезаписать файл и заполнить его записями)
3. Вывести содержимое базы данных
4. Добавить запись в конец базы данных
5. Поиск по одному полю
6. Поиск по двум полям''')
    try:
        # Выбор действия пользователем
        choice = int(input('Введите желаемое действие: '))
        # Выход
        if choice == 0:
            is_exit = False
        # Ввод пути файла
        elif choice == 1:
            path = input('Введите путь до желаемого файла: ')
        # Инициализация БД
        elif choice == 2:
            if path != '':
                with open(path, 'w', encoding='utf-8') as file_write:
                    for row in init:
                        # Переписываем файл
                        file_write.write(row + '\n')
            else:
                print('Не указан файл для работы')
        elif choice == 3:
            if suitable_file(path):
                with open(path, 'r', encoding='utf-8') as file_read:
                    # Выводим красиво каждую строку БД
                    for row in file_read:
                        for el in row.split(';'):
                            print(f'{el:>20}', end='')
        elif choice == 4:
            if suitable_file(path):
                with open(path, 'a', encoding='utf-8') as file_add:
                    # Ввод элементов для добавления в БД
                    name = input('Введите: имя ')
                    age = int(input('Введите возраст: '))
                    if age < 0:
                        print('Отрицательный возраст')
                    else:
                        city = input('Введите город: ')
                        height = float(input('Введите рост: '))
                        if height > 0:
                            # Добавление строки
                            file_add.write(f'{name};{int(age)};{city};{float(height)}' + '\n')
                        else:
                            print('Отрицательный возраст')
        elif choice == 5:
            if suitable_file(path):
                with open(path, 'r', encoding='utf-8') as file_search:
                    # Флаг означающий, что программа нашла хотя бы 1 совпадение
                    is_find = False
                    # Критерий поиска
                    age_search = int(input('Введите возраст, который хотите найти: '))
                    # Шапка БД
                    head = file_search.readline()
                    for row in file_search:
                        values = row.split(';')
                        # Если элементы совпадают выводим запись БД
                        if int(values[1]) == age_search:
                            is_find = True
                            for el in values:
                                print(f'{el:>20}', end='')
                    if not is_find:
                        print('Искомый возраст не содержится в таблице')
        elif choice == 6:
            if suitable_file(path):
                with open(path, 'r', encoding='utf-8') as file_search:
                    is_find = False
                    head = file_search.readline()
                    # Критерии поиска
                    age_search, city_search = input('Введите возраст и город, который хотите найти: ').split()
                    for row in file_search:
                        values = row.split(';')
                        # Если нужные элементы совпадают, выводим запись
                        if int(values[1]) == int(age_search) and values[2] == city_search:
                            is_find = True
                            for el in values:
                                print(f'{el:>20}', end='')
                    if not is_find:
                        print('Искомый возраст и город не содержится в таблице')
        else:
            print('Этот номер не предусмотрен программой')
    except ValueError:
        print('Введено не числовое значение')
