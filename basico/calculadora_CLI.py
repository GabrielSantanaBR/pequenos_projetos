import math
import os
def limpar():
    os.system("cls")

def numeros():
    a = float(input("Qual numero gostaria de escolher?"))
    b = float(input("Qual numero gostaria de escolher?"))
    return a,b


def menu():
    return int(input("""
    ==============================
    Deseja realizar qual operação?
    [1] - Somar
    [2]- Subtrair
    [3]- Multiplicar
    [4]- Dividir
    [5] - Potencia
    [6] - Ver histórico
    [7] - Usar resultado do histórico
    [0] - Sair
    ==============================
    :return:
    """))

historico = []

while True:
    limpar()
    opcao = menu()

    if opcao == 0:
        print("Saindo...")
        break


    elif opcao == 6:
        print("\n===== HISTÓRICO =====")
        if len(historico) == 0:
            print("Nenhuma operação ainda.")
            input("\nPressione ENTER para continuar...")
            continue
        else:
            for i, valor in enumerate(historico):
                print(f"{i} -> {valor}")
        print("=" * 25)
        input("\nPressione ENTER para continuar...")
        continue

    elif opcao == 7:
        if len(historico) == 0:
            print("Nenhum resultado ainda.")
            input("\nPressione ENTER para continuar...")
            continue

        a = historico[-1]
        print("Usando ultimo resultado ", a)
        b = float(input("Digite o novo número: "))

        print("""
            Escolha a operação:
            [1] Soma
            [2] Subtração
            [3] Multiplicação
            [4] Divisão
            [5] Potência
            """)

        op = int(input("Opção: "))
        if op == 1:
            resultado = a + b
        elif op == 2:
            resultado = a - b
        elif op == 3:
            resultado = a * b
        elif op == 4:
            if b == 0:
                print("Divisão por zero")
                input("Pressione ENTER...")
                continue
            resultado = a / b
        elif op == 5:
            resultado = a ** b
        else:
            print("Operação inválida")
            input("Pressione ENTER...")
            continue

        print("Resultado:", resultado)
        historico.append(resultado)
        input("Pressione ENTER...")
        continue

    else:
        a,b = numeros()

    if opcao == 1:
        resultado = a+b

    elif opcao == 2:
        resultado = a-b

    elif opcao == 3:
        resultado = a*b

    elif opcao == 4:
        if b == 0:
            print("Divisão por zero não é possivel.")
            input("Pressione ENTER...")
            continue
        resultado = a/b

    elif opcao == 5:
        resultado = a**b

    else:
        print("Opcão invalida")
        input("Pressione ENTER...")
        continue

    print("\033[94mCalculando...\033[0m")
    print("\033[92mResultado:", resultado, "\033[0m")
    historico.append(resultado)

