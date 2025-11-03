# Марчуков Антон ИУ7-15Б
# # Требуется написать программу для вычисления приближённого значения интеграла
#  известной, заданной в программе, функции методом левых прямоугольников и парабол.
#  Программа должна позволять задать начало и конец отрезка интегрирования, а также
#  N1 иN2-количества участков разбиения.
#  Далее построить таблицу
#  Далее на основе известной, заданной в программе, первообразной определить, какой
#  метод является наиболее точным. Для этого требуется вычислить и отобразить
#  абсолютную и относительную погрешности каждого из четырёх измерений. Метод,
#  измерение которого с одним из разбиений дало самое близкое к первообразной
#  значение, считается наиболее точным.
#  Затем для другого, менее точного метода, итерационно вычислить количество участков
#  разбиения, для которого интеграл будет вычислен с заданной точностью, на основе
#  формулы:
#  | 𝐼(𝑁) − 𝐼(2𝑁)| < ε
#  Вывести приближенное значение интеграла и количество отрезков, необходимых для
#  его вычисления.

#Функция от которой надо считать интеграл
def f(x):
    return x ** 3 - 4 * x ** 2 - 5 * x + 3

# Первообразная исходной функции
def F(x):
    return x ** 4 / 4 - 4 / 3 * x ** 3 - 5 / 2 * x ** 2 + 3 * x

# Вычисление интеграла через первообразную
def integral(a, b):
    return F(b) - F(a)

# Проверка входных вещественных значений
def correct_float_input(n):
    return (n.replace('e+', '', 1).
            replace('e-', '', 1).
            replace('e', '', 1).
            replace('-', '', 1).
            replace('.', '', 1).
            replace('+', '', 1).isdigit())

# Проверка на корректность отрезка
def correct_segment(a, b):
    if correct_float_input(a) and correct_float_input(b):
        if float(a) < float(b):
            return True
    return False

# Проверка входных целых значений
def correct_int_input(n):
    if n.isdigit():
        if int(n) > 0:
            return True
    return False


# Вычисление интеграла методом левого прямоугольника
def left_rectangle(a, b, N):
    h = (b - a) / N
    s = 0
    for i in range(N):
        s += f(a + h * i) * h
    return s


# Вычисление интеграла методом параболы(формула Симпсона)
def parabola(a, b, N):
    if N % 2 == 0:
        h = (b - a) / N
        s = f(a) + f(b)
        for i in range(1, N // 2 + 1):
            s += 4 * f(a + h * (2 * i - 1))
        for i in range(1, N // 2 + 1):
            s += 2 * f(a + h * i * 2)
        return h * s / 3
    else:
        return 0

# Поиск интеграла с заданной точностью, и его количество разбиения
def search_integral(a, b, func):
    N = max(N1, N2)
    value = func(a, b, N)
    while abs(real_integral - value) > eps:
        N += 1
        value = func(a, b, N)
        if value == 0:
            N += 1
            value = func(a, b, N)
    return value, N

# Вычисление абсолютной и относительной погрешностей
def calculate_eps(list_integrals, real_integral):
    list_abs_eps = [0] * len(list_integrals)
    for i in range(len(list_integrals)):
        if list_integrals[i] != 0:
            list_abs_eps[i] = abs(list_integrals[i] - real_integral)
        else:
            list_abs_eps[i] = 0

    list_relative_eps = [0] * len(list_integrals)
    for i in range(len(list_relative_eps)):
        if list_abs_eps[i] != 0:
            list_relative_eps[i] = abs(list_abs_eps[i] / list_integrals[i] * 100)
        else:
            list_relative_eps[i] = 0
    return list_abs_eps, list_relative_eps

# Ввод данных
a, b = input('Введите начало и конец отрезка интегрирования: ').split()
# Проверка на числовые входные данные
is_float = correct_float_input(a) and correct_float_input(b)
# Конец должен быть больше начала
is_correct_segment = correct_segment(a, b)
while not (is_float and is_correct_segment):
    if not is_float:
        print('Введенные данные не числовые')
    else:
        print('Конец отрезка должен быть больше его начала')
    a, b = input('Введите начало и конец отрезка интегрирования: ').split()
    is_float = correct_float_input(a) and correct_float_input(b)
    is_correct_segment = correct_segment(a, b)
a, b = float(a), float(b)

while not correct_int_input(N1 := input('Введите количество участков разбиения для первого метода интегрирования: ')):
    print('Строка содержит не числовые символы')
N1 = int(N1)
while not correct_int_input(N2 := input('Введите количество участков разбиения для второго метода интегрирования: ')):
    print('Строка содержит не числовые символы')
N2 = int(N2)

# Вычисляем интегралы для каждого разбиения и каждого метода
integral_1_1 = left_rectangle(a, b, N1)
integral_1_2 = left_rectangle(a, b, N2)
integral_2_1 = parabola(a, b, N1)
integral_2_2 = parabola(a, b, N2)

# Создадим список полученных интегралов
list_integrals = [integral_1_1, integral_1_2, integral_2_1, integral_2_2]

# Длина самого длинного интеграла(необходимо для красивого вывода)
max_len_string = max(map(lambda x: len(str(x)), list_integrals))

# Вывод таблицы
print('|' + '-' * (30 + 2 * max_len_string) + '|')
print('|                           |' + f'{N1:<{max_len_string}} |' + f'{N2:<{max_len_string}}|')
print('|' + '-' * (30 + 2 * max_len_string) + '|')
print('|Метод правого треугольника |' + f'{integral_1_1:<{max_len_string}.5g} |'
      + f'{integral_1_2:<{max_len_string}.5g}|')
print('|' + '-' * (30 + 2 * max_len_string) + '|')
if integral_2_1 == 0:
    print('|Метод параболы             |' + f'{"-" * max_len_string:<{max_len_string}} |', end='')
else:
    print('|Метод параболы             |' + f'{integral_2_1:<{max_len_string}.5g} |', end='')
if integral_2_2 == 0:
    print(f'{"-" * max_len_string:<{max_len_string}}|')
else:
    print(f'{integral_2_2:<{max_len_string}.5g}|')
print('|' + '-' * (30 + 2 * max_len_string) + '|')

# Вычисляем интеграл через первообразную
real_integral = integral(a, b)

# Находим относительную и абсолютную погрешность
list_abs_eps, list_relative_eps = calculate_eps(list_integrals, real_integral)

# Вывод погрешностей
print(f'Абсолютная погрешность:')
print('Метод левого треугольника')
for i in range(len(list_abs_eps)):
    if i == 2:
        print('Метод параболы')
    if list_abs_eps[i] != 0:
        print(f'Для {i % 2 + 1} разбиения: {list_abs_eps[i]:.5g}')
    else:
        print(f'Для {i % 2 + 1} разбиения: не существует')

print(f'Относительная погрешность:')
print('Метод левого треугольника')
for i in range(4):
    if i == 2:
        print('Метод параболы')
    if list_relative_eps[i] != 0:
        print(f'Для {i % 2 + 1} разбиения: {list_relative_eps[i]:5g}%')
    else:
        print(f'Для {i % 2 + 1} разбиения не существует')

# Погрешность измерения интеграла
eps = 10.7432
# Проверка на "менее" точный метод
if max(list_abs_eps) == list_abs_eps[0] or max(list_abs_eps) == list_abs_eps[1]:
    value, N = search_integral(a, b, left_rectangle)
else:
    value, N = search_integral(a, b, parabola)
print(f'Приближенное значение интеграла с погрешность {eps} = {value:5g}, количество отрезков = {N}')