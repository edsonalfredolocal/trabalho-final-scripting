#!/bin/bash

# Script para organizar ficheiros financeiros por tipo e gerar um relatorio simples.

PASTA_ORIGEM="dados_entrada"
PASTA_DESTINO="resultados/parte1_bash"
RELATORIO="$PASTA_DESTINO/relatorio_organizacao.txt"

TIPOS=("csv" "log" "txt")

mkdir -p "$PASTA_DESTINO"

echo "Relatorio de organizacao de ficheiros financeiros" > "$RELATORIO"
echo "Data de execucao: $(date '+%Y-%m-%d %H:%M:%S')" >> "$RELATORIO"
echo "" >> "$RELATORIO"

if [ ! -d "$PASTA_ORIGEM" ]; then
    echo "A pasta de origem nao existe: $PASTA_ORIGEM" >> "$RELATORIO"
    exit 1
fi

total_processados=0

for tipo in "${TIPOS[@]}"; do
    mkdir -p "$PASTA_DESTINO/$tipo"
    contador=0

    for ficheiro in "$PASTA_ORIGEM"/*."$tipo"; do
        if [ -f "$ficheiro" ]; then
            cp "$ficheiro" "$PASTA_DESTINO/$tipo/"
            contador=$((contador + 1))
            total_processados=$((total_processados + 1))
        fi
    done

    echo "Ficheiros .$tipo processados: $contador" >> "$RELATORIO"
done

echo "" >> "$RELATORIO"
echo "Total de ficheiros processados: $total_processados" >> "$RELATORIO"

if [ "$total_processados" -eq 0 ]; then
    echo "Resultado: nenhum ficheiro encontrado para organizar." >> "$RELATORIO"
else
    echo "Resultado: organizacao concluida com sucesso." >> "$RELATORIO"
fi

echo "Relatorio criado em: $RELATORIO"

