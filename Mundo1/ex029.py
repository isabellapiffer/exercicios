# Exercício 029
# Crie um programa que leia um número inteiro e mostre na tela se ele é par ou
# ímpar.
# NÍVEL: Intermediário

numero = int(input('Digite um numero: '))

if numero % 2 == 0:
    print('O numero {}é par.'.format(numero))
else:
    print('O numero {} é impar'.format(numero))
