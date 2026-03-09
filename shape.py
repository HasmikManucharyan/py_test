# Базовый класс для всех фигур
class Shape:
    def __init__(self, shape_id, shape_name):
        self.id = shape_id      # уникальный идентификатор фигуры
        self.name = shape_name  # тип фигуры (point, segment, circle, square)

# Класс для точки
class Point(Shape):
    def __init__(self, shape_id, x, y):
        super().__init__(shape_id, "point")
        # Проверяем, что координаты числа
        if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
            raise ValueError("Координаты должны быть числами")
        self.x = x
        self.y = y

# Класс для отрезка (сегмента)
class Segment(Shape):
    def __init__(self, shape_id, start: Point, end: Point):
        super().__init__(shape_id, "segment")
        # Отрезок должен состоять из двух точек
        if not isinstance(start, Point) or not isinstance(end, Point):
            raise ValueError("Сегмент должен быть создан из двух точек")
        self.start = start
        self.end = end

# Класс для круга
class Circle(Shape):
    def __init__(self, shape_id, center: Point, radius: float):
        super().__init__(shape_id, "circle")
        # Радиус должен быть положительным числом
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным числом")
        self.center = center
        self.radius = radius

# Класс для квадрата
class Square(Shape):
    def __init__(self, shape_id, side_length: float):
        super().__init__(shape_id, "squre")
        # Длина стороны должна быть положительной
        if side_length <= 0:
            raise ValueError("Длина стороны должна быть положительным числом")
        self.side_length = side_length

# Словарь для хранения всех фигур по их id
shapes = {}

# Добавляем фигуру в словарь
def add_shape(shape):
    shapes[shape.id] = shape  # если id уже есть, перезапишется

# Удаляем фигуру по id
def delete_shape(shape_id):
    if shape_id in shapes:
        del shapes[shape_id]

# Выводим список всех фигур (только имена)
def shapes_list(shapes):
    for i in shapes.values():
        print(i.name)