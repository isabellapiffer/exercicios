# Desafio 071
# Crie um programa que simule o funcionamento de um caixa eletrônico. No início,
# pergunte ao usuário qual será o valor a ser sacado (número inteiro), e o
# programa vai informar quantas cédulas de cada valor serão entregues.
# Considere cédulas de R$50, R$20, R$10 e R$1.

valor = int(input('Qual valor você quer sacar? R$'))

cedulas50 = valor // 50
valor = valor % 50

cedulas20 = valor // 20
valor = valor % 20

cedulas10 = valor // 10
valor = valor % 10

cedulas1 = valor

print(f'{cedulas50} cédula(s) de R$50')
print(f'{cedulas20} cédula(s) de R$20')
print(f'{cedulas10} cédula(s) de R$10')
print(f'{cedulas1} cédula(s) de R$1')
