import requests

url = "https://jsonplaceholder.typicode.com/users"

resposta = requests.get(url)

dados = resposta.json()

print("Total de utilizadores:", len(dados))

for utilizador in dados:
    print(utilizador["name"], "-", utilizador["email"])


import csv

with open("utilizadores.csv", "w", newline="", encoding="utf-8-sig") as ficheiro:
    escritor = csv.DictWriter(
        ficheiro,
        fieldnames=["name", "email"],
        delimiter=";"
    )

    escritor.writeheader()

    for utilizador in dados:
        escritor.writerow({
            "name": utilizador["name"],
            "email": utilizador["email"]
        })

print("CSV de utilizadores criado")