# Exercício 040 - Análise de custos mensais (setor financeiro)
# Você tem dois dicionários: um com a meta de gastos de cada mês e outro com os
# gastos reais:
# metas = {"jan": 1000, "fev": 1200, "mar": 1100}
# gastos = {"jan": 900, "fev": 1350, "mar": 1100}
# Crie um laço que percorra os meses e informe, para cada mês:
# - se o gasto foi menor ou igual à meta: "Mês [mês]: Dentro do orçamento."
# - se o gasto ultrapassou a meta:
#   "Mês [mês]: Orçamento estourado em R$[valor da diferença]."
# NÍVEL: Difícil

metas = {'jan': 1000, 'fev': 1200, 'mar': 1100}

gastos = {'jan': 900, 'fev': 1350, 'mar': 1100}

for mes, gasto in gastos.items():
    valor_meta = metas[mes]
    if gasto <= valor_meta:
        print(f'Mês {mes}: dentro do orçamento')
    else:
        print(f'Mês {mes}: fora do orçamento, no valor de {gasto - valor_meta}')
