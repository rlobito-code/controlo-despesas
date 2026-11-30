# Controlo de Despesas

Uma pequena ferramenta em Python para analisar movimentos financeiros exportados em CSV.

## O que faz
- Lê movimentos com as colunas `data`, `descricao`, `categoria` e `valor`.
- Calcula receitas, despesas e saldo.
- Resume despesas por categoria.
- Mostra os 10 movimentos de maior valor absoluto.

O projeto usa apenas a biblioteca padrão do Python.

## Requisitos
- Python 3.10 ou superior

## Como executar
```bash
python main.py exemplos/movimentos.csv
```

## Formato do CSV
O ficheiro deve ter estas colunas: `data,descricao,categoria,valor`.
Use valores positivos para receitas e negativos para despesas. O separador pode ser vírgula.

## Testes
```bash
python -m unittest discover -s tests -v
```

## Limitações
Este projeto é um ponto de partida educativo. Confirma sempre os dados importados e não introduzas credenciais bancárias, números de conta ou informação pessoal.
