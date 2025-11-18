from abc import ABC, abstractmethod #type: ignore
from math import sqrt

class Shape(ABC):
    @abstractmethod #type: ignore
    def calculate_area() -> float:
        pass
    
    @abstractmethod #type: ignore
    def calculate_perimetr() -> float:
        pass
    
    def info(self) -> str:
        return 'Shape'

class Square(Shape):
    def __init__(self, side: int):
        self.side = side
    
    def calculate_area(self) -> float: #type: ignore
        return self.side**2

    def calculate_perimetr(self) ->float: #type: ignore
        return self.side*4

    def info(self):
        return 'Квадрат'
    
    def __str__(self) -> str:
        return f'Квадрат со стороной {self.side}'
    
    def __len__(self) -> float:
        return self.calculate_perimetr()
    
    def __eq__(self, otheShapeS: float) -> bool: # type: ignore
        return self.calculate_area == otheShapeS

class Circle(Shape):
    def __init__(self, r: int):
        self.r = r
    
    def calculate_area(self) -> float: #type: ignore
        return 3.14159 * self.r ** 2
    
    def calculate_perimetr(self) -> float: #type: ignore
        return 2 * 3.14159 * self.r
    
    def info(self) -> str:
        return 'Круг'

    def __str__(self) -> str:
        return f'Круг с радиусом {self.r}'
    
    def __len__(self) -> float:
        return self.calculate_perimetr()
    
    def __eq__(self, otherShapeS: float) -> bool: #type: ignore
        return self.calculate_area() == otherShapeS
        

class GeometryCalculator():
    @staticmethod
    def validate_positive(number: int) -> bool:
        return number > 0

    @staticmethod
    def calculate_diagonal(length: float, width: float) -> float:
        return sqrt(length**2 + width**2)
    
    @staticmethod
    def is_larger(shape1: object, shape2: object) -> object:

        if shape1 == shape2:
            return f'{shape1} = {shape2}'
        else:
            return shape1 if shape1.calculate_area() > shape2.calculate_area() else shape2 #type:ignore



    
if __name__ == "__main__":
    square = Square(5)
    circle = Circle(7)
    squareTwo = Square(2)
    circleTwo = Circle(3)
    
    print(f'\n\n{square.info()}:\n{str(square)}\nS = {square.calculate_area()}\nP = {square.calculate_perimetr()}\n')
    
    print(f'\n\n{circle.info()}:\n{str(circle)}\nS = {circle.calculate_area()}\nP = {circle.calculate_perimetr()}\n')
    
    print(f'\n\nВалидатор:\n4 : {GeometryCalculator.validate_positive(4)}\n-3 : {GeometryCalculator.validate_positive(-3)}')
    
    print(f'\n\nДиагональ:\n 8 | 6 : {GeometryCalculator.calculate_diagonal(8, 6)}')
    
    print(f'\n\nЧто длиннее:\n{square} или {circle} : {GeometryCalculator.is_larger(square, circle)}')