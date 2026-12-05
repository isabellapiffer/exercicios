# Exercício 008
# Leia o preço de um produto e mostre o preço final com 5% de desconto.
# NÍVEL: Intermediário

valor = float(input('Digite o preço do produto: '))
# precoFinal = valor * 0.95
precoFinal = valor - (valor * 5 / 100)

print(
    'O valor de {:.2f} com desconto fica no total de {:.2f}'.format(valor, precoFinal)
)
