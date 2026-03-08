import math

class Piramide:

    def __init__(self, area_base, area_lateral, altura):
        self.area_base = area_base
        self.area_lateral = area_lateral
        self.altura = altura

    def volume(self):
        return (self.area_base * self.altura) / 3

    def area_total(self):
        return self.area_base + self.area_lateral

    def explicacao(self):
        print("\nCalculo do Volume da Pirâmide")

        print("Fórmula: ")
        print("V = Ab x h / 3")

        print(f"\nAb = {self.area_base}")
        print(f"\nAb = {self.altura}")

        resultado_volume = self.volume()

        print(f"V = {resultado_volume}")

        print("\nCalculo da Área Total da Pirâmide")

        print("Fórmula: ")
        print("At = Ab + Al")

        print(f"\nAb = {self.area_base}")
        print(f"\nAl = {self.area_lateral}")

        resultado_area_total = self.area_total()

        print(f"Área Total = {resultado_area_total}")