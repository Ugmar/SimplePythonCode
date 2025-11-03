#Марчуков Антон ИУ7-15Б написание алгоритмов с использованием условий

# a, b, c = [float(x) for x in input('Введите параметры a, b,c: ').split()]
# if a == 0:
#     if b == 0:
#         if c == 0:
#             print('Бесконечное множество решений')
#         else:
#             print('Нет решений')
#     else:
#         x = -c / b
#         print('Корень уравнения = {:.7g}'.format(x))
# else:
#     D = b ** 2 - 4 * a * c
#     if D >= 0:
#         if D == 0:
#             x = -b / (2 * a)
#             print('Корень уравнения = {:.7g}'.format(x))
#         else:
#             x1 = (-b + D ** 0.5) / (2 * a)
#             x2 = (-b - D ** 0.5) / (2 * a)
#             print('Первый корень уравнения = {:.7g}'.format(x1))
#             print('Второй корень уравнения = {:.7g}'.format(x2))
#     else:
#         print('Нет решений')
#
# from math import log
#
# x = float(input('Введите значение x: '))
# if x <= -5:
#     y = -x - 5
#     print('Значение первой функции = {:.7g}'.format(y))
#
# elif -5 < x <= 0:
#     y = x + 5
#     print('Значение второй функции = {:.7g}'.format(y))
#
# elif 0 <= x < 5:
#     y = (25 - x ** 2) ** 0.5
#     print('Значение третей функции = {:.7g}'.format(y))
#
# else:
#     y = log(x - 4)
#     print('Значение четвертой функции = {:.7g}'.format(y))


##belong_to_region = False
##x = float(input('Введите значение x: '))
##y = float(input('Введите значение y: '))
##if 2 <= x <= 4: #проверка первой области
##    if x / 4 - 1 / 2 <= y <= 2 * x - 4:
##        belong_to_region = True
##elif 4 < x <= 5.75: #проверка второй области
##    if x / 4 - 1 / 2 <= y <= -(x - 4) ** 2 + 4:
##        belong_to_region = True
##elif 0 <= x < 2: #проверка третей области
##    if 2 * x - 4 <= y <= x / 4 - 1 / 2:
##        belong_to_region = True
##elif -3.5 <= x < 0: #проверка четвертой области
##    if - 3 / 4 * x - 4 <= y <= x / 4 - 1 / 2:
##        belong_to_region = True
##if belong_to_region:
##    print(f'точка принадлежит области')
##else:
##    print(f'точка не принадлежит области')


belong_to_region = False
x = float(input('Введите значение x: '))
y = float(input('Введите значение y: '))

p1 = () and () and ()
if y >= 0:
    # обработка левого крыла верхнего крыла
    if -9 <= x < -8:
        if 7 * (x + 8) ** 2 + 1 <= y <= - 1 / 8 * (x + 9) ** 2 + 8:
            belong_to_region = True
    elif -8 <= x < -1:
        if 1 / 49 * (x + 1) ** 2 <= y <= - 1 / 8 * (x + 9) ** 2 + 8:
            belong_to_region = True
    # обработка правого верхнего крыла
    if 1 <= x <= 8:
        if 1 / 49 * (x - 1) ** 2 <= y <= -1 / 8 * (x - 9) ** 2 + 8:
            belong_to_region = True
    elif 8 < x <= 9:
        if 7 * (x - 8) ** 2 + 1 <= y <= -1 / 8 * (x - 9) ** 2 + 8:
            belong_to_region = True
else:
    # обработка левого нижнего крыла
    if -8 <= x <= -2:
        if 1 / 3 * (x + 5) ** 2 - 7 <= y <= -1 / 16 * x ** 2:
            belong_to_region = True
    elif -2 < x < -1:
        if -2 * (x + 1) ** 2 - 2 <= y <= -1 / 16 * x ** 2:
            belong_to_region = True
    elif x == -1:
        if -2 <= y <= 0:
            belong_to_region = True
    # обработка правого нижнего крыла
    if x == 1:
        if -2 <= y <= 0:
            belong_to_region = True
    elif 1 <= x <= 2:
        if -2 * (x - 1) ** 2 - 2 <= y <= - 1 / 16 * x ** 2:
            belong_to_region = True
    elif 2 < x <= 8:
        if 1 / 3 * (x - 5) ** 2 - 7 <= y <= - 1 / 16 * x ** 2:
            belong_to_region = True

#обработка правого и левого усика
if -2 <= x <= 0:
    if -3 / 2 * x + 2 == y:
        belong_to_region = True
elif 0 < x <= 2:
    if 3 / 2 * x + 2 == y:
        belong_to_region = True

#обработка тела бабочки
if -1 <= x <= 1:
    if 4 * x ** 2 - 6 <= y <= - 4 * x ** 2 + 2:
        belong_to_region = True

if belong_to_region:
    print('Точка принадлежит области бабочки')
else:
    print('Точка не принадлежит области бабочки')

