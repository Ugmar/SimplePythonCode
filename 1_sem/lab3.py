# Марчуков Антон Игоревич ИУ7-15Б. Написать программу, которая по введенным целочисленным
# координатам трех точек на плоскости вычисляет длины сторон
# образованного треугольника и длину высоты, проведенной из
# наибольшего угла.
# Определить, является ли треугольник равнобедренным.
# Далее вводятся координаты точки. Определить, находится ли точка
# внутри треугольника. Если да, то найти расстояние от точки до
# ближайшей стороны треугольника.

from math import acos, sin

belong_to_region = False #Принадлежит ли точка М области треугольника
mistake = 1e-3  # погрешность
is_isosceles = False #Является ли равнобедренным треугольник
min_r = 0 #минимальное расстояние

# Ввод данных
xa, ya = map(int, input('Введите координаты точки А: ').split())
xb, yb = map(int, input('Введите координаты точки B: ').split())
xc, yc = map(int, input('Введите координаты точки C: ').split())

# Вычисления координат всех векторов
xAB = xb - xa
yAB = yb - ya

xCB = xb - xc
yCB = yb - yc

xCA = xa - xc
yCA = ya - yc

# Нахождение длины каждой стороны
AB_abs = (xAB ** 2 + yAB ** 2) ** 0.5
BC_abs = (xCB ** 2 + yCB ** 2) ** 0.5
CA_abs = (xCA ** 2 + yCA ** 2) ** 0.5

#Проверка на существование треугольника
if AB_abs + BC_abs > CA_abs and AB_abs + CA_abs > BC_abs and CA_abs + BC_abs > AB_abs:
    # Угол между векторами через формулу скалярного произведения векторов
    corner_AB_BC = acos((xAB * xCB + yCB * yAB) / (AB_abs * BC_abs))
    corner_BC_CA = acos((xCB * xCA + yCB * yCA) / (BC_abs * CA_abs))
    corner_CA_AB = acos((xAB * xCA + yAB * yCA) / (AB_abs * CA_abs))

    # Нахожу высоту из прямоугольного треугольника с помощью тригонометрии
    # Нахождение максимального угла
    if corner_AB_BC > corner_BC_CA:
        if corner_AB_BC > corner_CA_AB:
            h = sin(corner_BC_CA) * BC_abs
        else:
            h = sin(corner_BC_CA) * CA_abs
    else:
        if corner_BC_CA > corner_CA_AB:
            h = sin(corner_CA_AB) * CA_abs
        else:
            h = sin(corner_BC_CA) * CA_abs

    # Проверка на равнобедренность
    if abs(AB_abs - BC_abs) < mistake or abs(AB_abs - CA_abs) < mistake or abs(CA_abs - BC_abs) < mistake:
        is_isosceles = True

    # Ввод координат точки, которую надо найти
    xm, ym = map(float, input('Введите координаты точки M: ').split())
    # ym = float(input('Введите y точки M: '))

    # точка находится в области треугольника
    # если сумма площадей треугольников
    # образованных двумя вершинами и точкой
    # равна площади исходного треугольника

    # находим координаты векторов вершин треугольника и точки m
    # и длину полученных векторов
    xAM = (xm - xa)
    yAM = (ym - ya)
    AM_abs = (xAM ** 2 + yAM ** 2) ** 0.5

    xBM = (xm - xb)
    yBM = (ym - yb)
    BM_abs = (xBM ** 2 + yBM ** 2) ** 0.5

    xCM = (xm - xc)
    yCM = (ym - yc)
    CM_abs = (xCM ** 2 + yCM ** 2) ** 0.5

    # площади треугольников через формулу Герона
    # где p(i) полу периметр треугольника

    # площадь исходного треугольника
    p0 = (AB_abs + BC_abs + CA_abs) / 2
    s_abc = (p0 * (p0 - AB_abs) * (p0 - BC_abs) * (p0-CA_abs)) ** 0.5

    p1 = (AB_abs + BM_abs + AM_abs) / 2
    s_abm = (p1 * (p1 - AB_abs) * (p1 - AM_abs) * (p1 - BM_abs)) ** 0.5

    p2 = (BC_abs + BM_abs + CM_abs) / 2
    s_bmc = (p2 * (p2 - BC_abs) * (p2 - BM_abs) * (p2 - CM_abs)) ** 0.5

    p3 = (CA_abs + CM_abs + AM_abs) / 2
    s_amc = (p3 * (p3 - CA_abs) * (p3 - CM_abs) * (p3 - AM_abs)) ** 0.5

    if abs(s_abc - (s_abm + s_bmc + s_amc)) < mistake:
        belong_to_region = True

    if belong_to_region:
        # Находим уравнение прямой путем решение системы двух уравнений
        # k_AB = (ya - yb) / (xa - xb)
        # b_AB = ya - k_AB * xa
        #
        # k_BC = (yc - yb) / (xc - xb)
        # b_BC = yc - k_BC * xc
        #
        # k_CA = (ya - yc) / (xa - xc)
        # b_CA = ya - k_CA * xa
        #
        # # Расстояние от точки до прямой по формуле
        # r1 = abs(k_AB * xm + b_AB - ym) / (k_AB ** 2 + 1) ** 0.5
        # r2 = abs(k_BC * xm + b_BC - ym) / (1 + k_BC ** 2) ** 0.5
        # r3 = abs(k_CA * xm + b_CA - ym) / (1 + k_CA ** 2) ** 0.5

        #Находим расстояние от точки через площади треугольников
        r_AB = 2 * s_abm / AB_abs
        r_CA = 2 * s_amc / CA_abs
        r_BC = 2 * s_bmc / BC_abs

        # нахождение минимального расстояния
        min_r = r_AB
        if min_r > r_CA:
            min_r = r_CA
        if min_r > r_BC:
            min_r = r_BC

    print('Длина стороны AB = {:.5g}'.format(AB_abs))
    print('Длина стороны BC = {:.5g}'.format(BC_abs))
    print('Длина стороны CA = {:.5g}'.format(CA_abs))
    print('Длина высоты из наибольшего угла = {:.5g}'.format(h))
    print('Треугольник равнобедренный' if is_isosceles else 'Треугольник неравнобедренный')
    print('Точка M принадлежит области' if belong_to_region else 'Точка M не принадлежит области')
    print('Расстояние от точки M до ближайшей стороны = {:.5g}'.format(min_r)
          if belong_to_region else '')
else:
    print('Не является треугольником')