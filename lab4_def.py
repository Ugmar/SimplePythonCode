eps = float(input('Введите точность e: '))
x = float(input('Введите значение аргумента: '))
max_it = int(input('Введите максимальное число итераций: '))

tail_series = 1
current_member = 1
factorial_current_it = 1
x_current = 1
it = 1
if current_member > eps > 0 and max_it > 0:
    while abs(current_member) > eps and it <= max_it:
        factorial_current_it *= it
        x_current *= x

        current_member = x_current / factorial_current_it
        tail_series += current_member

        it += 1

    if abs(current_member) < eps:
        print('Сумма бесконечного ряда - {:.7g}, вычислена за {} операций'.format(tail_series, it))
    else:
        print('За указанное количество операция необходимой точности достичь не удалось')
else:
    print('Не верные входные данные')