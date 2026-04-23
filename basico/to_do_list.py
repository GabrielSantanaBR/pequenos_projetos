import os
from datetime import datetime
import json #FIXME: traz as frunções para salvar e carregar os dados

lista = []

def salvar():
    with open("lista.json", "w") as arquivo: #FIXME: o with garante que o arquivo abra e deche automaticamente - o open(...) abre o arquivo e o w é o modo de escrita(write)
        json.dump(lista, arquivo, indent=4) #FIXME: o json.dump(...) pega as listas e trasforma em json -  o indent = 4 só deixa bonito msm kkk

def carregar():
    global lista #FIXME: permite alterar a variavel lista fora da função
    try:
        with open("lista.json", "r") as arquivo: #FIXME: o r é leitura(read)
            lista = json.load(arquivo)#FIXME:  o json.open(...) lê o JSON e transforma em lista Python
    except: #FIXME: evita o erro caso o arquivo não exista
        lista = []

def limpar():
    os.system("cls")

def menu():
    return int(input("""
    [1] - Adicionar tarefa
    [2] - Remover tarefa
    [3] - Checar tarefas
    [4] - Editar anotação
    [0] - Sair
    ==>  """))

carregar() #FIXME: lê o arquivo e traz as tarefas

while True:
    limpar()
    opcao = menu()

    if opcao == 1:
        texto = input("Digite a tarefa: ")
        hora = datetime.now().strftime("%H:%M")
        anotacao = input("Anotação...(ENTER para pular): ")

        lista.append({
            "tarefa": texto,
            "hora": hora,
            "status": "pendente",
            "anotacao": anotacao
        })

        salvar() #FIXME: (serve para todos) atualiza o arquivo sempre que adicionar/remover/editar

    elif opcao == 2:
        if len(lista) > 0:
            for i, tarefa in enumerate(lista):
                print(f"{i + 1} - {tarefa['tarefa']}")

            try:
                a = int(input("Qual posição gostaria de remover? "))
            except:
                print("Entrada inválida!")
                input("ENTER...")
                continue

            if 1 <= a <= len(lista):
                lista.pop(a - 1)
                salvar()
                print("Tarefa removida!")
            else:
                print("Posição inválida!")
        else:
            print("A lista não tem tarefas pendentes")

        input("Pressione ENTER...")
        continue

    elif opcao == 3:
        if len(lista) == 0:
            print("Nenhuma tarefa cadastrada")
        else:
            for i, tarefa in enumerate(lista):
                print(f"{i+1} - {tarefa['tarefa']} ({tarefa['hora']})")

                if tarefa["anotacao"]:
                    print(f"   → {tarefa['anotacao']}")

        input("Pressione ENTER...")
        continue

    elif opcao == 4:
        if len(lista) == 0:
            print("Nenhuma tarefa")
            input("ENTER...")
            continue

        for i, tarefa in enumerate(lista):
            print(f"{i+1} - {tarefa['tarefa']}")

        try:
            a = int(input("Qual deseja editar? "))
        except:
            print("Entrada inválida!")
            input("ENTER...")
            continue

        if 1 <= a <= len(lista):
            nova = input("Digite a anotação: ")
            lista[a-1]["anotacao"] = nova
            salvar()
            print("Anotação salva")
        else:
            print("Posição inválida")

        input("ENTER...")
        continue

    elif opcao == 0:
        print("Saindo...")
        break

    else:
        print("Opção inválida")
        input("ENTER...")