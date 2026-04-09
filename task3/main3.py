import sys

def load_file(put):
    global doc
    try:
        f = open(put)
        doc = [i[:-1] for i in f]
        f.close()
    except:
        print("Невозможно открыть файл")

def undo(n=1):
    global doc, changed, history
    if len(history) <= 1:
        print("Нет операций для отмены")
        return
    for i in range(n):
        history.pop()
    doc = history[-1].copy()
    changed = True

def insert(text, row, col):
    global doc, changed, history
    if row is None:
        doc.append(text)
    else:
        r = row - 1
        if r >= len(doc):
            for i in range(r - len(doc) + 1):
                doc.append("")
        if col is None:
            doc[r] += text
        else:
            c = col - 1
            st = doc[r]
            if c > len(st):
                st += ' ' * (c - len(st))
            doc[r] = st[:c] + text + st[c:]
    changed = True
    history.append(doc.copy())

def delete_all():
    global doc, changed, history
    doc = []
    changed = True
    history.append(doc.copy())

def delete_row(row):
    global doc, changed, history
    if row is None:
        print("Ошибка: укажите номер строки")
        return
    r = row - 1
    if 0 <= r < len(doc):
        del doc[r]
        changed = True
        history.append(doc.copy())
    else:
        print("Такой строки нет")

def delete_col(col):
    global doc, changed, history
    if col is None:
        print("Укажите номер столбца")
        return
    if not doc:
        print("Нет документа")
        return
    c = col - 1
    if c < 0 or c > max(len(i) for i in doc):
        print("Номер столбца должен быть положительным")
        return
    new_doc = []
    for i in doc:
        if c < len(i):
            new_doc.append(i[:c] + i[c+1:])
        else:
            new_doc.append(i)   
    doc = new_doc
    changed = True
    history.append(doc.copy())

def swap(r1, r2):
    global doc, changed, history
    if r1 is None or r2 is None:
        print("Ошибка: укажите две строки")
        return
    r11, r22 = r1 - 1, r2 - 1
    if r11 >= len(doc) or r22 >= len(doc) or r11 < 0 or r22 < 0:
        print("Нет такой строки")
        return
    a = doc[r11]
    doc[r11] = doc[r22]
    doc[r22] = a
    changed = True
    history.append(doc.copy())

def copy_row(row, start, end):
    global buf
    r = row - 1
    if r >= len(doc):
        print("Нет такой строки")
        return
    st = doc[r]
    if start is None:
        buf = st
    else:
        sta = start - 1
        if end is None:
            en = len(st)
        else:
            en = end - 1
        if sta >= len(st):
            print("Строка меньше указанного начала")
        else:
            if en > len(st):
                print("Конец указан дальше конца строки")
            buf = st[sta:en]

def paste_row(row):
    global doc, changed, buf, history
    if buf == "":
        print("Буфер пуст")
        return
    r = row - 1
    if r >= len(doc):
        for i in range(r - len(doc) + 1):
            doc.append("")
    doc[r] += buf
    changed = True
    history.append(doc.copy())

def save_file():
    global changed, put
    f = open(put, 'w')
    for line in doc:
        f.write(line + '\n')
    f.close()
    changed = False

def show_doc():
    for i in doc:
        print(i)

def exit_prog():
    if changed:
        print("Сохранить изменения? (да/нет)")
        i = input()
        if i == 'да':
            save_file()
    sys.exit()

history = []
doc = []
buf = ""
put = ""
changed = False

if len(sys.argv) < 2:
    sys.exit("Укажите файл")

put = sys.argv[1]
load_file(put)
history.append(doc.copy())

while True:
    cmdins = input("\n").strip()
    cmd = cmdins.split()
    match cmd[0]:
        case "insert":
            if len(cmd) < 2:
                print("Введите текст")
            else:
                text = cmdins[cmdins.find('"')+1 : cmdins.rfind('"')]
                args = cmdins[cmdins.rfind('"')+1 :].split()
                row = int(args[0]) if len(args) > 0 else None
                col = int(args[1]) if len(args) > 1 else None
                insert(text, row, col)
        
        case "del":
            delete_all()
        
        case "delrow":
            if len(cmd) < 2:
                print("Ошибка: укажите номер строки")
            else:
                delete_row(int(cmd[1]))
        
        case "delcol":
            if len(cmd) < 2:
                print("Ошибка: укажите номер столбца")
            else:
                delete_col(int(cmd[1]))
        
        case "swap":
            if len(cmd) < 3:
                print("Ошибка: укажите две строки")
            else:
                swap(int(cmd[1]), int(cmd[2]))
        
        case "undo":
            n = int(cmd[1]) if len(cmd) > 1 else 1
            undo(n)
        
        case "copy":
            if len(cmd) < 2:
                print("Укажите строку")
            else:
                row = int(cmd[1])
                start = int(cmd[2]) if len(cmd) > 2 else None
                end = int(cmd[3]) if len(cmd) > 3 else None
                copy_row(row, start, end)
        
        case "paste":
            if len(cmd) < 2:
                print("Укажите строку")
            else:
                paste_row(int(cmd[1]))
        
        case "save":
            save_file()
        
        case "show":
            show_doc()

        
        case "exit":
            exit_prog()
