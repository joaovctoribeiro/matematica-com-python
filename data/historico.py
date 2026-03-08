historico_calculos = []

def adicionar_historico(calculo):

    historico_calculos.append(calculo)


def mostrar_historico():

    print("\nHISTÓRICO DE CÁLCULOS\n")

    for item in historico_calculos:
        print(item)