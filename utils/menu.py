def menu_principal():

    print("\nCALCULADORA DE GEOMETRIA ESPACIAL")

    opcoes = [
        "1 - Cubo",
        "2 - Esfera",
        "3 - Prisma",
        "4 - Pirâmide",
        "5 - Ver histórico",
        "0 - Sair"
    ]

    for opcao in opcoes:
        print(opcao)

    escolha = input("\nEscolha uma opção: ")

    return escolha