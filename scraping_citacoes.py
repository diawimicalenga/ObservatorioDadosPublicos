import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

resposta = requests.get(url)

soup = BeautifulSoup(resposta.text, "html.parser")

citacoes = soup.find_all("div", class_="quote")

for citacao in citacoes:
    texto = citacao.find("span", class_="text").text
    autor = citacao.find("small", class_="author").text

    print("Citação:", texto)
    print("Autor:", autor)
    print("-" * 50)
