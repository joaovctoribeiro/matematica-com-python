from utils.menu import menu_principal
from services.service import calcular_cubo
from services.service import calcular_esfera
from services.service import calcular_prisma
from services.service import calcular_piramide
from data.historico import mostrar_historico

def iniciar():

    while True:

        opcao = menu_principal()

        if opcao == "1":
            calcular_cubo()

        elif opcao == "2":
            calcular_esfera()

        elif opcao == "3":
            calcular_prisma()

        elif opcao == "4":
            calcular_piramide()

        elif opcao == "5":
            mostrar_historico()

        elif opcao == "0":
            print("Encerrando sistema...")
            break

        else:
            print("Opção inválida")

if __name__ == "__main__":
    iniciar()