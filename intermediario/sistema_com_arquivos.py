from datetime import datetime
import json
import os

notas = []

def escolher_categoria():
    categorias = ["Trabalho", "Lembrete", "Estudo", "Pessoal", "Ideias"]

    while True:
        print("\nCategorias:")
        for i, categoria in enumerate(categorias):
            print(f"[{i+1}] - {categoria}")

        try:
            escolha = int(input("Escolha a categoria: "))

            if 1 <= escolha <= len(categorias):
                return categorias[escolha - 1]
            else:
                print("Categoria inválida.")
        except:
            print("Digite um número válido.")

def menu():
    return int(input("""
    [1] - Adicionar nota
    [2] - Ver nota
    [3] - Editar nota
    [4] - Remover nota
    [5] -  Buscar nota pelo título
    [0] - Sair
    ==> 
    """))

def salvar():
    with open("notas.json", "w") as arquivo:
        json.dump(notas, arquivo, indent = 4)


def carregar():
    global notas
    try:
        with open("notas.json", "r") as arquivo:
            notas =  json.load(arquivo)
    except:
        notas = []

carregar()
while True:
    opcao = menu()

    if opcao == 1:
        titulo = input("Título da nota: ")
        conteudo_nota = input("Conteúdo da nota: ")
        categoria = escolher_categoria()
        data = datetime.now().strftime("%d/%m/%Y %H:%M")

        notas.append({
            "titulo": titulo,
            "conteudo": conteudo_nota,
            "data": data,
            "categoria": categoria
        })
        salvar()

        print("nota adcionada com sucesso!")
        input("Pressione ENTER...")

    elif opcao == 2:
        if len(notas) == 0:
            print("Nenhuma nota cadastrada")
        else:
            for i, nota in enumerate(notas):
                print(f"\n{i + 1} - {nota['titulo']}")
                print(f"Conteúdo: {nota['conteudo']}")
                print(f"Data: {nota['data']}")
                print(f"Categoria: {nota.get('categoria', 'Sem categoria')}")
        input("\nPressione ENTER...")
    elif opcao == 3:
        if len(notas) == 0:
            print("Nenhuma nota cadastrada")
            input("Pressione ENTER...")
            continue
        for i, nota in enumerate(notas):
            print(f"\n{i+1} - {nota['titulo']}")
        try:
            escolha = int(input("Qual nota deseja editar? "))
        except:
            print("Escolha invalida!")
            input("Pressione ENTER...")
            continue
        if 1<=escolha<=len(notas):
            novo_titulo = input("Novo título: ")
            novo_conteudo = input("Novo conteúdo")
            nova_categoria = escolher_categoria()
            nova_data = datetime.now().strftime("%d/%m/%Y %H:%M")

            notas[escolha - 1]["titulo"] = novo_titulo
            notas[escolha - 1]["conteudo"] = novo_conteudo
            notas[escolha - 1]["categoria"] = nova_categoria
            notas[escolha - 1]["data"] = nova_data

            salvar()

            print("nota editada com sucesso!")
        else:
            print("Posição invalida!")

        input("Pressione ENTER...")
    elif opcao == 4:
        if len(notas) == 0:
            print("Nenhuma nota cadastrada")
            input("Pressione ENTER...")
            continue
        for i, nota in enumerate(notas):
            print(f"\n{i+1} - {nota['titulo']}")
        try:
            escolha = int(input("Qual nota deseja remover?"))
        except:
            print("Escolha invalida!")
            input("Pressione ENTER...")
            continue
        if 1 <= escolha <= len(notas):
            notas.pop(escolha - 1)
            salvar()
            print("nota removida com sucesso!")
        else:
            print("Posição invalida!")
        input("Pressione ENTER...")

    elif opcao == 5:
        if len(notas) == 0:
            print("Nenhuma nota cadastrada")
            input("Pressione ENTER...")
            continue

        buscar = input("Digite uma palavra do título: ")
        entrou = False

        for i, notas in enumerate(notas):
            if buscar.lower() in nota['titulo'].lower():
                print(f"\n{i+1} - {nota['titulo']}")
                print(f"Conteúdo: {nota['conteudo']}")
                print(f"Data: {nota['data']}")
                print(f"Categoria: {nota.get('categoria', 'Sem categoria')}")
                encontrou = True

            if not encontrou:
                print("Nenhuma nota encontra com esse título")

            input("\nPressione ENTER...")


    elif opcao == 0:
        print("Saindo do sistema...")
        break

    else:
        print("Opção Invalida")
        input("Pressione ENTER...")