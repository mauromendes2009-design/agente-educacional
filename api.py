import requests

cep = input("Digite o seu cep (sem traços, ou pontos e vírgulas) ")

url = f"https://viacep.com.br/ws/{cep}/json/"

dados = requests.get(url)

endereco = dados.json()

print(f"Fica na {endereco ['logradouro']}, O bairro é {endereco['bairro']}, A cidade é {endereco['localidade']}" ) 
