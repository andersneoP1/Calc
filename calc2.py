#----------------------------------------
from time import sleep
import sys
from webbrowser import open
def comparison():
    print('Введите два значения для сравнения (программа сравнивает a с b)')
    try:
        a=float(input('Первое значение: '))
        b=float(input('Второе значение: '))
        comparison=input('Оператор сравнения: ')
        if comparison=='==':
            print('Расчет...')
            sleep(2)
            print (f'Ответ {a==b}')
        elif comparison=='!=':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a!=b}')
        elif comparison=='>':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a>b}')
        elif comparison=='<':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a<b}')
        elif comparison=='<=':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a<=b}')
        elif comparison=='>=':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a>=b}')
        else:
            print('Ошибка')
    except ValueError:
        print('Ошибка')
    except ZeroDivisionError:
        print('Ошибка')
#----------------------------------------
def calc():
    print('Введите два значения ')
    try:
        a=float(input('Первое значение: '))
        b=float(input('Второе значение: '))
        action=input('Введите действие: ')
        if action=='+':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a+b}')
        elif action=='-':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a-b}')
        elif action=='*':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a*b}')
        elif action=='/':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a/b}')
        elif action=='//':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a//b}')
        elif action=='%':
            print('Расчет...')
            sleep(2)
            print(f'Ответ {a%b}')
        elif action=='**':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a**b}')
        else:
            print('Ошибка')
    except ValueError:
        print('Ошибка')
    except ZeroDivisionError:
        print('Ошибка')
#----------------------------------------
def bit():
    print('Введите два значения ')
    try:
        a = int(input('Первое значение: '))
        b = int(input('Второе значение: '))
        action=input('Введите действие: ')
        if action=='&':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a&b}')
        elif action=='|':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a|b}')
        elif action=='^':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a^b}')
        elif action=='~':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {~a}')
            print(f'Ответ: {~b}')
        elif action=='<<':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a<<b}')
        elif action=='>>':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a>>b}')
        else:
            print('Ошибка')
    except ValueError:
        print('Ошибка')
    except ZeroDivisionError:
        print('Ошибка')
#----------------------------------------
def affiliation():
    print('Введите две строчки ')
    try:
        a=input('Первая строка: ')
        b=input('Вторая строка: ')
        action=input('Выберите действие \n 1. a in b \n 2. a not in b \n 3. b in a \n 4. b not in a \n : ')
        if action=='1':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a in b}')
        elif action=='2':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {a not in b}')
        elif action=='3':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {b in a}')
        elif action=='4':
            print('Расчет...')
            sleep(2)
            print(f'Ответ: {b not in a}')
        else:
            print('Ошибка')
    except ValueError:
        print('Ошибка')
    except ZeroDivisionError:
        print('Ошибка')
#----------------------------------------
cycle=0
while cycle==0:
    def identity():
        print('С чем будем работать? \n 1. Строки \n 2. Числа \n 3. Списки')
        think_n_decide=input(':')
        try:
            if think_n_decide=='1':
                a=input('Первая строчка: ')
                b=input('Вторая строчка: ')
                action=input('Выберите оператора: \n 1. is \n 2. is not \n : ')
                if action=='1':
                    print('Расчет...')
                    sleep(2)
                    print(f'Ответ: a is b — {a is b}')
                elif action=='2':
                    print('Расчет...')
                    sleep(2)
                    print(f'Ответ: a is not b — {a is not b}')
            elif think_n_decide=='2':
                a=float(input('Первое число: '))
                b=float(input('Второе число: '))
                action=input('Выберите оператора: \n 1. is \n 2. is not \n : ')
                if action=='1':
                    print('Расчет...')
                    sleep(2)
                    print(f'Ответ: a is b — {a is b}')
                elif action=='2':
                    print('Расчет...')
                    sleep(2)
                    print(f'Ответ: a is not b — {a is not b}')
            elif think_n_decide=='3':
                a = list(map(int, input('Первый список (в виде строчки): ').split()))
                b = list(map(int, input('Второй список (в виде строчки): ').split()))
                action=input('Выберите оператора: \n 1. is \n 2. is not \n : ')
                if action=='1':
                    print('Расчет...')
                    sleep(2)
                    print(f'Ответ: a is b — {a is b}')
                elif action=='2':
                    print('Расчет...')
                    sleep(2)
                    print(f'Ответ: a is not b — {a is not b}')
            else:
                print('Ошибка')
        except ValueError:
            print('Ошибка')
        except ZeroDivisionError:
            print('Ошибка')
    def logic():
        print('Введите значения ')
        try:
            a=float(input('Первое значение: '))
            b=float(input('Первое значение: '))
            action=input('Выберите логического оператора \n 1. and \n 2. or \n 3. not \n : ')
            if action=='1':
                print('Расчет...')
                sleep(2)
                print(f'Ответ: a and b — {a and b}')
                print(f'Ответ: b and a — {b and a}')
            elif action=='2':
                print('Расчет...')
                sleep(2)
                print(f'Ответ: a or b — {a or b}')
                print(f'Ответ: b or a — {b or a}')
            elif action=='3':
                print('Расчет...')
                sleep(2)
                print(f'Ответ: НЕ a — {not(a)}')
                print(f'Ответ: НЕ b — {not(b)}')
            else:
                print('Ошибка')
        except ValueError:
            print('Ошибка')
        except ZeroDivisionError:
            print('Ошибка')
    def netcalc():
        open('https://okcalc.com/en/')
    #-------------------------------------------------------------------------------------------------------------------------
    cycle=0
    while cycle==0:
        decision=input('Выберите действие: \n 1. Сравнение \n 2. Арифметика \n 3. Побитовые операторы \n 4. Принадлежность/Непринадлежность \n 5. Тождественность \n 6. Логические операторы \n 7. Открыть веб-калькулятор \n : ')
        if decision=='1':
            cont='Y'
            while cont=='Y':
                comparison()
                sleep(1.5)
                cont = input(
                    'Y - Повторить эту операцию \n N - Вернуться к началу \n S - Завершить работу программы \n -->  ').upper()
                if cont == 'S':
                    sys.exit('Завершение работы... \n Работа программы успешно завершена ✔')
        elif decision=='2':
            cont='Y'
            while cont=='Y':
                calc()
                sleep(1.5)
                cont=input('Y - Повторить эту операцию \n N - Вернуться к началу \n S - Завершить работу программы \n -->  ').upper()
                if cont=='S':
                    sys.exit('Завершение работы... \n Работа программы успешно завершена ✔')
        elif decision=='3':
            cont='Y'
            while cont=='Y':
                bit()
                sleep(1.5)
                cont = input(
                    'Y - Повторить эту операцию \n N - Вернуться к началу \n S - Завершить работу программы \n -->  ').upper()
                if cont == 'S':
                    sys.exit('Завершение работы... \n Работа программы успешно завершена ✔')
        elif decision=='4':
            cont='Y'
            while cont=='Y':
                affiliation()
                sleep(1.5)
                cont = input(
                    'Y - Повторить эту операцию \n N - Вернуться к началу \n S - Завершить работу программы \n -->  ').upper()
                if cont == 'S':
                    sys.exit('Завершение работы... \n Работа программы успешно завершена ✔')
        elif decision=='5':
            cont='Y'
            while cont=='Y':
                identity()
                sleep(1.5)
                cont = input(
                    'Y - Повторить эту операцию \n N - Вернуться к началу \n S - Завершить работу программы \n -->  ').upper()
                if cont == 'S':
                    sys.exit('Завершение работы... \n Работа программы успешно завершена ✔')
        elif decision=='6':
            cont='Y'
            while cont=='Y':
                logic()
                sleep(1.5)
                cont = input(
                    'Y - Повторить эту операцию \n N - Вернуться к началу \n S - Завершить работу программы \n -->  ').upper()
                if cont == 'S':
                    sys.exit('Завершение работы... \n Работа программы успешно завершена ✔')
        elif decision=='7':
            cont='Y'
            while cont=='Y':
                netcalc()
                sleep(1.5)
                cont = input(
                    'Y - Повторить эту операцию \n N - Вернуться к началу \n S - Завершить работу программы \n -->  ').upper()
                if cont == 'S':
                    sys.exit('Завершение работы... \n Работа программы успешно завершена ✔')

        else:
            print('Ошибка: неверная цифра')



