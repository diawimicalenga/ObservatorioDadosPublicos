import csv
import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

resposta = requests.get(url)

soup = BeautifulSoup(resposta.text, "html.parser")

citacoes = soup.find_all("div", class_="quote")

registos = []

for citacao in citacoes:
    texto = citacao.find("span", class_="text").text
    autor = citacao.find("small", class_="author").text

    registos.append({
        "texto": texto,
        "autor": autor
    })

with open("citacoes.csv", "w", newline="", encoding="utf-8-sig") as ficheiro:
    escritor = csv.DictWriter(
        ficheiro,
        fieldnames=["texto", "autor"],
        delimiter=";"
    )

    escritor.writeheader()
    escritor.writerows(registos)

print("CSV de citações criado")