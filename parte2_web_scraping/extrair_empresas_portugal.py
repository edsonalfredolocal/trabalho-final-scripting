import csv
import re
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

import requests


URL = "https://pt.wikipedia.org/wiki/Lista_das_maiores_empresas_de_Portugal"
PASTA_RESULTADOS = Path("resultados/parte2_web_scraping")
FICHEIRO_SAIDA = PASTA_RESULTADOS / "maiores_empresas_portugal.csv"


class TabelaHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.linhas = []
        self.linha_atual = []
        self.celula_atual = []
        self.em_linha = False
        self.em_celula = False

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.em_linha = True
            self.linha_atual = []
        elif tag in ("td", "th") and self.em_linha:
            self.em_celula = True
            self.celula_atual = []

    def handle_data(self, data):
        if self.em_celula:
            self.celula_atual.append(data)

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.em_celula:
            texto = " ".join(self.celula_atual)
            texto = re.sub(r"\s+", " ", texto).strip()
            self.linha_atual.append(unescape(texto))
            self.em_celula = False
        elif tag == "tr" and self.em_linha:
            if self.linha_atual:
                self.linhas.append(self.linha_atual)
            self.em_linha = False


def obter_primeira_tabela(html):
    procura = re.search(r'<table[^>]*class="[^"]*wikitable[\s\S]*?</table>', html)
    if not procura:
        raise ValueError("Nao foi encontrada uma tabela com a classe wikitable.")
    return procura.group(0)


def main():
    PASTA_RESULTADOS.mkdir(parents=True, exist_ok=True)

    resposta = requests.get(
        URL,
        headers={"User-Agent": "Mozilla/5.0 trabalho-academico"},
        timeout=20,
    )
    resposta.raise_for_status()

    tabela_html = obter_primeira_tabela(resposta.text)
    parser = TabelaHTMLParser()
    parser.feed(tabela_html)

    cabecalho = [
        "posicao",
        "empresa",
        "setor",
        "faturacao",
        "lucros",
        "ativos",
        "municipio",
        "sub_regiao",
    ]
    dados = [linha for linha in parser.linhas if linha and linha[0].isdigit()][:10]

    with FICHEIRO_SAIDA.open("w", newline="", encoding="utf-8") as ficheiro:
        escritor = csv.writer(ficheiro)
        escritor.writerow(cabecalho)
        escritor.writerows(dados)

    print(f"Foram extraidas {len(dados)} empresas.")
    print(f"Ficheiro criado em: {FICHEIRO_SAIDA}")


if __name__ == "__main__":
    main()
