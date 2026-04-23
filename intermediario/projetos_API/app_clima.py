import requests

cidade = input("Cidade de escolha: ")

url_localizacao = f"https://geocoding-api.open-meteo.com/v1/search?name={cidade}&count=1"
resposta_localizacao = requests.get(url_localizacao)

if resposta_localizacao.status_code == 200:
    dados_localizacao = resposta_localizacao.json()
else:
    print("Erro na requisição")
    exit()

if "results" not in dados_localizacao:
    print("Cidade não encontrada.")
    exit()
resultado_local = dados_localizacao["results"][0]
latitude = resultado_local["latitude"]
longitude = resultado_local["longitude"]
nome = resultado_local["name"]
pais = resultado_local["country"]




url_clima = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

resposta = requests.get(url_clima)
if resposta.status_code == 200:
    dados = resposta.json()
else:
    print("Erro na requisição")
    exit()
atual = dados["current"]

temp= atual["temperature_2m"]
umidade = atual["relative_humidity_2m"]
vento = atual["wind_speed_10m"]

print(f"\nClima em {nome}, {pais}")
print(f"Temperatura: {temp}°C")
print(f"Umidade: {umidade}%")
print(f"Vento: {vento} km/h")
