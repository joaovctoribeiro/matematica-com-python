import math

class Prisma:

    def __init__(self, area_base, altura, area_lateral):

        self.area_base = area_base
        self.altura = altura
        self.area_lateral = area_lateral

    def volume(self):
        return self.area_base * self.altura

    def area_total(self):
        return self.area_base + self.area_lateral

    def explicacao(self):

        print("\nCalculo do volume do Prisma")

        print("Fórmula:")
        print("V = Ab x h")

        print(f"\nAb = {self.area_base}")
        print(f"\nh = {self.altura}")

        resultado_volume = self.volume()

        print(f"V = {resultado_volume}")

        print("\nCalculo da Area Total do Prisma")

        print("Fórmula:")
        print("At = Ab + Al")

        print(f"\nAb = {self.area_base}")
        print(f"\nAl = {self.area_lateral}")

        resultado_area_lateral = self.area_total()

        print(f"Área Total = {resultado_area_lateral}")