"""
@file task1.py
@brief Программа движения робота по полю размером 100x100.
@author Федосеев Леонид Алексеевич
@date 18.03.2026
"""

import sys

## @defgroup Core Проверки
## Функции для контроля выхода робота за границы поля и заступа в запретные зоны.
## @{

def is_in_bounds(x, y):
    """
    Проверяет, находится ли точка внутри игрового поля.
    
    @param x Координата X.
    @param y Координата Y.
    @return True, если точка в границах поля (1-100), иначе False.
    @todo Желательно переделать программму так, чтобы функция возвращяла не 1, а 0. Проверка станет проще и понятнее, код немного сократится.
    @note Поле ограничено размером 100x100 по условию задачи.
    """
    return (1 <= x <= 100) and (1 <= y <= 100)

def is_forbidden(x, y, forbidden_zones):
    """
    Проверяет, не входит ли точка запретную зону.
    
    @param x Текущая координата X.
    @param y Текущая координата Y.
    @param forbidden_zones Список запрещенных координат(список точек).
    @see is_in_bounds
    """
    for zone in forbidden_zones:
        if x == zone[0] and y == zone[1]:
            return True
    return False

## @}

## @defgroup Move Обработка движения
## Основной алгоритм перемещения и разделения команд.
## @{

def move(commands, start_x, start_y, forbidden_zones):
    """
    Выполняет последовательность команд перемещения.
    
    Обрабатывает стандартные направления и команду отмены 'B'.
    
    @code
    # Пример вызова:
    path = move([["R", "2"], ["U", "1"]], 1, 1, [])
    print(path) # [[2, 1], [3, 1], [3, 2]]
    @endcode
    
    @param commands Список команд [['Направление', 'Кол-во шагов']].
    @param start_x Начальная координата точки по X.
    @param start_y Начальная координата точки по Y.
    @param forbidden_zones Список координат запретных точек.
    @return trail История посещенных точек [x, y].
    @todo Оптимизировать обработку команды 'B'.
    """
    current_x, current_y = start_x, start_y
    trail = []
    command_index = 0
    
    for cmd in commands:
        command_index = command_index + 1
        if cmd[0] == "B":
            if int(cmd[1]) > len(commands[:command_index]):
                sys.exit("Нельзя отменять несуществующие команды")
            for i in range(1, int(cmd[1]) + 2):
                if commands[command_index - i][0] == "B":
                    continue
                match commands[command_index - i][0]:
                    case "R": dx, dy = -1, 0
                    case "L": dx, dy = 1, 0
                    case "D": dx, dy = 0, -1
                    case "U": dx, dy = 0, 1
                for j in range(int(commands[command_index - i][1])):
                    current_x += dx
                    current_y += dy
                    if not is_in_bounds(current_x, current_y) or is_forbidden(current_x, current_y, forbidden_zones):
                        sys.exit("выход за границы или вход в запретную зону")
                    else:
                        trail.append([current_x, current_y])
        else:
            match cmd[0]:
                case "R": dx, dy = 1, 0
                case "L": dx, dy = -1, 0
                case "D": dx, dy = 0, 1
                case "U": dx, dy = 0, -1
            for i in range(int(cmd[1])):
                current_x += dx
                current_y += dy
                if not is_in_bounds(current_x, current_y) or is_forbidden(current_x, current_y, forbidden_zones):
                    sys.exit("выход за границы или вход в запретную зону")
                else:
                    trail.append([current_x, current_y])
    return trail

## @}

# --- Основной блок программы ---

commands = []         ##< @brief Список команд пользователя
trail = []            ##< @brief История перемещений
x, y = 1, 1           ##< @brief Начальные координаты
forbidden_zones = []  ##< @brief Координаты запретных зон

print("Введите команды (напр. R,2) и запретные зоны (напр. 3,4,2,1):")
print("Для завершения ввода введите 'stop' (или пустую строку)")

while True:
    user_input = input().split(',')
    if user_input[0] == "" or user_input[0].lower() == "stop":
        break
    elif len(user_input) == 1 and user_input[0] == "B":
        commands.append(["B", "1"])
    elif len(user_input) == 2:
        if (not (1 <= int(user_input[1]) <= 99)) or (user_input[0] not in ["B", "R", "L", "U", "D"]):
            print("Команда введена неверно")
        else:
            commands.append(user_input)
    elif len(user_input) == 4:
        if len([i for i in user_input if 0 <= int(i) <= 99]) != 4:
            print("Неправильно введена запретная зона")
        else:
            zone_x, zone_y, width, height = map(int, user_input)
            for cx in range(zone_x, zone_x + width):
                for cy in range(zone_y, zone_y + height):
                    forbidden_zones.append([cx, cy])
    else:
        print("Неверный формат")

if commands and commands[0][0] == "B":
    sys.exit("Первой командой не может идти back")

# Запуск обработки
if commands:
    result = move(commands, x, y, forbidden_zones)
    for point in result:
        print(*point, sep=",")
