import requests
from bs4 import BeautifulSoup
import os

def limpar():
    os.system("cls")

def menu():
    return int(input("""
[1] - Ver top 10 séries
[2] - Pesquisar série
[0] - Sair
==> 
"""))

def mostrar_top_series():
    top_series = [
        "Breaking Bad",
        "Game of Thrones",
        "Friends",
        "Dark",
        "Stranger Things",
        "The Office",
        "Sherlock",
        "The Walking Dead",
        "House",
        "Lost"
    ]

    print("\nTop 10 séries:")
    for i, serie in enumerate(top_series):
        print(f"{i+1} - {serie}")
    return top_series

while True:
    limpar()

    try:
        opcao = menu()
    except:
        print("Digite um número válido.")
        input("Pressione ENTER...")
        continue

    if opcao == 0:
        print("Saindo...")
        break

    elif opcao == 1:
        top_series = mostrar_top_series()
        try:
            escolha = int(input("Escolha uma série: "))
            if 1 <= escolha <= len(top_series):
                serie = top_series[escolha - 1]
            else:
                print("Escolha inválida!")
                input("Pressione ENTER...")
                continue
        except:
            print("Digite um número válido.")
            input("Pressione ENTER...")
            continue

    elif opcao == 2:
        serie = input("Digite o nome da série: ")

    else:
        print("Opção inválida!")
        input("Pressione ENTER...")
        continue

    url = f"https://api.tvmaze.com/search/shows?q={serie}"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()

        if len(dados) == 0:
            print("Série não encontrada.")
            input("Pressione ENTER...")
            continue

        print("\nResultados encontrados:")
        limite = min(5, len(dados))

        for i, item in enumerate(dados[:limite]):
            show_temp = item["show"]
            nome_temp = show_temp.get("name", "Não disponível")
            estreia_temp = show_temp.get("premiered", "Não disponível")
            print(f"{i+1} - {nome_temp} ({estreia_temp})")

        try:
            escolha = int(input("Escolha uma série: "))
            if 1 <= escolha <= limite:
                show = dados[escolha - 1]["show"]
            else:
                print("Escolha inválida!")
                input("Pressione ENTER...")
                continue
        except:
            print("Digite um número válido.")
            input("Pressione ENTER...")
            continue

        nome = show.get("name", "Não disponível")
        idioma = show.get("language", "Não disponível")
        generos = ", ".join(show.get("genres", [])) or "Não disponível"
        status = show.get("status", "Não disponível")
        nota = show.get("rating", {}).get("average", "Não disponível")
        estreia = show.get("premiered", "Não disponível")
        emissora = show.get("network", {}).get("name", "Não disponível")
        resumo = show.get("summary")

        if resumo:
            resumo = BeautifulSoup(resumo, "html.parser").get_text()
        else:
            resumo = "Resumo não disponível."

        print(f"\nNome: {nome}")
        print(f"Idioma: {idioma}")
        print(f"Gêneros: {generos}")
        print(f"Status: {status}")
        print(f"Nota: {nota}")
        print(f"Estreia: {estreia}")
        print(f"Emissora: {emissora}")
        print(f"Resumo: {resumo}")

        input("\nPressione ENTER para continuar...")

    else:
        print("Erro na requisição.")
        input("Pressione ENTER...")