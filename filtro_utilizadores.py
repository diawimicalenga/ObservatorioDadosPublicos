import requests

url = "https://jsonplaceholder.typicode.com/users"

resposta = requests.get(url)
utilizadores = resposta.json()

pesquisa = input("Introduza o nome a pesquisar: ")

encontrado = False

for pessoa in utilizadores:
    if pesquisa.lower() in pessoa["name"].lower():
        print(pessoa["name"], "-", pessoa["email"])
        encontrado = True

if not encontrado:
    print("Nenhum utilizador encontrado.")
