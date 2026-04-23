import requests
import os

def limpar():
    os.system("cls")

def escolher_moedas(mensagem):
    moedas = ["BRL", "USD", "EUR", "GBP", "JPY"]

    while True:
        limpar()
        print("\n" + "-" * 25)
        print("   SELECIONE A MOEDA")
        print("-" * 25)

        print("\nMoedas disponíveis:")
        for i, moeda in enumerate(moedas):
            print(f"[{i + 1}] - {moeda}")

        try:
            escolha = int(input(mensagem))

            if 1 <= escolha <= len(moedas):
                return moedas[escolha - 1]
            else:
                print("Escolha inválida!")
        except:
            print("Digite um número válido.")

while True:
    origem = escolher_moedas("Moeda de origem: ")
    destino = escolher_moedas("Moeda destino: ")

    if origem == destino:
        print("Escolha moedas diferentes")
        input("Pressione ENTER...")
        continue

    while True:
        try:
            valor = float(input("Valor: "))
            break
        except:
            print("Digite um valor numérico válido.")

    url = f"https://api.frankfurter.app/latest?from={origem}&to={destino}"

    try:
        resposta = requests.get(url)
    except:
        print("Erro de conexão")
        input("Pressione ENTER...")
        continue

    if resposta.status_code == 200:
        dados = resposta.json()
        if "rates" in dados and destino in dados["rates"]:
            taxa = dados["rates"][destino]
            convertido = valor * taxa
            print(f"\n{valor} {origem} = {convertido:.2f} {destino}")
        else:
            print("Nãos foi possivel obter a cotação")
    else:
        print("Erro ao acessar a API")

    continuar = input("\nDeseja fazer outra conversão? (s/n): ").lower()

    if continuar != "s":
        print("Encerrando...")
        break