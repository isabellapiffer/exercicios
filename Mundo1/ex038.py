# Exercício 038 - Cálculo de comissão progressiva (setor de vendas)
# Você tem uma lista de vendas de um vendedor:
# vendas = [2000, 5000, 1000, 8000, 3000]. A regra de comissão é:
# - vendas acima de R$ 4.000,00: comissão de 10%;
# - vendas até R$ 4.000,00: comissão de 5%.
# Crie um programa que percorra a lista e, ao final, mostre o valor total que o
# vendedor receberá de comissão.
# NÍVEL: Difícil

vendas = [2000, 5000, 1000, 8000, 3000]
bonus_dez = 4000
total = 0

for item in vendas:
    if item > bonus_dez:
        comissao = item * 10 / 100
    # total += comissao
    else:
        comissao = item * 5 / 100
    total += comissao
print(total)
