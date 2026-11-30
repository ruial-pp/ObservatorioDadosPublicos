# -*- coding: utf-8 -*-
# Recolher as citações da primeira página e exportar texto e autor.
import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup


def apresentar_estatisticas(registos):
    # Opção B: contar as citações de cada autor nos dados já recolhidos.
    contagens = {}

    if len(registos) == 0:
        print("Não existem citações para calcular estatísticas.")
    else:
        for registo in registos:
            autor = registo["autor"]
            if autor in contagens:
                contagens[autor] = contagens[autor] + 1
            else:
                contagens[autor] = 1

        print("\nCITAÇÕES POR AUTOR")
        print("-----------------")
        # A ordem corresponde à primeira ocorrência de cada autor na página.
        for autor in contagens:
            print(f"{autor}: {contagens[autor]}")

        print("Total de autores:", len(contagens))

    return contagens


# O bloco seguinte corre quando este ficheiro é executado no Spyder ou no terminal.
if __name__ == "__main__":
    url = "https://quotes.toscrape.com/"
    caminho_csv = Path(__file__).parent / "citacoes.csv"
    registos = []

    try:
        resposta = requests.get(url, timeout=10)
        resposta.raise_for_status()
        resposta.encoding = "utf-8"
        soup = BeautifulSoup(resposta.text, "html.parser")

        for bloco in soup.find_all("div", class_="quote"):
            elemento_texto = bloco.select_one("span.text")
            elemento_autor = bloco.select_one("small.author")

            if elemento_texto is None or elemento_autor is None:
                raise ValueError("Um bloco de citação não contém texto e autor.")

            texto = elemento_texto.get_text(strip=True)
            autor = elemento_autor.get_text(strip=True)
            registos.append({"texto": texto, "autor": autor})

    except requests.exceptions.RequestException as erro:
        print("Falha na consulta da página:", erro)

    except ValueError as erro:
        print("Não foi possível interpretar as citações:", erro)

    else:
        print("Citações recolhidas:", len(registos))

        for registo in registos:
            print(registo["autor"], "-", registo["texto"])

        with open(caminho_csv, "w", newline="", encoding="utf-8-sig") as ficheiro:
            escritor = csv.DictWriter(
                ficheiro, fieldnames=["texto", "autor"], delimiter=";"
            )
            escritor.writeheader()
            escritor.writerows(registos)

        print("CSV de citações criado:", caminho_csv)
        apresentar_estatisticas(registos)
