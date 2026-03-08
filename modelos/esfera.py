import math

class Esfera:

    def __init__(self, raio):
        self.raio = raio

    def volume(self):
        return (4/3) * math.pi * (self.raio ** 3)

    def area(self):
        return 4 * math.pi * (self.raio ** 2)

    def explicacao_volume(self):

        print("\nCálculo do volume da esfera")

        print("Fórmula: V = 4/3 * π * r³")

        print(f"\nr = {self.raio}")
        print(f"V = 4/3 * π * {self.raio}³")

        print(f"Resultado = {self.volume()}")