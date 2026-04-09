import csv
import sys
import statistics
from task3.split import split_data

def read_data_from_file(name):
    data = []
    try:
        with open(name) as file:
            csvr = csv.reader(file)
            next(csvr)
            
            for i in csvr:
                try:
                    time = float(i[0].strip())
                    value = float(i[1].strip())
                    data.append([time, value])
                except:
                    continue
    
    except:
        sys.exit("Невозможно прочитать файл")
    
    return data


def calculate_statistics(values):
    if not values:
        return (0, None, None, None)
    
    kol = len(values)
    
    try:
        mean = statistics.mean(values)
    except:
        mean = None
    
    try:
        mode = statistics.mode(values)
    except:
        mode = None
    
    try:
        median = statistics.median(values)
    except:
        median = None
    
    return (kol, mean, mode, median)



if len(sys.argv) != 3:
    sys.exit("Введите аргументы правильно: файл интервал")

name = sys.argv[1]

try:
    interval = int(sys.argv[2])
    if interval <= 0:
        sys.exit("Интервал не может быть меньше 0")
except:
    sys.exit("Интервал должен быть числом")

data = read_data_from_file(name)

segments = split_data(data, interval)

number = 0
for i in segments:
    start, end = i[0], i[1]
    number += 1
    count, mean, mode, median = calculate_statistics(i[2])
    
    print(f"Отрезок {number}: начало - {start}, конец - {end}. Всего {count} значений.")
    
    if mean is not None:
        print(f"Среднее - {mean}")
    else:
        print("Среднее - нет")
        
    if mode is not None:
        print(f"Мода - {mode}")
    else:
        print("Мода - нет")
        
    if median is not None:
        print(f"Медиана - {median}")
    else:
        print("Медиана - нет")
