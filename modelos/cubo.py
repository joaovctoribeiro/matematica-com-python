import math

class Cubo:

    def __init__(self, aresta):
        self.aresta = aresta

    def volume(self):
        return self.aresta ** 3

    def area_total(self):
        return 6 * (self.aresta ** 2)
    
    def explicacao_volume(self):

        print("\nCálculo do volume do Cubo")

        print("Fórmula: V = a³")

        print(f"\na = {self.aresta}")
        print(f"V = {self.aresta}³")

        resultado = self.volume()

        print(f"V = {resultado}")