import random

array = []
lines = 0
columns = 0

def input_size():
    global lines, columns
    print("\nВведите размер массива")
    lines = int(input("Количество строк: "))
    columns = int(input("Количество столбцов: "))
    print(f"Размер установлен: {lines} строк, {columns} столбцов.")

def create_array():
    global array, lines, columns
    while True:
        print("\nСоздание массива:")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        programm = int(input("Ваш выбор: "))
        if programm == 1:
            array = []
            for i in range(lines):
                column = []
                for j in range(columns):
                    number = int(input(f"Элемент [{i}][{j}]: "))
                    column.append(number)
                array.append(column)
            print("Массив создан")
            break
        elif programm == 2:
            array = []
            for i in range(lines):
                column = [random.randint(0, 100) for j in range(columns)]
                array.append(column)
            print("Массив создан")
            break
        else:
            break
        
def show_array():
    global array
    if array == []:
        print("Массив еще не создан")
        return
    else:
        print("\nВаш массив: ")
        for row in array:
            print(row)

def six_func(arr):
    print("\nФункция 6: Суммы строк и столбцов")
    print("Суммы строк: ")
    for i in range(lines):
        line_sum = sum(arr[i])
        print(f"Строка {i}: {line_sum}")
    print("Суммы столбцов: ")
    for i in range(columns):
        col_sum = 0 
        for j in range(lines):
            col_sum += arr[j][i]
        print(f"  Столбец {i}: {col_sum}")

def seven_func(arr):
    print("\nФункция 7: Главная и побочная диагонали")
    main_d = []
    sec_d = []
    min_s = min(lines, columns)
    for i in range(min_s):
        main_d.append(arr[i][i])
        sec_d.append(arr[i][-1 - i])
    print(f"Главная диагональ: {main_d}")
    print(f"Побочная диагональ: {sec_d}")

def nine_func(arr):
    print("\nФункция 9: Сумма элементов выше главной диагонали")
    sum_d = 0
    for i in range(lines):
        for j in range(i + 1, columns):
            sum_d += arr[i][j]
    print(f"Сумма элементов выше главной диагонали: {sum_d}")

def tf_func(arr):
    print("\nФункция 24: Индексы максимального элемента")
    mx_a = max(arr[i][j] for i in range(lines) for j in range(columns))
    for i in range(lines):
        for j in range(columns):
            if arr[i][j] == mx_a:
                mx_i = i
                mx_j = j
    print(f"Максимальный элемент: {mx_a}")
    print(f"Находится в строке {mx_i}, столбце {mx_j}")

def ts_func(arr):
    print("\nФункция 26: Минимум среди максимумов строк")
    min_lines = min([max(arr[i]) for i in range(lines)])
    min_i = 0
    min_j = 0
    for i in range(lines):
        for j in range(columns):
            if arr[i][j] == min_lines:
                min_i = i
                min_j = j
    print(f"Минимальный элемент среди максимальных: {min_lines}")
    print(f"Находится в строке {min_i}, столбце {min_j}")

def main():
    while True:
        print("Главное меню:")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = int(input("Выберите пункт: "))
        if choice == 1:
            input_size()
        elif choice == 2:
            create_array()
        elif choice == 3:
            show_array()
        elif choice == 4:
            while True:
                print("\nВыполнение функций")
                print("1. Функция 6: Суммы строк и столбцов")
                print("2. Функция 7: Главная и побочная диагонали")
                print("3. Функция 9: Сумма элементов выше главной диагонали")
                print("4. Функция 24: Индексы максимального элемента")
                print("5. Функция 26: Минимум среди максимумов строк")
                print("0. Назад")
                f_choice = int(input("Выберите функцию: "))
                if f_choice == 0:
                    break
                elif f_choice == 1:
                    six_func(array)
                elif f_choice == 2:
                    seven_func(array)
                elif f_choice == 3:
                    nine_func(array)
                elif f_choice == 4:
                    tf_func(array)
                elif f_choice == 5:
                    ts_func(array)
        elif choice == 5:
            print("Выход из программы")
            break


if __name__ == "__main__":
    main()
