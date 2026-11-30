# -*- coding: utf-8 -*-
# Consultar a API de demonstração e exportar nomes e emails fictícios.
import csv
from pathlib import Path

import requests

url = "https://jsonplaceholder.typicode.com/users"
caminho_csv = Path(__file__).parent / "utilizadores.csv"

try:
    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()
    utilizadores = resposta.json()

except requests.exceptions.RequestException as erro:
    print("Não foi possível consultar a API:", erro)

except ValueError:
    print("A resposta da API não contém JSON válido.")

else:
    print("Total de utilizadores:", len(utilizadores))
    dados_tratados = []

    for pessoa in utilizadores:
        print(pessoa["name"], "-", pessoa["email"])
        dados_tratados.append({
            "nome": pessoa["name"],
            "email": pessoa["email"]
        })

    if len(dados_tratados) == 0:
        print("A API devolveu uma lista vazia.")

    # Exportar apenas depois de um pedido e de uma leitura JSON bem-sucedidos.
    with open(caminho_csv, "w", newline="", encoding="utf-8-sig") as ficheiro:
        escritor = csv.DictWriter(
            ficheiro, fieldnames=["nome", "email"], delimiter=";"
        )
        escritor.writeheader()
        escritor.writerows(dados_tratados)

    print("CSV de utilizadores criado:", caminho_csv)
