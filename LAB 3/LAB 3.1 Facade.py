import random

class Generator:
    def generate(self, length):
        return [random.randint(1, 9) for _ in range(length)]

class Splitter:
    def split(self, matrix):
        parts = []
        parts.extend(matrix)
        size = len(matrix)
        for col in range(size):
            column = []
            for row in range(size):
                column.append(matrix[row][col])
            parts.append(column)

        main_diagonal = []
        for i in range(size):
            main_diagonal.append(matrix[i][i])
        parts.append(main_diagonal)

        secondary_diagonal = []
        for i in range(size):
            secondary_diagonal.append(matrix[i][size - 1 - i])
        parts.append(secondary_diagonal)
        return parts

class Verifier:
    def verify(self, lists):
        return len({sum(sublist) for sublist in lists}) == 1
 
class MagicSquareGenerator:
    def __init__(self):
        self.generator = Generator()
        self.splitter = Splitter()
        self.verifier = Verifier()
    
    def generate(self, size):
        while True:
            numbers = self.generator.generate(size * size)
            matrix = self._to_matrix(numbers, size)
            parts = self.splitter.split(matrix)
            if self.verifier.verify(parts):
                return matrix
    
    def _to_matrix(self, numbers, size):
        matrix = []
        for i in range(0, len(numbers), size):
            matrix.append(numbers[i:i + size])
        return matrix

gen = MagicSquareGenerator()
square = gen.generate(10)

for row in square:
    print(row)