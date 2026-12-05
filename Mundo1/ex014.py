# Exercício 014
# Crie um programa que leia um número real qualquer pelo teclado e mostre na
# tela a sua porção inteira.
# NÍVEL: Difícil

from math import trunc

numero = float(input('Digite qualquer numero: '))
resposta = trunc(numero)

print(resposta)
