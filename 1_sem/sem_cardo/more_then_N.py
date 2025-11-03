from copy import deepcopy
import random
from string import ascii_letters
from math import log2, ceil


def rotate(m):
    for i in range(len(m)):
        for j in range(i, len(m)):
            m[i][j], m[j][i] = m[j][i], m[i][j]
    m = m[::-1]
    return m


def choice(N):
    grid = [[0] * N for _ in range(N)]
    for _ in range(ceil(N * 105 / 100)):
        x = random.randint(0, N - 1)
        y = random.randint(0, N - 1)
        while grid[x][y] == 1:
            x = random.randint(0, N - 1)
            y = random.randint(0, N - 1)
        grid[x][y] = 1
    return grid


def init_grid(N, pattern):
    grid = deepcopy(pattern)
    grid_rotate = rotate(deepcopy(grid))
    grid.extend(grid_rotate)
    grid_rotate = rotate(deepcopy(grid_rotate))
    for i in range(N):
        grid[N + i].extend(grid_rotate[i])
    grid_rotate = rotate(deepcopy(grid_rotate))
    for i in range(N):
        grid[i].extend(grid_rotate[i])
    return grid


def encrypt(message, grid, N, pattern):
    size = len(message)
    k = 0
    el = message[k]
    for i in range(N):
        for j in range(N):
            if grid[i][j] == 1:
                grid[i][j] = el
                k += 1
                if k < size:
                    el = message[k]
                else:
                    el = ''
            else:
                grid[i][j] = random.choice(ascii_letters)
    for i in range(N, 2 * N):
        for j in range(N):
            if grid[i][j] == 1 and pattern[i - N][j] != 1:
                grid[i][j] = el
                k += 1
                if k < size:
                    el = message[k]
                else:
                    el = ''
            else:
                grid[i][j] = random.choice(ascii_letters)
    for i in range(N, 2 * N):
        for j in range(N, 2 * N):
            if grid[i][j] == 1 and pattern[i - N][j -N] != 1:
                grid[i][j] = el
                k += 1
                if k < size:
                    el = message[k]
                else:
                    el = ''
            else:
                grid[i][j] = random.choice(ascii_letters)
    for i in range(N):
        for j in range(N, 2 * N):
            if grid[i][j] == 1 and pattern[i][j - N] != 1:
                grid[i][j] = el
                k += 1
                if k < size:
                    el = message[k]
                else:
                    el = ''
            else:
                grid[i][j] = random.choice(ascii_letters)

    return grid


def descrypt(grid, pattern):
    N = len(pattern) // 2
    for i in range(N):
        for j in range(N):
            if pattern[i][j] == 1:
                print(grid[i][j], end='')
    for i in range(N, 2 * N):
        for j in range(N):
            if pattern[i][j] == 1:
                print(grid[i][j], end='')
    for i in range(N, 2 * N):
        for j in range(N, 2 * N):
            if pattern[i][j] == 1:
                print(grid[i][j], end='')
    for i in range(N):
        for j in range(N, 2 * N):
            if pattern[i][j] == 1:
                print(grid[i][j], end='')


message = 'HELLO Milutin! A message from Mr. Bin :)'
a = len(message)
N = ceil(log2(len(message)) * 2)
print(f'N = {N}')
pattern = choice(N)
print('Шаблон')
for i in pattern:
    print(i)
grid = init_grid(N, pattern)
print('Таблица 2Nx2N')
for i in grid:
    print(i)
for i in encrypt(message, deepcopy(grid), N, pattern):
    print(i)
print('Расшифрованное сообщение')
descrypt(encrypt(message, deepcopy(grid), N, pattern), grid)