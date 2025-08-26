from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Combobox
from tkinter import ttk
from tkinter import scrolledtext
from tkinter.ttk import Progressbar
from PIL import Image, ImageTk
import random

root = Tk()
root.title("Обучающее приложение")
root.resizable(False, False)


def main_menu():
    root.geometry("500x450")
    root.config(bg="#FFFFFF")
    load = Image.open("title1.jpg")
    render = ImageTk.PhotoImage(load)
    img = Label(image=render)
    img.image = render
    img.place(x=-20, y=35)
    label = Label(text="Обучающее приложение\nдля начальных классов", font="Arial 16", bg="#F8F60B")
    label.place(x=170, y=70)
    button_begin = Button(text="Начать обучение", font="Arial 18", bg="#00FF00", command=reg_menu)
    button_begin.place(x=135, y=270)
    button_teacher = Button(text="Учётная запись для учителей", font="Arial 12", bg="#00FA9A", command=reg_menu_teach)
    button_teacher.place(x=129, y=360)


def reg_menu_teach():
    global Name, Surname, Password
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    root.geometry("500x500")

    load = Image.open("registration1.jpg")
    render = ImageTk.PhotoImage(load)
    img = Label(image=render)
    img.image = render
    img.place(x=0, y=0)

    label = Label(text="Регистрация", font="Arial 18", bg="#FFFFFF")
    label.place(x=170, y=110)

    label_surname = Label(text="Введите фамилию:", font="Arial 12", bg="#FFFFFF")
    label_surname.place(x=120, y=150)
    label_name = Label(text="Введите имя:", font="Arial 12", bg="#FFFFFF")
    label_name.place(x=120, y=210)
    label_password = Label(text="Введите пароль:", font="Arial 12", bg="#FFFFFF")
    label_password.place(x=120, y=270)

    Surname = Entry(width=28, font="10")
    Surname.place(x=120, y=180)
    Name = Entry(width=28, font="10")
    Name.place(x=120, y=240)
    Password = Entry(width=28, font="10")
    Password.place(x=120, y=300)

    button_reg = Button(text="Зарегистрироваться", font="Arial 12", bg="#00BFFF", fg="#FFFFFF", command=reg_teach)
    button_reg.place(x=160, y=340)


def reg_teach():
    global Name, Surname, name, surname, Password
    password = Password.get()
    if password == "Уч74812":
        f = open("reg_teachers.txt", "r")
        is_in = False
        name = Name.get()
        surname = Surname.get()
        for teacher in f:
            teacher = teacher.replace("\n", "")
            teacher = teacher.split()
            if surname == teacher[0] and name == teacher[1]:
                is_in = True
        f.close()
        f = open("reg_teachers.txt", "a")
        if not is_in:
            f.write(surname + " " + name + " 0" + "\n")
        f.close()
        choose_teach()
    else:
        messagebox.showerror("Ошибка", "Неверный пароль!")


def rate_teach():
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    root.geometry("500x450")
    label_rating = Label(text="Топ учителей", font="Arial 13", bg="#FFFFFF")
    label_rating.place(x=150, y=50)
    d = dict()
    names = []
    f = open("reg_teachers.txt", "r")
    max_points = 0
    for teacher in f:
        teacher = teacher.replace("\n", "")
        teacher = teacher.split()
        name = teacher[0] + " " + teacher[1]
        points = 0
        for j in range(2, len(teacher)):
            points += int(teacher[j])
        d[name] = points
        names.append(name)
        if max_points < points:
            max_points = points
    f.close()
    names = sorted(names)
    Text = scrolledtext.ScrolledText(width=40, height=10)
    Text.place(x=50, y=100)
    count = 1
    while max_points >= 0:
        for i in names:
            if d[i] == max_points:
                if d[i] in [11, 12, 13, 14]:
                    word = "баллов"
                elif d[i] % 10 == 1:
                    word = "балл"
                elif d[i] % 10 in [2, 3, 4]:
                    word = "балла"
                else:
                    word = "баллов"
                Text.insert(INSERT, str(count) + " " + i + " " + str(d[i]) + " " + word +"\n")
                count += 1
        max_points -= 1
    Text.config(state=DISABLED)
    button_back = Button(text="Назад", font="Arial 12", bg="#FF0000", command=choose_teach)
    button_back.place(x=20, y=400)


def choose_teach():
    global Name, Surname, name, surname
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    objects = root.pack_slaves()
    for i in objects:
        i.destroy()
    root.geometry("500x500")

    load = Image.open("choose1.jpg")
    render = ImageTk.PhotoImage(load)
    img = Label(image=render)
    img.image = render
    img.place(x=0, y=0)

    label_hello = Label(text="Добро пожаловать, {} {}!".format(surname, name), font="Arial 12", bg="#FFFCE9")
    label_hello.place(x=120, y=40)
    label_choose = Label(text="Выберите уровень:", font="Arial 12", bg="#FFFCE9")
    label_choose.place(x=120, y=90)
    button_okr = Button(text="Окружающий мир", font="Arial 12", bg="#ADFF2F", command=add_quest_okr)
    button_okr.place(x=120, y=170)
    button_rus = Button(text="Русский язык", font="Arial 12", bg="#ADFF2F", command=add_quest_rus)
    button_rus.place(x=120, y=210)
    button_ethics = Button(text="Этика", font="Arial 12", bg="#ADFF2F", command=add_quest_et)
    button_ethics.place(x=120, y=250)
    button_rate = Button(text="Рейтинг учителей", font="Arial 12", bg="orange", command=rate_teach)
    button_rate.place(x=30, y=410)


def add_quest_okr():
    global entry_quest, entry_var1, entry_var2, entry_var3, right_ans
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    root.geometry("500x500")
    label_quest = Label(text="Текст вопроса", font="Arial 12", bg="#FFFFFF")
    label_quest.place(x=50, y=90)
    entry_quest = Entry(width=43, font="11")
    entry_quest.place(x=50, y=120)
    label_var = Label(text="Варианты ответов", font="Arial 12", bg="#FFFFFF")
    label_var.place(x=50, y=150)
    entry_var1 = Entry(width=30, font="11")
    entry_var1.place(x=50, y=180)
    entry_var2 = Entry(width=30, font="11")
    entry_var2.place(x=50, y=210)
    entry_var3 = Entry(width=30, font="11")
    entry_var3.place(x=50, y=240)
    label_ans = Label(text="Номер правильного ответа", font="Arial 12", bg="#FFFFFF")
    label_ans.place(x=50, y=270)
    right_ans = Combobox(width=55, state="readonly")
    right_ans["values"] = ("-", "1", "2", "3")
    right_ans.current(0)
    right_ans.place(x=50, y=300)
    button_add = Button(text="Добавить вопрос", font="Arial 12", bg="#00FF00", command=add_question_okr)
    button_add.place(x=340, y=450)
    button_back = Button(text="Назад", font="Arial 12", bg="#FF0000", command=choose_teach)
    button_back.place(x=20, y=450)


def add_question_okr():
    global entry_quest, entry_var1, entry_var2, entry_var3, right_ans, name, surname
    if entry_quest.get() == "" or entry_var1.get() == "" or entry_var2.get() == "" or entry_var3.get() == "" or right_ans.get() == "-":
        messagebox.showerror("Ошибка!", "Вы не до конца заполнили форму!")
    else:
        f = open("okrugaushi_mir.txt", "a")
        f.write(entry_quest.get() + "\n")
        f.write(entry_var1.get() + "\n")
        f.write(entry_var2.get() + "\n")
        f.write(entry_var3.get() + "\n")
        f.write(right_ans.get() + "\n")
        f.close()
        f = open("reg_teachers.txt", "r")
        s = f.read()
        f.close()
        f = open("reg_teachers.txt", "w")
        s = s.split("\n")
        for teacher in s:
            if teacher != "":
                teacher = teacher.split()
                if teacher[0] == surname and teacher[1] == name:
                    teacher[2] = str(int(teacher[2]) + 1)
                f.write(teacher[0] + " " + teacher[1] + " " + teacher[2] + "\n")
        f.close()
        messagebox.showinfo("Поздравляем!", "Вы успешно добавили вопрос!")
        choose_teach()


def add_quest_rus():
    global entry_quest, entry_var1, entry_var2, entry_var3, right_ans
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    root.geometry("500x500")
    label_quest = Label(text="Текст вопроса", font="Arial 12", bg="#FFFFFF")
    label_quest.place(x=50, y=90)
    entry_quest = Entry(width=43, font="11")
    entry_quest.place(x=50, y=120)
    label_var = Label(text="Варианты ответов", font="Arial 12", bg="#FFFFFF")
    label_var.place(x=50, y=150)
    entry_var1 = Entry(width=30, font="11")
    entry_var1.place(x=50, y=180)
    entry_var2 = Entry(width=30, font="11")
    entry_var2.place(x=50, y=210)
    entry_var3 = Entry(width=30, font="11")
    entry_var3.place(x=50, y=240)
    label_ans = Label(text="Номер правильного ответа", font="Arial 12", bg="#FFFFFF")
    label_ans.place(x=50, y=270)
    right_ans = Combobox(width=55, state="readonly")
    right_ans["values"] = ("-", "1", "2", "3")
    right_ans.current(0)
    right_ans.place(x=50, y=300)
    button_add = Button(text="Добавить вопрос", font="Arial 12", bg="#00FF00", command=add_question_rus)
    button_add.place(x=340, y=450)
    button_back = Button(text="Назад", font="Arial 12", bg="#FF0000", command=choose_teach)
    button_back.place(x=20, y=450)


def add_question_rus():
    global entry_quest, entry_var1, entry_var2, entry_var3, right_ans, name, surname
    if entry_quest.get() == "" or entry_var1.get() == "" or entry_var2.get() == "" or entry_var3.get() == "" or right_ans.get() == "-":
        messagebox.showerror("Ошибка!", "Вы не до конца заполнили форму!")
    else:
        f = open("russian.txt", "a")
        f.write(entry_quest.get() + "\n")
        f.write(entry_var1.get() + "\n")
        f.write(entry_var2.get() + "\n")
        f.write(entry_var3.get() + "\n")
        f.write(right_ans.get() + "\n")
        f.close()
        f = open("reg_teachers.txt", "r")
        s = f.read()
        f.close()
        f = open("reg_teachers.txt", "w")
        s = s.split("\n")
        for teacher in s:
            if teacher != "":
                teacher = teacher.split()
                if teacher[0] == surname and teacher[1] == name:
                    teacher[2] = str(int(teacher[2]) + 1)
                f.write(teacher[0] + " " + teacher[1] + " " + teacher[2] + "\n")
        f.close()
        messagebox.showinfo("Поздравляем!", "Вы успешно добавили вопрос!")
        choose_teach()


def add_quest_et():
    global entry_quest, entry_var1, entry_var2, entry_var3, right_ans
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    root.geometry("500x500")
    label_quest = Label(text="Текст вопроса", font="Arial 12", bg="#FFFFFF")
    label_quest.place(x=50, y=90)
    entry_quest = Entry(width=43, font="11")
    entry_quest.place(x=50, y=120)
    label_var = Label(text="Варианты ответов", font="Arial 12", bg="#FFFFFF")
    label_var.place(x=50, y=150)
    entry_var1 = Entry(width=30, font="11")
    entry_var1.place(x=50, y=180)
    entry_var2 = Entry(width=30, font="11")
    entry_var2.place(x=50, y=210)
    entry_var3 = Entry(width=30, font="11")
    entry_var3.place(x=50, y=240)
    label_ans = Label(text="Номер правильного ответа", font="Arial 12", bg="#FFFFFF")
    label_ans.place(x=50, y=270)
    right_ans = Combobox(width=55, state="readonly")
    right_ans["values"] = ("-", "1", "2", "3")
    right_ans.current(0)
    right_ans.place(x=50, y=300)
    button_add = Button(text="Добавить вопрос", font="Arial 12", bg="#00FF00", command=add_question_et)
    button_add.place(x=340, y=450)
    button_back = Button(text="Назад", font="Arial 12", bg="#FF0000", command=choose_teach)
    button_back.place(x=20, y=450)


def add_question_et():
    global entry_quest, entry_var1, entry_var2, entry_var3, right_ans, name, surname
    if entry_quest.get() == "" or entry_var1.get() == "" or entry_var2.get() == "" or entry_var3.get() == "" or right_ans.get() == "-":
        messagebox.showerror("Ошибка!", "Вы не до конца заполнили форму!")
    else:
        f = open("ethics.txt", "a")
        f.write(entry_quest.get() + "\n")
        f.write(entry_var1.get() + "\n")
        f.write(entry_var2.get() + "\n")
        f.write(entry_var3.get() + "\n")
        f.write(right_ans.get() + "\n")
        f.close()
        f = open("reg_teachers.txt", "r")
        s = f.read()
        f.close()
        f = open("reg_teachers.txt", "w")
        s = s.split("\n")
        for teacher in s:
            if teacher != "":
                teacher = teacher.split()
                if teacher[0] == surname and teacher[1] == name:
                    teacher[2] = str(int(teacher[2]) + 1)
                f.write(teacher[0] + " " + teacher[1] + " " + teacher[2] + "\n")
        f.close()
        messagebox.showinfo("Поздравляем!", "Вы успешно добавили вопрос!")
        choose_teach()


def reg_menu():
    global Name, Surname
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    root.geometry("500x500")

    load = Image.open("registration1.jpg")
    render = ImageTk.PhotoImage(load)
    img = Label(image=render)
    img.image = render
    img.place(x=0, y=0)

    label = Label(text="Регистрация", font="Arial 18", bg="#FFFFFF")
    label.place(x=170, y=120)

    label_surname = Label(text="Введите фамилию:", font="Arial 12", bg="#FFFFFF")
    label_surname.place(x=120, y=180)
    label_name = Label(text="Введите имя:", font="Arial 12", bg="#FFFFFF")
    label_name.place(x=120, y=250)

    Surname = Entry(width=28, font="10")
    Surname.place(x=120, y=210)
    Name = Entry(width=28, font="10")
    Name.place(x=120, y=280)
    button_reg = Button(text="Зарегистрироваться", font="Arial 12", command=registration, bg="#00BFFF", fg="#FFFFFF")
    button_reg.place(x=160, y=330)


def registration():
    global Name, Surname, name, surname
    f = open("registrated.txt", "r")
    is_in = False
    name = Name.get()
    surname = Surname.get()
    for pupil in f:
        pupil = pupil.replace("\n", "")
        pupil = pupil.split()
        if surname == pupil[0] and name == pupil[1]:
            is_in = True
    f.close()
    f = open("registrated.txt", "a")
    if not is_in:
        f.write(surname + " " + name + " 0" + " 0" + " 0" + " 0" + "\n")
    f.close()
    choose_menu()


def check_math():
    global math_labels, n, name, surname, button_check, button_back
    right = 0
    for i in range(n):
        if str(eval(str(math_labels[i][0]) + math_labels[i][2] + str(math_labels[i][1]))) == math_labels[i][3].get():
            math_labels[i][3].config(bg="#00FF00")
            right += 1
        else:
            math_labels[i][3].config(bg="#FF0000")
    if right in [11, 12, 13, 14]:
        word = "баллов"
    elif right % 10 == 1:
        word = "балл"
    elif right % 10 in [2, 3, 4]:
        word = "балла"
    else:
        word = "баллов"
    f = open("registrated.txt", "r")
    s = f.read()
    f.close()
    f = open("registrated.txt", "w")
    s = s.split("\n")
    for pupil in s:
        if pupil != "":
            pupil = pupil.split()
            if surname == pupil[0] and name == pupil[1] and int(pupil[2]) < right:
                pupil[2] = str(right)
            f.write(pupil[0] + " " + pupil[1] + " " + pupil[2] + " " + pupil[3] + " " + pupil[4] + " " + pupil[5] + "\n")
    f.close()
    ans = messagebox.askyesno("Результат", "Вы получили {} ".format(right) + word + " из 32\nВы хотите узнать правильные ответы?")
    if ans:
        for i in range(n):
            math_labels[i][3].delete(0, END)
            math_labels[i][3].insert(0, str(eval(str(math_labels[i][0]) + math_labels[i][2] + str(math_labels[i][1]))))
            math_labels[i][3].config(bg="white", state=DISABLED)
        button_check.config(state=DISABLED)
        button_back.config(command=back_to_menu1)
    else:
        choose_menu()


def back_to_menu():
    f = messagebox.askyesno("Внимание!", "Вы уверены, что хотите вернуться в меню?\nВаш результат не сохранится!")
    if f:
        choose_menu()


def back_to_menu1():
    choose_menu()


def simple_math():
    global math_labels, n, button_check, button_back
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    root.geometry("500x450")
    operations = ["*", ":", "+", "-"]
    n = 32
    math_labels = [["" for _ in range(4)] for _ in range(n)]
    delx = 0
    dely = 0
    for i in range(n):
        operation = operations[random.randint(0, 3)]
        if operation == "*":
            x1 = 0
            x2 = 10
            math_labels[i][0] = random.randint(x1, x2)
            Label(text=str(math_labels[i][0]), font="Arial 11", bg="#FFFFFF").place(x=delx*60+30, y=dely*100+30)
            math_labels[i][1] = random.randint(x1, x2)
            Label(text=str(math_labels[i][1]), font="Arial 11", bg="#FFFFFF").place(x=delx*60+30, y=dely*100+30+17)
            math_labels[i][2] = operation
            Label(text=operation, font="Arial 11", bg="#FFFFFF").place(x=delx * 60 - 12 + 30, y=dely * 100 + 30 + 8)
        elif operation == ":":
            x1 = random.randint(1, 10)
            x2 = x1 * random.randint(1, 10)
            math_labels[i][0] = x2
            Label(text=str(math_labels[i][0]), font="Arial 11", bg="#FFFFFF").place(x=delx*60+30, y=dely*100+30)
            math_labels[i][1] = x1
            Label(text=str(math_labels[i][1]), font="Arial 11", bg="#FFFFFF").place(x=delx*60+30, y=dely*100+30+17)
            math_labels[i][2] = "//"
            Label(text=operation, font="Arial 11", bg="#FFFFFF").place(x=delx * 60 - 12 + 30, y=dely * 100 + 30 + 8)
        elif operation == "+":
            x1 = 0
            x2 = 99
            math_labels[i][0] = random.randint(x1, x2)
            Label(text=str(math_labels[i][0]), font="Arial 11", bg="#FFFFFF").place(x=delx*60+30, y=dely*100+30)
            math_labels[i][1] = random.randint(x1, x2)
            Label(text=str(math_labels[i][1]), font="Arial 11", bg="#FFFFFF").place(x=delx*60+30, y=dely*100+30+17)
            math_labels[i][2] = operation
            Label(text=operation, font="Arial 11", bg="#FFFFFF").place(x=delx * 60 - 12 + 30, y=dely * 100 + 30 + 8)
        else:
            x1 = 0
            x2 = 99
            math_labels[i][0] = random.randint(x1, x2)
            Label(text=str(math_labels[i][0]), font="Arial 11", bg="#FFFFFF").place(x=delx*60+30, y=dely*100+30)
            math_labels[i][1] = random.randint(x1, x2)
            Label(text=str(math_labels[i][1]), font="Arial 11", bg="#FFFFFF").place(x=delx*60+30, y=dely*100+30+17)
            math_labels[i][2] = operation
            Label(text=operation, font="Arial 11", bg="#FFFFFF").place(x=delx * 60 - 12 + 30, y=dely * 100 + 30 + 8)
        math_labels[i][3] = Entry(width=3)
        math_labels[i][3].place(x=delx*60+1+30, y=dely*100+30+36)
        if delx < 7:
            delx += 1
        else:
            delx = 0
            dely += 1
    button_check = Button(text="Проверить", font="Arial 14", bg="#00FF00", command=check_math)
    button_check.place(x=370, y=400)
    button_back = Button(text="Назад", font="Arial 12", bg="#FF0000", command=back_to_menu)
    button_back.place(x=20, y=400)


def check_okr_mir():
    global answers, right_answers, button_check, button_back
    right = 0
    for i in range(len(answers)):
        if answers[i].get() == right_answers[i][0]:
            right += 1
    if right in [11, 12, 13, 14]:
        word = "баллов"
    elif right % 10 == 1:
        word = "балл"
    elif right % 10 in [2, 3, 4]:
        word = "балла"
    else:
        word = "баллов"
    f = open("registrated.txt", "r")
    s = f.read()
    f.close()
    f = open("registrated.txt", "w")
    s = s.split("\n")
    for pupil in s:
        if pupil != "":
            pupil = pupil.split()
            if surname == pupil[0] and name == pupil[1] and int(pupil[3]) < right:
                pupil[3] = str(right)
            f.write(pupil[0] + " " + pupil[1] + " " + pupil[2] + " " + pupil[3] + " " + pupil[4] + " " + pupil[5] + "\n")
    f.close()
    ans = messagebox.askyesno("Результат", "Вы получили {} ".format(right) + word + " из 6\nВы хотите узнать правильные ответы?")
    if ans:
        for i in range(6):
            answers[i].current(right_answers[i][1])
            button_check.config(state=DISABLED)
            button_back.config(command=back_to_menu1)
    else:
        choose_menu()


def create_test_okr():
    f = open("okrugaushi_mir.txt", "r")
    n = 0
    for line in f:
        n += 1
    n //= 5
    f.close()
    numbers = []
    k = 6
    while k > 0:
        number = random.randint(0, n-1)
        if number not in numbers:
            numbers.append(number)
            k -= 1
    return sorted(numbers)


def okr_mir():
    global answers, right_answers, button_check, button_back
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    root.geometry("570x450")
    numbers = create_test_okr()
    f = open("okrugaushi_mir.txt", "r")
    question_labels = []
    right_answers = []
    answers = []
    k = 6
    i = 0
    j = 0
    while i < k:
        s = str(f.readline())
        s1, s2, s3 = str(f.readline()), str(f.readline()), str(f.readline())
        s123 = []
        s123.append(s1)
        s123.append(s2)
        s123.append(s3)
        s_right = int(f.readline())
        if numbers[i] == j:
            question_labels.append(Label(text=s, font="Arial 9", bg="#FFFFFF"))
            question_labels[i].place(x=20, y=30 + 50 * i)
            answers.append(Combobox(width=55, state="readonly"))
            answers[i]["values"] = ("-", s1, s2, s3)
            answers[i].current(0)
            answers[i].place(x=100, y=50 + 50 * i)
            right_answers.append([s123[s_right-1], s_right])
            i += 1
            j += 1
        else:
            j += 1
    f.close()
    button_check = Button(text="Проверить", font="Arial 14", bg="#00FF00", command=check_okr_mir)
    button_check.place(x=440, y=400)
    button_back = Button(text="Назад", font="Arial 12", bg="#FF0000", command=back_to_menu)
    button_back.place(x=20, y=400)


def check_rus():
    global answers, right_answers, radios, button_back, button_back
    right = 0
    for i in range(len(answers)):
        if answers[i].get() == right_answers[i]:
            right += 1
    if right in [11, 12, 13, 14]:
        word = "баллов"
    elif right % 10 == 1:
        word = "балл"
    elif right % 10 in [2, 3, 4]:
        word = "балла"
    else:
        word = "баллов"
    f = open("registrated.txt", "r")
    s = f.read()
    f.close()
    f = open("registrated.txt", "w")
    s = s.split("\n")
    for pupil in s:
        if pupil != "":
            pupil = pupil.split()
            if surname == pupil[0] and name == pupil[1] and int(pupil[4]) < right:
                pupil[4] = str(right)
            f.write(pupil[0] + " " + pupil[1] + " " + pupil[2] + " " + pupil[3] + " " + pupil[4] + " " + pupil[5] + "\n")
    f.close()
    ans = messagebox.askyesno("Результат",
                              "Вы получили {} ".format(right) + word + " из 10\nВы хотите узнать правильные ответы?")
    if ans:
        for i in range(10):
            radios[i][right_answers[i]-1].config(bg="#00FF00")
            if answers[i].get() != right_answers[i] and answers[i].get() != 0:
                radios[i][answers[i].get()-1].config(bg="#FF0000")
            button_check.config(state=DISABLED)
            button_back.config(command=back_to_menu1)
    else:
        choose_menu()


def create_test_rus():
    f = open("russian.txt", "r")
    n = 0
    for line in f:
        n += 1
    n //= 5
    f.close()
    numbers = []
    k = 10
    while k > 0:
        number = random.randint(0, n-1)
        if number not in numbers:
            numbers.append(number)
            k -= 1
    return sorted(numbers)


def russian():
    global answers, right_answers, radios, button_check, button_back
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    root.geometry("570x450")
    style_frame = ttk.Style()
    style_frame.configure("BW.TFrame", background="#FFFFFF")
    notebook = ttk.Notebook()
    tabs = []
    numbers = create_test_rus()
    f = open("russian.txt", "r")
    k = 10
    i = 0
    j = 0
    answers = []
    right_answers = []
    radios = []
    while i < k:
        s = str(f.readline())
        s1, s2, s3 = str(f.readline()), str(f.readline()), str(f.readline())
        s_right = int(f.readline())
        if numbers[i] == j:
            tabs.append(ttk.Frame(notebook, style="BW.TFrame"))
            answers.append(IntVar())
            label_question = Label(tabs[i], text=s, font="Arial 12", bg="#FFFFFF")
            label_question.place(x=30, y=20)
            radios.append([Radiobutton(tabs[i], text=s1, value=1, variable=answers[i], bg="#FFFFFF"),
                           Radiobutton(tabs[i], text=s2, value=2, variable=answers[i], bg="#FFFFFF"),
                           Radiobutton(tabs[i], text=s3, value=3, variable=answers[i], bg="#FFFFFF")])
            radios[i][0].place(x=30, y=50)
            radios[i][1].place(x=30, y=100)
            radios[i][2].place(x=30, y=150)
            right_answers.append(s_right)
            notebook.add(tabs[i], text="Номер {}".format(i + 1))
            i += 1
            j += 1
        else:
            j += 1
    notebook.pack(expand=1, fill="both")
    f.close()
    button_check = Button(text="Проверить", font="Arial 14", bg="#00FF00", command=check_rus)
    button_check.place(x=440, y=400)
    button_back = Button(text="Назад", font="Arial 12", bg="#FF0000", command=back_to_menu)
    button_back.place(x=20, y=400)


def check_ethics():
    global answers, right_answers, radios, button_check, button_back
    right = 0
    for i in range(len(answers)):
        if answers[i].get() == right_answers[i]:
            right += 1
    if right in [11, 12, 13, 14]:
        word = "баллов"
    elif right % 10 == 1:
        word = "балл"
    elif right % 10 in [2, 3, 4]:
        word = "балла"
    else:
        word = "баллов"
    f = open("registrated.txt", "r")
    s = f.read()
    f.close()
    f = open("registrated.txt", "w")
    s = s.split("\n")
    for pupil in s:
        if pupil != "":
            pupil = pupil.split()
            if surname == pupil[0] and name == pupil[1] and int(pupil[5]) < right:
                pupil[5] = str(right)
            f.write(pupil[0] + " " + pupil[1] + " " + pupil[2] + " " + pupil[3] + " " + pupil[4] + " " + pupil[5] + "\n")
    f.close()
    ans = messagebox.askyesno("Результат",
                              "Вы получили {} ".format(right) + word + " из 10\nВы хотите узнать правильные ответы?")
    if ans:
        for i in range(10):
            radios[i][right_answers[i] - 1].config(bg="#00FF00")
            if answers[i].get() != right_answers[i] and answers[i].get() != 0:
                radios[i][answers[i].get() - 1].config(bg="#FF0000")
            button_check.config(state=DISABLED)
            button_back.config(command=back_to_menu1)
    else:
        choose_menu()


def create_test_ethics():
    global answers, right_answers
    f = open("ethics.txt", "r")
    n = 0
    for line in f:
        n += 1
    n //= 5
    f.close()
    numbers = []
    k = 10
    while k > 0:
        number = random.randint(0, n - 1)
        if number not in numbers:
            numbers.append(number)
            k -= 1
    return sorted(numbers)


def ethics():
    global answers, right_answers, radios, button_check, button_back
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    root.geometry("620x450")
    style_frame = ttk.Style()
    style_frame.configure("BW.TFrame", background="#FFFFFF")
    notebook = ttk.Notebook()
    tabs = []
    numbers = create_test_ethics()
    f = open("ethics.txt", "r")
    k = 10
    i = 0
    j = 0
    answers = []
    right_answers = []
    radios = []
    while i < k:
        s = str(f.readline())
        s1, s2, s3 = str(f.readline()), str(f.readline()), str(f.readline())
        s_right = int(f.readline())
        if numbers[i] == j:
            tabs.append(ttk.Frame(notebook, style="BW.TFrame"))
            answers.append(IntVar())
            label_question = Label(tabs[i], text=s, font="Arial 12", bg="#FFFFFF")
            label_question.place(x=30, y=20)
            radios.append([Radiobutton(tabs[i], text=s1, value=1, variable=answers[i], bg="#FFFFFF"),
                           Radiobutton(tabs[i], text=s2, value=2, variable=answers[i], bg="#FFFFFF"),
                           Radiobutton(tabs[i], text=s3, value=3, variable=answers[i], bg="#FFFFFF")])
            radios[i][0].place(x=30, y=50)
            radios[i][1].place(x=30, y=100)
            radios[i][2].place(x=30, y=150)
            right_answers.append(s_right)
            notebook.add(tabs[i], text="Номер {}".format(i + 1))
            i += 1
            j += 1
        else:
            j += 1
    notebook.pack(expand=1, fill="both")
    f.close()
    button_check = Button(text="Проверить", font="Arial 14", bg="#00FF00", command=check_ethics)
    button_check.place(x=490, y=400)
    button_back = Button(text="Назад", font="Arial 12", bg="#FF0000", command=back_to_menu)
    button_back.place(x=20, y=400)


def rate():
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    objects = root.pack_slaves()
    for i in objects:
        i.destroy()
    root.geometry("500x450")
    label_rating = Label(text="Топ участников", font="Arial 13", bg="#FFFFFF")
    label_rating.place(x=150, y=50)
    d = dict()
    names = []
    f = open("registrated.txt", "r")
    max_points = 0
    for pupil in f:
        pupil = pupil.replace("\n", "")
        pupil = pupil.split()
        name = pupil[0] + " " + pupil[1]
        points = 0
        for j in range(2, len(pupil)):
            points += int(pupil[j])
        d[name] = points
        names.append(name)
        if max_points < points:
            max_points = points
    f.close()
    names = sorted(names)
    Text = scrolledtext.ScrolledText(width=40, height=10)
    Text.place(x=50, y=100)
    count = 1
    while max_points >= 0:
        for i in names:
            if d[i] == max_points:
                if d[i] in [11, 12, 13, 14]:
                    word = "баллов"
                elif d[i] % 10 == 1:
                    word = "балл"
                elif d[i] % 10 in [2, 3, 4]:
                    word = "балла"
                else:
                    word = "баллов"
                Text.insert(INSERT, str(count) + " " + i + " " + str(d[i]) + " " + word +"\n")
                count += 1
        max_points -= 1
    Text.config(state=DISABLED)
    button_back = Button(text="Назад", font="Arial 12", bg="#FF0000", command=back_to_menu1)
    button_back.place(x=20, y=400)


def choose_menu():
    global Name, Surname, name, surname
    objects = root.place_slaves()
    for i in objects:
        i.destroy()
    objects = root.pack_slaves()
    for i in objects:
        i.destroy()
    root.geometry("500x500")

    load = Image.open("choose1.jpg")
    render = ImageTk.PhotoImage(load)
    img = Label(image=render)
    img.image = render
    img.place(x=0, y=0)

    label_hello = Label(text="Добро пожаловать, {} {}!".format(surname, name), font="Arial 12", bg="#FFFCE9")
    label_hello.place(x=120, y=40)
    label_choose = Label(text="Выбери уровень:", font="Arial 12", bg="#FFFCE9")
    label_choose.place(x=120, y=90)
    button_math = Button(text="Простая математика", font="Arial 12", command=simple_math, bg="#ADFF2F")
    button_math.place(x=120, y=130)
    button_okr = Button(text="Окружающий мир", font="Arial 12", command=okr_mir, bg="#ADFF2F")
    button_okr.place(x=120, y=170)
    button_rus = Button(text="Русский язык", font="Arial 12", command=russian, bg="#ADFF2F")
    button_rus.place(x=120, y=210)
    button_ethics = Button(text="Этика", font="Arial 12", command=ethics, bg="#ADFF2F")
    button_ethics.place(x=120, y=250)
    button_rate = Button(text="Рейтинг участников", font="Arial 12", bg="orange", command=rate)
    button_rate.place(x=30, y=410)
    progress_label = Label(text="Прогресс выполнения заданий", font="Arial 10", bg="#FBF499")
    progress_label.place(x=283, y=390)
    f = open("registrated.txt", "r")
    for pupil in f:
        pupil = pupil.replace("\n", "")
        pupil = pupil.split()
        if surname == pupil[0] and name == pupil[1]:
            points = 0
            for j in range(2, len(pupil)):
                points += int(pupil[j])
            progress = points / 58 * 100
    progressbar = Progressbar(length=200)
    progressbar.config(value=int(progress))
    progressbar.place(x=280, y=420)


main_menu()

root.mainloop()