from shape import Point, Segment, Circle, Square, add_shape, delete_shape, shapes
# Функция для безопасного ввода чисел
def input_float(prompt):
    while True:
        value = input(prompt)
        try:
            return float(value)  # возвращаем корректное число
        except ValueError:
            print("Ошибка: введите число, а не текст!")

# Функция генерации уникального id
def get_next_id():
    if shapes:
        return max(shapes.keys()) + 1
    else:
        return 1

# Основная программа
def main():
    print("Добро пожаловать в простой векторный редактор!")
    print("Команды: add – добавить фигуру, delete – удалить фигуру, list – показать все фигуры, exit – выйти")

    while True:
        command = input("\nВведите команду: ").strip().lower()

        if command == "add":
            shape_type = input("Тип фигуры (point, segment, circle, square): ").strip().lower()
            shape_id = get_next_id()

            while True:
                try:
                    if shape_type == "point":
                        x = input_float("Введите x: ")
                        y = input_float("Введите y: ")
                        shape = Point(shape_id, x, y)
                        break

                    elif shape_type == "segment":
                        print("Начальная точка:")
                        x1 = input_float("  x: ")
                        y1 = input_float("  y: ")
                        print("Конечная точка:")
                        x2 = input_float("  x: ")
                        y2 = input_float("  y: ")
                        start = Point(0, x1, y1)
                        end = Point(0, x2, y2)
                        shape = Segment(shape_id, start, end)
                        break

                    elif shape_type == "circle":
                        print("Центр круга:")
                        cx = input_float("  x: ")
                        cy = input_float("  y: ")
                        radius = input_float("Введите радиус: ")
                        center = Point(0, cx, cy)
                        shape = Circle(shape_id, center, radius)
                        break

                    elif shape_type == "square":
                        side = input_float("Введите длину стороны: ")
                        shape = Square(shape_id, side)
                        break

                    else:
                        print("Неизвестный тип фигуры!")
                        break

                except ValueError as e:
                    print("Ошибка при создании фигуры:", )
                    print("Попробуйте снова.\n")

            else:
                continue  # если фигура не была создана, вернуться к команде

            add_shape(shape)
            print(f"{shape_type} добавлена с id {shape_id}")

        elif command == "delete":
            shape_type = input("Какой тип фигуры удалить? (point, segment, circle, square): ").strip().lower()
            try:
                shape_id = int(input("Введите id фигуры: "))
            except ValueError:
                print("Ошибка: id должен быть числом!")
                continue

            if shape_id in shapes and shapes[shape_id].name == shape_type:
                delete_shape(shape_id)
                print(f"{shape_type} с id {shape_id} удалена")
            else:
                print(f"{shape_type} с id {shape_id} не найдена")

        elif command == "list":
            if shapes:
                print("\nСписок фигур:")
                for s in shapes.values():
                    if s.name == "point":
                        print(f"id={s.id}, type={s.name}, x={s.x}, y={s.y}")
                    elif s.name == "segment":
                        print(f"id={s.id}, type={s.name}, start=({s.start.x},{s.start.y}), end=({s.end.x},{s.end.y})")
                    elif s.name == "circle":
                        print(f"id={s.id}, type={s.name}, center=({s.center.x},{s.center.y}), radius={s.radius}")
                    elif s.name == "square":
                        print(f"id={s.id}, type={s.name}, side_length={s.side_length}")
            else:
                print("Фигур нет")

        elif command == "exit":
            print("Выход из программы. Пока!")
            break

        else:
            print("Неизвестная команда! Попробуйте: add, delete, list, exit")


if __name__ == "__main__":
    main()