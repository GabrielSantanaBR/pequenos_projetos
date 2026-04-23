import random
import string

# ========================
# ENTRADA
# ========================

tamanho = int(input("Qual o tamanho da sua senha? "))

opcoes = []
tipos = ["letras", "números", "símbolos"]
conjuntos = [string.ascii_letters, string.digits, string.punctuation]


for i in range(3):
    escolha = input(f"Deseja usar {tipos[i]}? [N]/[Y]: ").lower()
    if escolha == "y":
        opcoes.append(conjuntos[i])

if len(opcoes) == 0:
    print("Erro: escolha pelo menos um tipo de caractere.")
    exit()


senha_lista = []

for i in range(tamanho):
    grupo = random.choice(opcoes)
    caractere = random.choice(grupo)
    senha_lista.append(caractere)


senha = "".join(senha_lista)

print("\n" + "="*30)
print("SENHA GERADA:")
print(senha)
print("="*30)