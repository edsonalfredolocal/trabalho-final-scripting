import csv
import json
from datetime import datetime
from pathlib import Path

import requests


URL = "https://api.frankfurter.app/latest?from=EUR&to=USD,GBP,CHF"
PASTA_RESULTADOS = Path("resultados/parte3_api")
FICHEIRO_JSON = PASTA_RESULTADOS / "cambios_eur.json"
FICHEIRO_CSV = PASTA_RESULTADOS / "cambios_eur.csv"


def main():
    PASTA_RESULTADOS.mkdir(parents=True, exist_ok=True)

    resposta = requests.get(URL, timeout=20)
    resposta.raise_for_status()
    dados = resposta.json()

    with FICHEIRO_JSON.open("w", encoding="utf-8") as ficheiro:
        json.dump(dados, ficheiro, indent=4, ensure_ascii=False)

    with FICHEIRO_CSV.open("w", newline="", encoding="utf-8") as ficheiro:
        campos = ["data_consulta", "data_cambio", "moeda_base", "moeda_destino", "taxa"]
        escritor = csv.DictWriter(ficheiro, fieldnames=campos)
        escritor.writeheader()

        for moeda, taxa in dados["rates"].items():
            escritor.writerow(
                {
                    "data_consulta": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "data_cambio": dados["date"],
                    "moeda_base": dados["base"],
                    "moeda_destino": moeda,
                    "taxa": taxa,
                }
            )

    print(f"Base: {dados['base']}")
    print(f"Data dos cambios: {dados['date']}")
    print(f"Ficheiro JSON criado em: {FICHEIRO_JSON}")
    print(f"Ficheiro CSV criado em: {FICHEIRO_CSV}")


if __name__ == "__main__":
    main()

