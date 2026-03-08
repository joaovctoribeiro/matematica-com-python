from modelos.cubo import Cubo
from modelos.esfera import Esfera
from modelos.prisma import Prisma
from modelos.piramide import Piramide
from data.historico import adicionar_historico

def calcular_cubo():

    aresta = float(input("Digite o valor da aresta: "))

    cubo = Cubo(aresta)

    resultado = cubo.volume()

    cubo.explicacao_volume()

    adicionar_historico(f"Cubo - Volume: {resultado}")


def calcular_esfera():

    raio = float(input("Digite o raio da esfera: "))

    esfera = Esfera(raio)

    resultado = esfera.volume()

    esfera.explicacao_volume()

    adicionar_historico(f"Esfera - Volume: {resultado}")

def calcular_prisma():
    
    area_base = float(input("Digite o valor da Área da Base: "))
    altura = float(input("Digite o valor da Altura: "))
    area_lateral = float(input("Digite o valor da Área Lateral: "))

    prisma = Prisma(area_base, altura, area_lateral)

    resultado_volume = prisma.volume()
    resultado_area_total = prisma.area_total()

    prisma.explicacao()

def calcular_piramide():
    
    area_base = float(input("Digite o valor da Área da Base: "))
    area_lateral = float(input("Digite o valor da Área da Lateral: "))
    altura = float(input("Digite o valor da Altura: "))

    piramide = Piramide(area_base, area_lateral, altura)

    resultado_volume = piramide.volume()
    resultado_area_total = piramide.area_total()

    piramide.explicacao()