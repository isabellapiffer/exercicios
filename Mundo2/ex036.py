# Desafio 036
# Escreva um programa para aprovar o empréstimo bancário para a compra de uma
# casa. O programa vai perguntar o valor da casa, o salário do comprador e em
# quantos anos ele vai pagar. Calcule o valor da prestação mensal, sabendo que
# ela não pode exceder 30% do salário, ou então o empréstimo será negado.

valorDaCasa = float(input('Qual valor da casa? '))
salarioComprador = float(input('Qual valor do salário? '))
minimoSalario = salarioComprador * 30 / 100
quantosAnos = int(input('Em quantos anos pretende pagar? '))

prestacao = valorDaCasa / (quantosAnos * 12)

if prestacao <= minimoSalario:
    print('Você pode financiar a casa')
    print(prestacao)
else:
    print('Você não pode financiar a casa')
    print(prestacao)
