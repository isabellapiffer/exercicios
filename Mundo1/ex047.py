# Exercício 047 - Analisador de margem de lucro (setor financeiro)
# Crie uma função chamada analisar_margem que receba o faturamento e o custo.
# A função deve calcular a margem (lucro / faturamento):
# - se a margem for maior ou igual a 30%, retorne "Margem Saudável";
# - se for menor que 30%, retorne "Margem Baixa".
# Mostre o resultado da função para um produto que faturou R$ 10.000,00 com
# custo de R$ 6.000,00.
# NÍVEL: Difícil


def analisar_margem(faturamento, custo):
    lucro = faturamento - custo
    margem = lucro / faturamento

    if margem >= 0.3:
        return 'Margem saudável'
    else:
        return 'Margem baixa'


print(analisar_margem(10000, 6000))
