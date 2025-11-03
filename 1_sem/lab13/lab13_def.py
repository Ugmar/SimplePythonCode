print('БД до сортировки')
with open('db.txt', 'r', encoding='utf-8') as file_before_sort:
    for row in file_before_sort:
        for el in row.split(';'):
            print(f'{el:>20}', end='')

print('-' * 150)
sorting = dict()
print('БД после сортировки')
file_sort = open('db.txt', 'r', encoding='utf-8')
for _ in range(9):
    current = file_sort.tell()
    row = file_sort.readline()
    if row != 'name;age;city;height\n':
        age = int(row.split(';')[1])
        sorting[current] = age

row = 'name;age;city;height'
for el in row.split(';'):
    print(f'{el:>20}', end='')
print()
for byte, age in sorted(sorting.items(), key=lambda x: x[1]):
    file_sort.seek(byte)
    row = file_sort.readline()
    for el in row.split(';'):
        print(f'{el:>20}', end='')