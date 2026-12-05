# Exercício 010
# Leia o preço de um produto e a porcentagem de desconto, e mostre o preço com
# o desconto aplicado.
# NÍVEL: Intermediário

preco = float(input('Digite o valor do produto: R$ '))
desconto = int(input('Digite o desconto: % '))

total = preco - (preco * desconto / 100)

print('O valor de {} fica com desconto de {}'.format(preco, total))
